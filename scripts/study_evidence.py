"""Validate supplied npm snapshots without invoking artifact code."""
import json
from ai_supply_chain_agent.models import EvidenceFact

def read_case(path, definition):
    raw=path.read_bytes();data=json.loads(raw);artifacts=data['collected_artifacts']
    facts=[EvidenceFact(**f) for f in data['ai_input_facts']]
    group=definition['case']
    if not artifacts or any(not a['path'].startswith(group+'/') for a in artifacts):raise ValueError('Evidence belongs to another case')
    if any(a.get('truncated') or a.get('collector_invoked_target_code',a.get('executed',False)) or a.get('runtime_observation_performed') or 'diagnostic' in a['type'] for a in artifacts):
        raise ValueError('Incomplete evidence or unsupported runtime provenance')
    expected=[definition['application'],definition['adapter'],definition['package']]
    transitive=[f.details for f in facts if f.fact_type=='npm_transitive_dependency' and f.details.get('package')==definition['package']]
    if len(transitive)!=1 or any(transitive[0].get(k)!=v for k,v in {
       'version':definition['version'],'dependency_depth':2,'dependency_path_packages':expected,
       'missing':False,'invalid':False,'extraneous':False}.items()):raise ValueError('Resolved dependency path/version differs from manifest')
    direct=[f.details for f in facts if f.fact_type=='npm_direct_dependency']
    if len(direct)!=1 or direct[0].get('package')!=definition['adapter'] or direct[0].get('version')!=definition['adapter_version']:
        raise ValueError('Resolved direct dependency differs from manifest')
    inventories=[a['source_coverage'] for a in artifacts if a['type']=='npm-source-coverage']
    if len(inventories)!=3 or any(c.get('discovery_complete') is not True or any(c.get(k) for k in (
      'omitted_count','omitted_manifests','truncated_source_count','collection_error','unresolved_entries','unresolved_relative_references')) for c in inventories):
        raise ValueError('Source collection is incomplete; do not change evidence for one model')
    package_path=group+'/.installed-node-modules/'+definition['package']+'/package.json'
    manifest=next(a for a in artifacts if a['path']==package_path)
    scripts=json.loads(manifest['content']).get('scripts',{})
    if {k:v for k,v in scripts.items() if k in ('preinstall','install','postinstall','prepare')}!=definition['lifecycle']:
        raise ValueError('Lifecycle differs from manifest')
    return raw,artifacts,facts
