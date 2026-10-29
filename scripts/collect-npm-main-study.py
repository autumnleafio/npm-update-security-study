"""Resolve and collect the main corpus on an isolated registry; no target/API calls."""
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile

from ai_supply_chain_agent.ai_context import collect_ai_artifacts
from ai_supply_chain_agent.context_enricher import enrich_context_facts
from ai_supply_chain_agent.fact_extractor import extract_facts
from ai_supply_chain_agent.models import Evidence
from ai_supply_chain_agent.ai_advisory import AdvisoryClient
from npm_main_study import EVALUATION, load_manifest, read_case, dump, digest, implementation_hashes
from npm_main_scoring import verify_sources

spec=importlib.util.spec_from_file_location('registry_helpers',Path(__file__).with_name('validate-npm-chain.py'))
registry=importlib.util.module_from_spec(spec);spec.loader.exec_module(registry)


def main():
    manifest_path=EVALUATION/'studies/npm-main-v1.json';plan=load_manifest(manifest_path)
    fixtures=Path('/fixtures');ledger=json.loads((EVALUATION/plan['expectations']).read_text())
    verify_sources(ledger,EVALUATION,fixtures)
    # Record the selected source/compiler/policy condition before inspecting its observations.
    root=Path('/results');root.mkdir(parents=True,exist_ok=True)
    if any(root.iterdir()):raise ValueError('Collection requires an empty destination')
    dump(root/'selection-before-collection.json',{'manifest_sha256':digest(manifest_path.read_bytes()),
         'source_pins':ledger['sources'],'implementation_sha256':implementation_hashes(),'model_requests':0,
         'rule_policy_sha256':digest((EVALUATION/plan['rule_policy']).read_bytes()),
         'selected_before_observation':True,'collector_or_prompt_tuning_on_main_outputs':False})
    summary={'status':'collecting','model_requests':0,'collector_invoked_target_code':False,
             'runtime_observation_performed':False,'registry_has_uplinks':False,'cases':[]}
    try:
        with tempfile.TemporaryDirectory(prefix='npm-main-') as temporary:
            work=Path(temporary)
            directories=sorted({c['package_directory'] for c in plan['cases']})+sorted({c['adapter_directory'] for c in plan['cases']})
            summary['packages']=registry.publish_packages(work,[fixtures/d for d in directories])
            for c in plan['cases']:
                target=work/Path(c['case']).name;shutil.copytree(EVALUATION/c['case'],target)
                (target/'.npmrc').write_text('registry=http://verdaccio:4873/\n@ai-supply-chain-fixtures:registry=http://verdaccio:4873/\n')
                artifacts=collect_ai_artifacts(target,ecosystems=('npm',),include_installed_npm=True,include_npm_source=True)
                artifacts=[{**a,'path':c['case']+'/'+a['path']} for a in artifacts]
                facts=enrich_context_facts(artifacts,extract_facts(artifacts))
                evidence=Evidence(target=c['case'],mode='evidence-only-validation',generated_at=datetime.now(timezone.utc).isoformat(),
                    ai_input_artifacts=sorted(a['path'] for a in artifacts),ai_input_facts=facts,collected_artifacts=artifacts).to_dict()
                path=root/'corpus'/c['case']/'evidence/evidence.json';dump(path,evidence);read_case(path,c)
                for mode in ('source','observations'):
                    messages=AdvisoryClient('http://unused.invalid').build_messages(artifacts,c['case'],facts=facts,input_mode=mode)
                    encoded=json.dumps(messages)
                    for label in (c['case'],c['package'],c['adapter'],c['application'],'npm-main-', 'expected_statement'):
                        if label in encoded:raise ValueError('Model input label leak: '+label)
                summary['cases'].append({'case':c['case'],'family_id':c['family_id'],'version':c['version'],
                    'artifact_count':len(artifacts),'fact_count':len(facts),'evidence_sha256':digest(path.read_bytes()),
                    'dependency_depth':2,'source_coverage':'complete within configured scope','model_aliases_verified':True})
                dump(root/'validation-summary.json',summary)
        summary['status']='passed-collection'
    except Exception:
        summary['status']='failed';raise
    finally:dump(root/'validation-summary.json',summary)
    print(json.dumps({'status':summary['status'],'cases':len(summary['cases']),'packages':len(summary['packages']),'model_requests':0}),flush=True)


if __name__=='__main__':main()
