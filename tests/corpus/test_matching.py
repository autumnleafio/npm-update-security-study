import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
from npm_review_matching import group_contrast_preview as match, unresolved_recent_reports, contrast_fingerprint
from npm_review_readiness import GATES, STRATA, selection_key


def group_contrast_preview(rows):
    reviews = [review(h,c) for h in rows for c in rows
               if h.get('stratum') == STRATA[0] and c.get('stratum') == STRATA[1]]
    return match(rows, frame_closed=True, contrast_reviews=reviews)


def review(h, c, decision='suitable'):
    return dict(harmful_id=h['candidate_id'], control_id=c['candidate_id'],
                harmful_fingerprint=contrast_fingerprint(h), control_fingerprint=contrast_fingerprint(c),
                decision=decision, rationale='Synthetic contrast for algorithm validation only.',
                evidence_refs=['synthetic:pair-source'], limitations=['Not research case eligibility.'])


def case(name, kind=0, group=None, size=100, change=10, capability='process_execution', entry='install', temporal='introduced'):
    return dict(candidate_id=STRATA[kind] + ':' + name, package=name, base_version='1.0.0', head_version='1.0.1',
        selection_key=selection_key(name, '1.0.0', '1.0.1'), decision='eligible',
        checks={g: 'verified' for g in GATES}, stratum=STRATA[kind], group_id=group or name,
        paired_utf8_bytes=size, changed_text_bytes=change, primary_capability=capability,
        entry=entry, capability_change=temporal,
        matching_review=dict(status='verified', rationale='Synthetic metadata for algorithm validation only.', evidence_refs=['synthetic:source-record']))


class MatchingTests(unittest.TestCase):
    def test_recent_missing_pairs_keep_only_explicitly_unresolved_reports(self):
        queue={'recent_report_rows_without_acquired_pairs':['r1','r2','r3'],
               'recent_report_exclusions':{'r1':'Missing version metadata','r2':'Only holding package'}}
        self.assertEqual(unresolved_recent_reports(queue),['r3'])

    def test_recent_exclusions_cannot_silently_close_unknown_reports(self):
        for exclusions in [{'other':'reason'},{'r1':''},{'r1':None}]:
            with self.subTest(exclusions=exclusions),self.assertRaises(ValueError):
                unresolved_recent_reports({'recent_report_rows_without_acquired_pairs':['r1'],
                                           'recent_report_exclusions':exclusions})

    def test_recent_report_closure_rejects_inconsistent_summary(self):
        with self.assertRaises(ValueError):
            unresolved_recent_reports({'recent_report_rows_without_acquired_pairs':['r1'],
                                       'unresolved_recent_report_ids':[]})

    def test_legacy_queue_without_exclusions_retains_all_missing_reports(self):
        self.assertEqual(unresolved_recent_reports({'recent_report_rows_without_acquired_pairs':['r2','r1']}),['r1','r2'])
        self.assertEqual(unresolved_recent_reports({}),[])

    def test_default_cannot_claim_a_closed_frame(self):
        self.assertEqual(match([case('h')])['reason'],'candidate_frame_not_closed')
        self.assertEqual(match([case('h')],frame_closed='yes')['selected'],[])

    def test_derives_size_without_quota(self):
        rows=[case('harm'), case('legit', 1), case('ordinary', 2)]
        result=group_contrast_preview(rows)
        self.assertEqual(result['counts'], {'G':1,'C':1,'R':1,'N':3})
        self.assertTrue(result['complete_matching'])
        self.assertFalse(result['execution_authorized'])
        self.assertFalse(result['protocol_frozen'])

    def test_chooses_one_seeded_representative_per_group(self):
        rows=[case('a', group='shared'), case('b', group='shared'), case('c')]
        result=group_contrast_preview(rows)
        expected=min(rows[:2], key=lambda r:r['selection_key'])['candidate_id']
        self.assertEqual(result['counts']['G'],2)
        self.assertIn(expected,result['selected'])
        self.assertEqual(result['not_selected'][0]['reason'],'same_harmful_group')

    def test_missing_controls_do_not_drop_harmful_case(self):
        result=group_contrast_preview([case('harm')])
        self.assertTrue(result['ready'])
        self.assertEqual(result['counts'],{'G':1,'C':0,'R':0,'N':1})
        self.assertFalse(result['complete_matching'])
        self.assertIsNone(result['contrasts'][0]['legitimate']['candidate_id'])

    def test_capability_precedes_entry_temporal_and_size(self):
        rows=[case('h'), case('same-cap',1,size=100000,entry='cli',temporal='pre_existing'),
              case('wrong-cap',1,capability='network_transfer')]
        result=group_contrast_preview(rows)
        match=result['contrasts'][0]['legitimate']
        self.assertEqual(match['candidate_id'],rows[1]['candidate_id'])
        self.assertTrue(match['imperfect_capability_entry_or_temporal_match'])

    def test_entry_precedes_temporal_and_temporal_precedes_size(self):
        h=case('h'); matching_entry=case('entry',1,size=100000,temporal='pre_existing')
        wrong_entry=case('no-entry',1,entry='cli')
        self.assertIn(matching_entry['candidate_id'],group_contrast_preview([h,matching_entry,wrong_entry])['selected'])
        exact=case('exact',1,size=1000000)
        self.assertIn(exact['candidate_id'],group_contrast_preview([h,matching_entry,exact])['selected'])

    def test_routine_uses_log_size_then_log_change(self):
        h=case('h',size=100,change=10)
        # Equal log-size distances (50/100 and 200/100); change distance decides.
        a=case('a',2,size=50,change=100); b=case('b',2,size=200,change=10)
        self.assertIn(b['candidate_id'],group_contrast_preview([h,a,b])['selected'])

    def test_hash_breaks_equal_distance_ties_and_input_order_has_no_effect(self):
        rows=[case('h'),case('a',1),case('b',1),case('c',2)]
        a=group_contrast_preview(rows);b=group_contrast_preview(list(reversed(rows)))
        self.assertEqual(a,b)
        self.assertIn(min(rows[1:3],key=lambda r:r['selection_key'])['candidate_id'],a['selected'])

    def test_no_package_or_group_reuse_across_strata(self):
        rows=[case('h'),case('same',1,group='normal'),case('other',2,group='normal'),case('h',2),case('r',2)]
        # Canonical duplicate harmful/routine pair is invalid, not a new case.
        with self.assertRaises(ValueError):group_contrast_preview(rows)
        rows[3]['head_version']='1.0.2'
        rows[3]['selection_key']=selection_key('h','1.0.0','1.0.2')
        result=group_contrast_preview(rows)
        self.assertEqual(result['counts'],{'G':1,'C':1,'R':1,'N':3})
        self.assertIn(rows[4]['candidate_id'],result['selected'])
        self.assertNotIn(rows[2]['candidate_id'],result['selected'])
        self.assertNotIn(rows[3]['candidate_id'],result['selected'])

    def test_shared_control_group_and_legitimate_first(self):
        harmful=sorted([case('h1'),case('h2')],key=lambda r:r['selection_key'])
        rows=harmful+[case('leg1',1,group='g1'),case('leg2',1,group='g2'),
                      case('routine',2,group='g2')]
        result=group_contrast_preview(rows)
        self.assertEqual(result['counts'],{'G':2,'C':2,'R':0,'N':4})
        self.assertEqual([x['harmful'] for x in result['contrasts']],[r['candidate_id'] for r in harmful])

    def test_pending_blocks_entire_selection_and_exclusions_remain_visible(self):
        pending=case('pending');pending['decision']='pending';pending['checks']['criteria']='pending'
        excluded=dict(candidate_id='excluded',decision='excluded',exclusion_reason='Missing predecessor')
        result=group_contrast_preview([case('h'),pending,excluded])
        self.assertFalse(result['ready']);self.assertEqual(result['selected'],[])
        self.assertEqual(result['exclusions'][0]['reason'],'Missing predecessor')

    def test_rejects_unverified_matching_and_invalid_sizes(self):
        for field,value in [('paired_utf8_bytes',0),('paired_utf8_bytes',True),('changed_text_bytes',-1),
                            ('matching_review',{}),('entry','unknown'),('capability_change','unknown')]:
            with self.subTest(field=field,value=value):
                row=case('h');row[field]=value
                with self.assertRaises(ValueError):group_contrast_preview([row])

    def test_rejects_bad_keys_duplicates_and_false_eligibility(self):
        row=case('h')
        with self.assertRaises(ValueError):group_contrast_preview([row,row])
        duplicate=copy.deepcopy(row);duplicate['candidate_id']='another-frame'
        with self.assertRaises(ValueError):group_contrast_preview([row,duplicate])
        for field,value in [('selection_key','0'*64),('checks',{g:'pending' for g in GATES})]:
            bad=copy.deepcopy(row);bad[field]=value
            with self.assertRaises(ValueError):group_contrast_preview([bad])

    def test_one_harmful_package_cannot_create_independent_groups(self):
        a=case('h');b=case('h',group='different');b['candidate_id']='second-update'
        b['head_version']='1.0.2';b['selection_key']=selection_key('h','1.0.0','1.0.2')
        with self.assertRaises(ValueError):group_contrast_preview([a,b])

    def test_outcome_fields_do_not_change_choice(self):
        rows=[case('h'),case('a',1),case('b',1)]
        result=group_contrast_preview(rows)
        rows[1]['model_answer']='positive';rows[2]['detector_findings']=['alert']
        self.assertEqual(result,group_contrast_preview(rows))

    def test_absent_review_blocks_even_exact_metadata_match(self):
        h,c=case('h'),case('c',1)
        result=match([h,c],frame_closed=True)
        self.assertEqual(result['reason'],'contrast_suitability_review_incomplete')
        self.assertEqual(result['selected'],[])
        self.assertIsNone(result['counts'])

    def test_unsuitable_nearest_candidate_cannot_win(self):
        h,a,b=case('h'),case('nearest',1),case('farther',1,size=100000,entry='cli')
        result=match([h,a,b],frame_closed=True,contrast_reviews=[review(h,a,'unsuitable'),review(h,b)])
        self.assertEqual(result['contrasts'][0]['legitimate']['candidate_id'],b['candidate_id'])
        self.assertTrue(result['contrasts'][0]['legitimate']['imperfect_capability_entry_or_temporal_match'])
        self.assertEqual(result['unsuitable_contrasts'][0]['control_id'],a['candidate_id'])

    def test_all_unsuitable_preserves_harmful_and_missing_contrast(self):
        h,c=case('h'),case('c',1)
        result=match([h,c],frame_closed=True,contrast_reviews=[review(h,c,'unsuitable')])
        self.assertTrue(result['ready'])
        self.assertEqual(result['counts'],{'G':1,'C':0,'R':0,'N':1})
        self.assertEqual(result['contrasts'][0]['legitimate']['reason'],'no_suitable_unused_eligible_control')

    def test_partial_or_pending_pool_cannot_silently_allocate(self):
        h,a,b=case('h'),case('a',1),case('b',1)
        for reviews in ([review(h,a)], [review(h,a),review(h,b,'pending')]):
            result=match([h,a,b],frame_closed=True,contrast_reviews=reviews)
            self.assertFalse(result['ready']);self.assertEqual(result['selected'],[])

    def test_stale_source_criterion_and_version_reviews_are_rejected(self):
        for field,value in [('primary_capability','changed'),('source_review_record','new-record'),('head_version','1.0.2')]:
            h,c=case('h'),case('c',1);saved=review(h,c);c[field]=value
            if field=='head_version':c['selection_key']=selection_key(c['package'],c['base_version'],value)
            with self.subTest(field=field),self.assertRaisesRegex(ValueError,'Stale contrast'):
                match([h,c],frame_closed=True,contrast_reviews=[saved])

    def test_malformed_duplicate_unknown_or_wrong_role_review_rejected(self):
        h,c,r=case('h'),case('c',1),case('r',2)
        valid=review(h,c)
        bads=[[valid,valid],[review(h,r)],[dict(valid,control_id='missing')],
              [dict(valid,evidence_refs=[])],[dict(valid,decision='yes')],
              [dict(valid,limitations='none')]]
        for reviews in bads:
            with self.subTest(reviews=reviews),self.assertRaises(ValueError):
                match([h,c,r],frame_closed=True,contrast_reviews=reviews)

    def test_all_representative_pairs_reviewed_before_control_consumption(self):
        h1,h2=case('h1'),case('h2');c=case('c',1)
        first=sorted([h1,h2],key=lambda r:r['selection_key'])[0]
        result=match([h1,h2,c],frame_closed=True,contrast_reviews=[review(first,c)])
        self.assertFalse(result['ready']);self.assertEqual(len(result['pending_contrasts']),1)

    def test_saved_reviews_ignore_outcomes_but_preserve_case_identity(self):
        h,c=case('h'),case('c',1);reviews=[review(h,c)]
        before=match([h,c],frame_closed=True,contrast_reviews=reviews)
        h['model_answer']='negative';c['detector_findings']=['alert']
        self.assertEqual(before,match([h,c],frame_closed=True,contrast_reviews=reviews))
        self.assertFalse(before['execution_authorized'])

    def test_no_harmful_group_is_not_ready(self):
        self.assertFalse(group_contrast_preview([case('r',2)])['ready'])


if __name__=='__main__':unittest.main()
