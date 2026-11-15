import copy
import importlib.util
from pathlib import Path
import unittest

SPEC=importlib.util.spec_from_file_location('readiness',Path(__file__).resolve().parents[2]/'scripts/npm_review_readiness.py')
readiness=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(readiness)


def row(name,stratum,group=None):
    return {'candidate_id':stratum+':'+name,'package':name,'base_version':'1.0.0',
            'head_version':'1.0.1','selection_key':readiness.selection_key(name,'1.0.0','1.0.1'),
            'decision':'eligible','stratum':stratum,'group_id':group or name,
            'checks':{g:'verified' for g in readiness.GATES}}


class ReadinessTests(unittest.TestCase):
    def test_default_cannot_silently_apply_old_eight_case_quota(self):
        rows=[row(s+str(i),s) for s in readiness.STRATA for i in range(8)]
        result=readiness.selection_preview(rows)
        self.assertFalse(result['ready'])
        self.assertEqual(result['selected'],[])
        self.assertEqual(result['reason'],'group_and_control_sampling_plan_not_frozen')

    def test_canonical_alias_group_and_provenance_hold_reach_queue(self):
        progress={'popular_candidates':[], 'reported_harmful_candidates':[
            {'archive_label':'legacy-label', 'canonical_package_name':'@scope/pkg',
             'base_reference':'legacy-label@1.0.0', 'head_reference':'legacy-label@1.0.1',
             'identities_match_archive_paths':False}]}
        campaigns={'groups':[{'group_id':'shared-payload','members':['@scope/pkg']}],
                   'eligibility_holds':[{'package':'@scope/pkg','reason':'Conflicting incident version ranges.'}]}
        result=readiness.build_queue(progress,{'pairs':[]},campaigns,{'notes':[]})
        candidate=result['cases'][0]
        self.assertEqual(candidate['group_id'],'shared-payload')
        self.assertEqual(candidate['package'],'@scope/pkg')
        self.assertIn('Eligibility hold: Conflicting incident version ranges.',candidate['notes'])
        self.assertIn('source_identity',candidate['remaining_checks'])
        self.assertTrue(any(x.startswith('review_hold:') for x in candidate['remaining_checks']))
        self.assertFalse(result['selection_preview']['ready'])

    def test_source_identity_does_not_override_unresolved_provenance(self):
        candidate=row('p',readiness.STRATA[0])
        candidate['review_holds']=[{'id':'archive-provenance','status':'pending',
                                   'reason':'Retained version metadata conflicts.'}]
        with self.assertRaises(ValueError):readiness.selection_preview([candidate],1)
        candidate['decision']='pending'
        self.assertIn('review_hold:archive-provenance',readiness.blockers(candidate))

    def test_hold_resolution_needs_evidence_and_reason(self):
        candidate=row('p',readiness.STRATA[0])
        hold={'id':'archive-provenance','status':'resolved','reason':'Version conflict.'}
        candidate['review_holds']=[hold]
        with self.assertRaises(ValueError):readiness.blockers(candidate)
        hold.update(resolution='Original archive identity independently reconciled.',evidence_refs=['audit.json#p'])
        self.assertEqual(readiness.blockers(candidate),[])

    def test_malformed_duplicate_and_unknown_holds_rejected(self):
        candidate=row('p',readiness.STRATA[0]);valid={'id':'p','status':'pending','reason':'Conflict.'}
        for holds in ['pending',[valid,valid],[dict(valid,status='approved')],[dict(valid,id='')]]:
            candidate['review_holds']=holds
            with self.subTest(holds=holds),self.assertRaises(ValueError):readiness.blockers(candidate)

    def test_pending_is_not_silently_skipped(self):
        rows=[row('p'+str(i),s) for i,s in enumerate(readiness.STRATA)]
        pending=row('unreviewed',readiness.STRATA[0]);pending['decision']='pending'
        pending['checks']['criteria']='pending';rows.append(pending)
        result=readiness.selection_preview(rows,1)
        self.assertFalse(result['ready']);self.assertEqual(result['selected'],[])

    def test_incomplete_review_cannot_be_claimed_eligible(self):
        candidate=row('p',readiness.STRATA[0]);candidate['checks']['native_input_fit']='pending'
        with self.assertRaises(ValueError):readiness.selection_preview([candidate],1)

    def test_cross_stratum_package_and_campaign_not_duplicated(self):
        rows=[row('harmful',readiness.STRATA[0],'attack'),
              row('harmful',readiness.STRATA[1]),row('normal',readiness.STRATA[1]),
              row('routine',readiness.STRATA[2]),row('variant',readiness.STRATA[0],'attack')]
        result=readiness.selection_preview(rows,1)
        self.assertTrue(result['ready']);self.assertEqual(len(result['selected']),3)
        selected=[x for x in rows if x['candidate_id'] in result['selected']]
        self.assertEqual(len({x['package'] for x in selected}),3)
        self.assertEqual(len({x['group_id'] for x in selected}),3)
        self.assertFalse(result['execution_authorized'])

    def test_selection_independent_of_input_order(self):
        rows=[row(s+str(i),s) for s in readiness.STRATA for i in range(3)]
        a=readiness.selection_preview(rows,2);b=readiness.selection_preview(list(reversed(rows)),2)
        self.assertEqual(a,b)

    def test_duplicate_ids_missing_reasons_and_modified_order_rejected(self):
        item=row('p',readiness.STRATA[0])
        with self.assertRaises(ValueError):readiness.selection_preview([item,item],1)
        other=copy.deepcopy(item);other['selection_key']='0'*64
        with self.assertRaises(ValueError):readiness.selection_preview([other],1)
        other=copy.deepcopy(item);other['decision']='excluded'
        with self.assertRaises(ValueError):readiness.selection_preview([other],1)

    def test_group_shortfall_does_not_return_partial_frozen_sample(self):
        rows=[row('p',readiness.STRATA[0]),row('q',readiness.STRATA[1])]
        result=readiness.selection_preview(rows,1)
        self.assertFalse(result['ready']);self.assertEqual(result['selected'],[])
        self.assertEqual(result['reason'],'insufficient_eligible_independent_groups')


if __name__=='__main__':unittest.main()
