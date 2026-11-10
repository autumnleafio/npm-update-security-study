"""Collect selected paired npm snapshots using an isolated registry; no model calls."""
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import tempfile
from ai_supply_chain_agent.ai_context import collect_ai_artifacts
from ai_supply_chain_agent.context_enricher import enrich_context_facts
from ai_supply_chain_agent.fact_extractor import extract_facts
from ai_supply_chain_agent.models import Evidence
from npm_pr_study import ROOT, manifest, implementation_hashes, verify_artifact_sources
from npm_pr_inputs import relative_file
from npm_registry import publish_packages
from study_runtime import dump, digest
from study_evidence import read_case
from study_scoring import verify_sources


def selected_snapshots(plan, snapshots):
    if snapshots.get('schema') != 'npm-snapshots-v2':
        raise ValueError('Unsupported snapshot manifest')
    definitions = {c['case']: c for c in snapshots['cases']}
    if len(definitions) != len(snapshots['cases']):
        raise ValueError('Duplicate snapshot definitions')
    required = {p[side + '_case'] for p in plan['prs'] for side in ('base', 'head')}
    if required - definitions.keys():
        raise ValueError('Unknown base/head snapshot')
    return [definitions[key] for key in sorted(required)]


def main():
    manifest_path=ROOT/'studies/npm-pr-v4.json';plan=manifest(manifest_path)
    snapshots_path=relative_file(ROOT,plan['source_manifest'])
    definitions=selected_snapshots(plan,json.loads(snapshots_path.read_text()))
    fixtures=Path('/fixtures');ledger=json.loads(relative_file(ROOT,plan['expectations']).read_text())
    verify_sources(ledger,ROOT,fixtures)
    root=Path('/collection');root.mkdir(parents=True,exist_ok=True)
    if any(root.iterdir()):raise ValueError('Collection requires an empty destination')
    dump(root/'selection-before-collection.json',{'manifest_sha256':digest(manifest_path.read_bytes()),
        'snapshot_manifest_sha256':digest(snapshots_path.read_bytes()),'source_pins':ledger['sources'],
        'implementation_sha256':implementation_hashes(),'model_requests':0,
        'selected_snapshots':[c['case'] for c in definitions],'selected_before_observation':True})
    summary={'status':'collecting','model_requests':0,'collector_invoked_target_code':False,
             'runtime_observation_performed':False,'registry_has_uplinks':False,'cases':[]}
    try:
        with tempfile.TemporaryDirectory(prefix='npm-main-') as temporary:
            work=Path(temporary)
            directories=sorted({c['package_directory'] for c in definitions})+sorted({c['adapter_directory'] for c in definitions})
            summary['packages']=publish_packages(work,[fixtures/d for d in directories])
            for c in definitions:
                target=work/Path(c['case']).name;shutil.copytree(ROOT/c['case'],target)
                (target/'.npmrc').write_text('registry=http://verdaccio:4873/\n@ai-supply-chain-fixtures:registry=http://verdaccio:4873/\n')
                artifacts=collect_ai_artifacts(target,ecosystems=('npm',),include_installed_npm=True,include_npm_source=True)
                artifacts=[{**a,'path':c['case']+'/'+a['path']} for a in artifacts]
                facts=enrich_context_facts(artifacts,extract_facts(artifacts))
                evidence=Evidence(target=c['case'],mode='evidence-only-validation',generated_at=datetime.now(timezone.utc).isoformat(),
                    ai_input_artifacts=sorted(a['path'] for a in artifacts),ai_input_facts=facts,collected_artifacts=artifacts).to_dict()
                path=root/'corpus'/c['case']/'evidence/evidence.json';dump(path,evidence);_,checked_artifacts,checked_facts=read_case(path,c)
                verify_artifact_sources(checked_artifacts,checked_facts,c,fixtures)
                summary['cases'].append({'case':c['case'],'family_id':c['family_id'],'version':c['version'],
                    'artifact_count':len(artifacts),'fact_count':len(facts),'evidence_sha256':digest(path.read_bytes()),
                    'dependency_depth':2,'source_coverage':'complete within configured scope'})
                dump(root/'validation-summary.json',summary)
        summary['status']='passed-collection'
    except Exception:
        summary['status']='failed';raise
    finally:dump(root/'validation-summary.json',summary)
    print(json.dumps({'status':summary['status'],'cases':len(summary['cases']),'packages':len(summary['packages']),'model_requests':0}),flush=True)


if __name__=='__main__':main()
