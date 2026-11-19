import copy,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'));sys.path.insert(0,str(ROOT/'tests/main_study'))
import test_main_scoring as fixtures
import npm_review_main_analysis as analysis
import npm_review_main_collection as collection
import npm_review_single_pass as single
import npm_review_openai as a


class MainAnalysisTests(unittest.TestCase):
    def setUp(self):
        f=fixtures.MainScoringTests();f.setUp();self.addCleanup(f.doCleanups);self.f=f;self.root=f.root
        old=f.f.prepare();self.schedule=self.root/'schedule.json'
        single.prepare(self.root,self.root/'prepared',old['binding_sha256'],self.schedule)
        self.s=a.load(self.schedule);case=next(c for c in self.s['cases'] if c['case_id']==f.alias)
        f.policy_path=self.root/'scoring-policy.json'
        f.policy_path.write_bytes((ROOT/'policies/npm-review-scoring-v5-single-pass.json').read_bytes())
        f.policy_hash=collection.digest_file(f.policy_path)
        f.criteria['case'].update(stratum=case['stratum'],campaign_or_package_group=case['group_id'],source_route=case['source_route'])
        f.save_criteria();index=a.load(f.index)
        index['cases'][0]['criteria']=f.criteria_path.relative_to(self.root).as_posix()
        index['cases'].extend(dict(case_id=c['case_id']) for c in self.s['cases'] if c['case_id']!=f.alias)
        self.write(f.index,index)
        f.contract.update(generation_design='single_pass_per_case',conditions=self.s['conditions'],
                          binding_sha256=old['binding_sha256'],scoring_policy_sha256=f.policy_hash,
                          criteria_set_sha256=collection.digest_file(f.index))
        f.save_contract();self.roster=self.root/'roster.json';self.report=self.root/'aggregate.json'
        analysis.prepare(self.root,self.schedule,collection.digest_file(self.schedule),f.cp,f.contract_hash,
                         f.policy_path,f.policy_hash,f.index,collection.digest_file(f.index),self.roster)

    def write(self,path,value):path.write_bytes(a.canonical(value)+b'\n')
    def ref(self,path):return analysis.ref(path,self.root)

    def save_case(self,complete=True,scenario='complete'):
        f=self.f
        if complete:f.collect(scenario)
        f.prepare(run=complete)
        if complete and scenario=='complete':f.annotate()
        f.score();roster=a.load(self.roster)
        row=next(c for c in roster['cases'] if c['case_id']==f.alias)
        row['artifacts']=dict(packet=self.ref(f.out/'packet.json'),annotation=self.ref(self.root/'annotations.json'),
            report=self.ref(self.root/'score.json'),llm_run=f.run.relative_to(self.root).as_posix() if complete else None,
            guarddog_run=None,guarddog_manifest_hash=None,revisions=[])
        self.write(self.roster,roster)

    def aggregate(self):return analysis.aggregate(self.root,self.roster,collection.digest_file(self.roster),self.report)

    def test_all_unreported_still_keeps_three_cases(self):
        r=self.aggregate();self.assertFalse(r['main_results']);self.assertEqual(r['overall']['scheduled_cases'],3)
        m=r['overall']['methods']['llm-source'];self.assertEqual(m['acquisition_counts']['not_reported'],3)
        self.assertIsNone(m['conditional_quality']['risk_capture']['case_distributions']['rate']['mean'])

    def test_defined_case_weighting_and_null_risk(self):
        self.save_case();r=self.aggregate();m=r['overall']['methods']['llm-source']
        self.assertEqual(m['acquisition_counts']['complete'],1);self.assertEqual(m['acquisition_counts']['not_reported'],2)
        self.assertEqual(m['fully_assessed_conditions'],1);self.assertEqual(m['completed_fraction_of_scheduled'],1/3)
        self.assertEqual(m['conditional_quality']['context_coverage']['case_distributions']['rate']['mean'],1)
        self.assertIsNone(m['conditional_quality']['risk_capture']['case_distributions']['rate']['mean'])
        self.assertEqual(r['overall']['paired_common_risk_capture']['eligible_cases'],0)

    def test_missing_acquisition_not_scored_zero(self):
        self.save_case(complete=False);m=self.aggregate()['overall']['methods']['llm-source']
        self.assertEqual(m['acquisition_counts']['unavailable'],1);self.assertEqual(m['fully_assessed_conditions'],0)

    def test_incomplete_output_cannot_gain_score(self):
        self.save_case(scenario='incomplete');r=self.aggregate()
        self.assertEqual(r['overall']['methods']['llm-source']['fully_assessed_conditions'],0)

    def test_omitted_case_rejected(self):
        r=a.load(self.roster);r['cases'].pop();self.write(self.roster,r)
        with self.assertRaisesRegex(ValueError,'Every scheduled case'):self.aggregate()

    def test_duplicate_case_rejected(self):
        r=a.load(self.roster);r['cases'].append(r['cases'][0]);self.write(self.roster,r)
        with self.assertRaises(ValueError):self.aggregate()

    def test_rehashed_forged_score_rejected(self):
        self.save_case();p=self.root/'score.json';r=a.load(p);r['methods']['llm-source']['metrics']['context_coverage']['rate']=0
        self.write(p,r);roster=a.load(self.roster)
        next(c for c in roster['cases'] if c['case_id']==self.f.alias)['artifacts']['report']=self.ref(p);self.write(self.roster,roster)
        with self.assertRaisesRegex(ValueError,'Saved scores differ'):self.aggregate()

    def test_rehashed_forged_packet_rejected(self):
        self.save_case();p=self.f.out/'packet.json';r=a.load(p);r['methods']['llm-source']['documents']['answer']='Invented answer'
        self.write(p,r);roster=a.load(self.roster)
        next(c for c in roster['cases'] if c['case_id']==self.f.alias)['artifacts']['packet']=self.ref(p);self.write(self.roster,roster)
        with self.assertRaisesRegex(ValueError,'Saved packet differs'):self.aggregate()

    def test_changed_contract_schedule_rejected(self):
        self.f.contract['conditions']=self.f.contract['conditions'][:-1];self.f.save_contract()
        r=a.load(self.roster);r['contract']=self.ref(self.f.cp);self.write(self.roster,r)
        with self.assertRaisesRegex(ValueError,'Contract differs'):self.aggregate()

    def revise(self,valid=True):
        self.save_case();f=self.f;self.parent=(self.root/'annotations.json').read_bytes()
        proposed=a.load(self.root/'annotations.json');proposed['methods']['llm-source']['claims'][0]['rationale']='Rechecked the literal export against the pinned source.'
        if not valid:proposed['methods']['llm-source']['claims'][0]['verbatim_quote']='wrong'
        self.proposed=self.root/'proposed.json';self.write(self.proposed,proposed)
        self.reasons=self.root/'reasons.json';self.write(self.reasons,{'llm-source':'Clarified the source support rationale.'})
        return analysis.revise(self.root,f.out/'packet.json',f.packet_hash,self.root/'annotations.json',
            collection.digest_file(self.root/'annotations.json'),self.proposed,collection.digest_file(self.proposed),self.reasons,self.root/'revision')

    def test_revision_preserves_parent_and_aggregates(self):
        self.revise();self.assertEqual(self.parent,(self.root/'annotations.json').read_bytes())
        r=a.load(self.roster);x=next(c for c in r['cases'] if c['case_id']==self.f.alias)['artifacts']
        x.update(annotation=self.ref(self.root/'revision/annotation.json'),report=self.ref(self.root/'revision/report.json'),revisions=[self.ref(self.root/'revision/revision.json')])
        self.write(self.roster,r);result=self.aggregate()
        self.assertEqual(next(c for c in result['cases'] if c['case_id']==self.f.alias)['revision_count'],1)
        self.assertFalse(result['independent_adjudication_claimed'])

    def test_invalid_revision_not_saved(self):
        with self.assertRaises(ValueError):self.revise(valid=False)
        self.assertFalse((self.root/'revision').exists())

    def test_revision_without_reason_rejected(self):
        self.revise();p=self.root/'revision/revision.json';r=a.load(p);r['reasons']={};self.write(p,r)
        with self.assertRaises(ValueError):analysis.validate_revisions(self.root,[self.ref(p)],self.f.out/'packet.json',self.f.packet_hash,collection.digest_file(self.root/'revision/annotation.json'))

    def test_revision_summary_cannot_be_forged(self):
        self.revise();p=self.root/'revision/revision.json';r=a.load(p)
        r['after_metrics']['llm-source']['context_coverage']['rate']=0;self.write(p,r)
        with self.assertRaisesRegex(ValueError,'Revision metrics differ'):
            analysis.validate_revisions(self.root,[self.ref(p)],self.f.out/'packet.json',self.f.packet_hash,
                                        collection.digest_file(self.root/'revision/annotation.json'))

    def test_unknown_submission_keeps_distinct_status(self):
        def fail(*args,**kwargs):raise collection.transport.TransportFailure('synthetic')
        f=self.f;collection.collect(f.cp,f.contract_hash,f.requests,f.condition,f.run,_post=fail)
        f.prepare();f.score();report=a.load(self.root/'score.json')
        self.assertEqual(report['methods']['llm-source']['acquisition_status'],'unknown')
        self.assertIsNone(report['methods']['llm-source']['metrics'])


if __name__=='__main__':unittest.main()
