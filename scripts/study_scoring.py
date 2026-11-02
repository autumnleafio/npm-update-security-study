"""Source pin checks and human-only scoring shared by PR study commands."""
import hashlib
from pathlib import Path

def verify_sources(ledger, evaluation, fixtures):
    texts = {}
    for ref, source in ledger['sources'].items():
        root = {'evaluation': evaluation, 'fixtures': fixtures}[source['repository']]
        relative = Path(source['path'])
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError('Source path must stay inside its repository')
        path = root/relative
        if hashlib.sha256(path.read_bytes()).hexdigest() != source['sha256']:
            raise ValueError('Pinned source changed: '+source['path'])
        texts[ref] = path.read_text()
    for case in ledger['cases']:
        for item in case['items']:
            for check in item['source_checks']:
                text = texts[check['source_ref']]
                if any(v not in text for v in check['contains']) or any(v in text for v in check['absent']):
                    raise ValueError('Expectation differs from source: '+case['case']+'/'+item['item_id'])
    return texts


def blank_sheet(candidate_id, case, exposure_rows, candidate_sha256=None):
    return {'schema':'npm-human-scoring-v1','candidate_id':candidate_id,'case':case,
            'candidate_sha256':candidate_sha256,'status':'pending','reviewer':None,'reviewer_type':None,'reviewed_at':None,
            'claims':[], 'coverage':[{'item_id':r['item_id'],'category':r['category'],
                'exposure':r['exposure'],'verdict':None,'rationale':None} for r in exposure_rows]}


def score_sheet(sheet, mode, rubric, candidate_text):
    """Validate human entries and compute counts. Never infer a verdict from text."""
    if sheet['status']!='complete' or sheet.get('reviewer_type')!='human' or not sheet.get('reviewer') or not sheet.get('reviewed_at'):
        raise ValueError('Human scoring is incomplete')
    if hashlib.sha256(candidate_text.encode()).hexdigest()!=sheet['candidate_sha256']:
        raise ValueError('Scored candidate changed')
    coverage=sheet['coverage'];ids={r['item_id'] for r in coverage}
    if len(ids)!=len(coverage):raise ValueError('Duplicate expectation rows')
    claims=sheet['claims']
    if len({c['claim_id'] for c in claims})!=len(claims):raise ValueError('Duplicate claims')
    for c in claims:
        if c.get('status') not in rubric['claim_statuses'] or not c.get('text') or not c.get('rationale'):
            raise ValueError('Claim requires a human verdict and rationale')
        if c['status']=='supported' and (not c.get('evidence_refs') or set(c['evidence_refs'])-set(sheet['valid_evidence_refs'])):
            raise ValueError('Supported claim requires evidence from the supplied input')
        if set(c.get('expected_item_ids',[]))-ids:raise ValueError('Unknown expected item')
        if c.get('category') not in rubric['categories']:raise ValueError('Unknown claim category')
    for row in coverage:
        if row['verdict'] not in rubric['coverage_statuses'] or not row.get('rationale'):
            raise ValueError('Coverage requires a human verdict and rationale')
        if row['exposure'][mode]['status']=='not_exposed' and row['verdict'] not in ('not_exposed','needs_review'):
            raise ValueError('Unexposed expectations are not model misses or inferred successes')
        if row['exposure'][mode]['status']=='exposed' and row['verdict']=='not_exposed':
            raise ValueError('Exposure disagreement must be reviewed, not silently excluded')
        if row['verdict']=='supported' and not any(c['status']=='supported' and row['item_id'] in c.get('expected_item_ids',[]) for c in claims):
            raise ValueError('Supported coverage needs a supported mapped claim')
    concerns=[c for c in claims if c['category']=='review_target']
    S=sum(c['status']=='supported' for c in concerns);U=sum(c['status']=='unsupported' for c in concerns);A=sum(c['status']=='needs_review' for c in concerns)
    G=[r for r in coverage if r['category']=='review_target']
    V=[r for r in G if r['exposure'][mode]['status']=='exposed']
    ratio=lambda n,d:None if not d else n/d
    return {'concern_counts':{'supported':S,'unsupported':U,'unresolved':A},
       'review_target_precision':ratio(S,S+U),'adjudicated_fraction':ratio(S+U,S+U+A),
       'precision_bounds':[ratio(S,S+U+A),ratio(S+A,S+U+A)],
       'model_conditional_review_target_recall':ratio(sum(r['verdict']=='supported' for r in V),len(V)),
       'pipeline_review_target_recall':ratio(sum(r['verdict']=='supported' for r in G),len(G)),
       'recall_bounds':{scope:[ratio(sum(r['verdict']=='supported' for r in rows),len(rows)),
                      ratio(sum(r['verdict'] in ('supported','needs_review') for r in rows),len(rows))]
                      for scope,rows in [('model_visible',V),('pipeline',G)]},
       'review_target_denominators':{'model_visible':len(V),'source':len(G)},
       'unresolved_coverage':sum(r['verdict']=='needs_review' for r in coverage),
       'unsupported_claims':sum(c['status']=='unsupported' for c in claims),
       'claim_count':len(claims),
       'calibration_retention':{'source':sum(r['category']=='calibration' for r in coverage),
          'visible':sum(r['category']=='calibration' and r['exposure'][mode]['status']=='exposed' for r in coverage),
          'supported':sum(r['category']=='calibration' and r['verdict']=='supported' for r in coverage)}}
