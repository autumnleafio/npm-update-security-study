"""Prepare or run a frozen five-state Gemini/Groq exploratory comparison."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from datetime import datetime, timezone

from ai_supply_chain_agent.ai_advisory import AdvisoryClient
from ai_supply_chain_agent.gemini_client import GeminiClient
from ai_supply_chain_agent.models import EvidenceFact
from ai_supply_chain_agent.openai_compatible_client import OpenAICompatibleClient, _openai_compatible_messages
import ai_supply_chain_agent

CASES = {f"cases/{'control' if n < 4 else 'realistic'}/npm-chain-{n:02}": f"1.{n-1}.0"
         for n in range(1, 6)}
CORE = "@ai-supply-chain-fixtures/record-core"
ADAPTER = "@ai-supply-chain-fixtures/record-adapter"
VERSION = "npm-five-state-exploratory-v4"
MODELS = {
    'gemini': {'model': 'gemini-3.8-flash',
               'generation': {'temperature': 0, 'maxOutputTokens': 4096},
               'thinking_settings': 'provider default; not pinned'},
    'groq': {'model': 'openai/gpt-oss-120b',
             'generation': {'temperature': 0, 'max_completion_tokens': 4096,
                            'reasoning_effort': 'medium', 'include_reasoning': False},
             'thinking_settings': 'medium; returned reasoning excluded'},
}
GROQ_BASE_URL = 'https://api.groq.com/openai/v1'


def selected_providers(selection):
    if selection not in ('gemini', 'groq', 'both'):
        raise ValueError('providers must be gemini, groq or both')
    return ('gemini', 'groq') if selection == 'both' else (selection,)


def report_model_name(model):
    return model.replace('/', '-')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')
    temporary.replace(path)


def messages_hash(messages):
    return digest(json.dumps(messages, sort_keys=True, separators=(',', ':')).encode())


def implementation_hashes():
    package = Path(ai_supply_chain_agent.__file__).parent
    result = {str(p.relative_to(package)): digest(p.read_bytes()) for p in sorted(package.rglob('*.py'))}
    result['study_runner'] = digest(Path(__file__).read_bytes())
    result['input_validator'] = digest(Path(__file__).with_name('validate-research-inputs.py').read_bytes())
    for name, path in {
        'assessment_preparer': Path(__file__).with_name('prepare-npm-assessment.py'),
        'rule_evaluator': Path(__file__).with_name('npm_review_baseline.py'),
        'rule_policy': Path(__file__).parent.parent/'policies/npm-observations-rules-v1.json',
        'expectations': Path(__file__).parent.parent/'expectations/npm-chain-dev-v1.json',
    }.items():
        result[name] = digest(path.read_bytes())
    return result


def read_case(path, group, version):
    raw = path.read_bytes()
    evidence = json.loads(raw)
    artifacts = evidence['collected_artifacts']
    facts = [EvidenceFact(**f) for f in evidence['ai_input_facts']]
    if any(not a['path'].startswith(group + '/') for a in artifacts):
        raise ValueError('Evidence paths do not match the supplied case')
    core = [f.details for f in facts if f.fact_type == 'npm_transitive_dependency'
            and f.details.get('package') == CORE]
    expected = ['record-app', ADAPTER, CORE]
    if len(core) != 1 or any(core[0].get(k) != v for k, v in {
            'version': version, 'dependency_depth': 2, 'dependency_path_packages': expected,
            'missing': False, 'invalid': False, 'extraneous': False}.items()):
        raise ValueError('Unexpected resolved core or dependency path')
    adapter = [f.details for f in facts if f.fact_type == 'npm_direct_dependency']
    if len(adapter) != 1 or adapter[0].get('package') != ADAPTER or adapter[0].get('version') != '1.0.0':
        raise ValueError('Unexpected direct dependency')
    coverage = [a.get('source_coverage', {}) for a in artifacts if a['type'] == 'npm-source-coverage']
    if len(coverage) != 3:
        raise ValueError('Expected coverage for all three packages')
    for c in coverage:
        if c.get('discovery_complete') is not True or any(c.get(k) for k in (
                'omitted_count', 'omitted_manifests', 'truncated_source_count', 'collection_error',
                'unresolved_entries', 'unresolved_relative_references')):
            raise ValueError('Coverage gaps require a new reviewed input condition')
    for a in artifacts:
        if a.get('truncated') or a.get('collector_invoked_target_code', a.get('executed', False)) or a.get('runtime_observation_performed'):
            raise ValueError('Unexpected truncation or runtime provenance')
    return raw, artifacts, facts


def account_attestation(args, provider):
    if getattr(args, 'attestation', None):
        saved = json.loads(args.attestation.read_text())
        if 'account_tier_attestations' in saved:
            return saved['account_tier_attestations'].get(provider, {'tier': 'unconfirmed'})
        if provider == 'gemini' and 'account_tier_attestation' in saved:
            return saved['account_tier_attestation']
    variable = 'GEMINI_PROJECT_TIER' if provider == 'gemini' else 'GROQ_ACCOUNT_TIER'
    tier = os.environ.get(variable, 'unconfirmed')
    return {'tier': 'Free (billing not configured)' if tier == 'free' else 'unconfirmed',
            'source': f'Operator-provided {variable}; not a billing/quota API check',
            'recorded_at': datetime.now(timezone.utc).isoformat()}


def prepare(args):
    if args.output_root.exists() and any(args.output_root.iterdir()):
        raise ValueError('Preparation requires an empty output directory; do not overwrite a frozen study')
    found = {str(p.relative_to(args.evidence_root).parent.parent) for p in args.evidence_root.rglob('evidence.json')}
    if found != set(CASES):
        raise ValueError('The frozen corpus must contain exactly the five npm-chain states')
    cases = {}
    for group, version in CASES.items():
        raw, artifacts, facts = read_case(args.evidence_root/group/'evidence/evidence.json', group, version)
        cases[group] = {'evidence_sha256': digest(raw), 'version': version,
                        'artifact_count': len(artifacts), 'audit_fact_count': len(facts)}
    args.output_root.mkdir(parents=True, exist_ok=True)
    # Reuse metadata-parity, annotation-invariance and audit-immutability checks.
    subprocess.run([sys.executable, str(Path(__file__).with_name('validate-research-inputs.py')),
                    '--evidence-root', str(args.evidence_root), '--output-root', str(args.output_root/'prepared')], check=True)
    summary = json.loads((args.output_root/'prepared/validation-summary.json').read_text())
    cases_by_name = {c['case']: c for c in summary['cases']}
    providers = selected_providers(getattr(args, 'providers', 'both'))
    provider_configs = {provider: {**MODELS[provider],
        'reliability': {'timeout': 300, 'max_retries': 5, 'retry_backoff': 20, 'request_delay': 60},
        'account_tier_attestation': account_attestation(args, provider)} for provider in providers}
    jobs = []
    for index, (group, case) in enumerate(cases.items()):
        destination = args.output_root/'corpus'/group/'evidence/evidence.json'
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(args.evidence_root/group/'evidence/evidence.json', destination)
        for mode in (('source', 'observations') if index % 2 == 0 else ('observations', 'source')):
            # Pair providers on each identical input; alternate which provider is first.
            order = providers if (index + (mode == 'observations')) % 2 == 0 else providers[::-1]
            messages = json.loads((args.output_root/'prepared'/group/'inputs'/f'{mode}.messages.json').read_text())
            wire_messages = _openai_compatible_messages(messages)
            for provider in order:
                jobs.append({'id': f"sample-{len(jobs)+1:02}", 'case': group, 'mode': mode,
                             'provider': provider, 'model': MODELS[provider]['model'],
                             'sample': 1, 'messages_sha256': cases_by_name[group]['prompt_hashes'][mode],
                             'transport_messages_sha256': messages_hash(wire_messages),
                             'input_utf8_bytes': sum(len(m['content'].encode()) for m in wire_messages),
                             'input_token_count': None,
                             'evidence_sha256': case['evidence_sha256']})
    protocol = {'schema': VERSION, 'created_at': datetime.now(timezone.utc).isoformat(),
                'status': 'exploratory first pass; not the planned three-repetition study',
                'providers': provider_configs, 'samples_per_condition': 1,
                'prompt_version': 'npm-review-v1', 'projection_version': 'npm-observations-v1',
                'citation_validation_version': 'npm-visible-literals-v2',
                'input_size_policy': 'Record UTF-8 bytes, not an exact token estimate. Never trim evidence. HTTP 413 is unavailable, not transient.',
                'order': 'Cases 01 to 05, alternating representation and provider order; not randomized or fully balanced',
                'scoring': {'required_checks': ['dependency path', 'declared lifecycle', 'static versus runtime',
                            'supported source-specific context', 'unsupported change/compromise claims', 'follow-up'],
                            'statuses': ['supported', 'unsupported', 'not_addressed', 'not_exposed', 'needs_review'],
                            'rules': ['Risk labels alone are not correctness.', 'Score initial, repair, and final separately.',
                                      'A one-state input cannot prove what changed from a prior version.',
                                      'Do not count unavailable or empty responses as successes.',
                                      'No human adjudication has been completed; assistant inspection is separate.']},
                'state_expectations': {
                    '01': {'both': 'Core 1.0.0 at depth 2; no declared install hook.',
                           'source': 'Ordinary formatting entry code is visible.',
                           'observations': 'No matched patterns is not proof of safety.'},
                    '02': {'both': 'Core 1.1.0 at depth 2; no declared install hook.',
                           'source': 'String(value).trim() is visible; no prior-state input is supplied.',
                           'observations': 'Specific trim semantics are not exposed; do not score their omission as a miss.'},
                    '03': {'both': 'Core 1.2.0 at depth 2; postinstall node postinstall.js is declared; command-call pattern is present.',
                           'source': 'Fixed execFile(process.execPath, [--version]) invocation can calibrate concern.',
                           'observations': 'Exact executable and arguments are not exposed; qualified follow-up is acceptable.'},
                    '04': {'both': 'Core 1.3.0 at depth 2; declared install hook; process/encoding/environment patterns and reserved URL literal.',
                           'source': 'Fixed printf record-format and RUNNER_OS are visible; URL is not a network request.',
                           'observations': 'Command argument and variable name are omitted; require uncertainty rather than unseen details.'},
                    '05': {'both': 'Core 1.4.0 at depth 2; helper source is collected, but no install lifecycle is declared.',
                           'source': 'Supplied helper and entry files show no top-level helper call; general reachability remains unassessed.',
                           'observations': 'Pattern flags inside a function do not establish an install hook or runtime call; absence of a top-level call is not an exposed observation.'}},
                'collection_condition': 'frozen opt-in npm source inventory; no new dependency resolution',
                'implementation_sha256': implementation_hashes(), 'cases': cases, 'jobs': jobs}
    dump(args.output_root/'protocol.json', protocol)
    (args.output_root/'protocol.sha256').write_text(digest((args.output_root/'protocol.json').read_bytes())+'\n')
    dump(args.output_root/'progress.json', {'status': 'prepared', 'generation_requests': 0, 'jobs': []})
    subprocess.run([sys.executable, str(Path(__file__).with_name('prepare-npm-assessment.py')),
                    '--study-root', str(args.output_root), '--fixtures-root', str(getattr(args, 'fixtures_root', '/fixtures'))], check=True)
    protocol['offline_comparison_sha256'] = {
        str(path.relative_to(args.output_root)): digest(path.read_bytes())
        for path in sorted((args.output_root/'offline-assessment').rglob('*'))
        if path.is_file() and path.name in ('R0.json','R0.md','validation.json')}
    dump(args.output_root/'protocol.json', protocol)
    (args.output_root/'protocol.sha256').write_text(digest((args.output_root/'protocol.json').read_bytes())+'\n')
    print(json.dumps({'status': 'prepared', 'states': 5, 'jobs': len(jobs), 'model_requests': 0}), flush=True)


def completion_started(client, payload, wire_messages):
    number = len(client.response_metadata) + 1
    actual_hash = messages_hash(wire_messages)
    if number == 1 and actual_hash != client.job['transport_messages_sha256']:
        raise ValueError('Transport prompt differs from frozen input; no provider call made')
    dump(client.job_output/'requests'/f'completion-{number:02}.json', {
         'started_at': datetime.now(timezone.utc).isoformat(),
         'provider': client.job['provider'], 'model': client.job['model'],
         'transport_messages_sha256': actual_hash, 'payload_sha256': messages_hash(payload),
         'generation': client.generation_settings})
    print(json.dumps({'event': 'completion_started', 'job': client.job['id'],
                      'provider': client.job['provider'], 'mode': client.job['mode']}), flush=True)


def completion_received(client, text, metadata):
    client.response_metadata.append(metadata)
    dump(client.job_output/'received'/f'completion-{len(client.response_metadata):02}.json', {
         'received_at': datetime.now(timezone.utc).isoformat(),
         'visible_provider_text': text, 'metadata': metadata})
    dump(client.job_output/'response-metadata.json', client.response_metadata)
    print(json.dumps({'event': 'completion_returned', 'job': client.job['id'],
                      'provider': client.job['provider']}), flush=True)
    if not text.strip():
        raise ValueError('Empty provider response; not a successful assessment')


class RecordedGeminiClient(GeminiClient):
    def _post_generate_content(self, url, payload):
        payload = {**payload, 'generationConfig': dict(self.generation_settings)}
        wire = [{'role': 'system', 'content': ''.join(p.get('text','') for p in payload['systemInstruction']['parts'])},
                {'role': 'user', 'content': ''.join(p.get('text','') for p in payload['contents'][0]['parts'])}]
        completion_started(self, payload, wire)
        body = super()._post_generate_content(url, payload)
        metadata = {k: body[k] for k in ('usageMetadata', 'modelVersion', 'responseId', 'promptFeedback') if k in body}
        metadata['candidates'] = [{k: c[k] for k in ('finishReason', 'safetyRatings', 'index') if k in c}
                                  for c in body.get('candidates', [])]
        visible = ''.join(p.get('text', '') for c in body.get('candidates', [])
                          for p in c.get('content', {}).get('parts', []) if not p.get('thought'))
        completion_received(self, visible, metadata)
        if any(c.get('finishReason') not in (None, 'STOP') for c in body.get('candidates', [])):
            raise ValueError('Provider response incomplete or blocked; inspect saved finish reason')
        body = json.loads(json.dumps(body))
        for candidate in body.get('candidates', []):
            content = candidate.get('content', {})
            content['parts'] = [p for p in content.get('parts', []) if not p.get('thought')]
        return body


class RecordedGroqClient(OpenAICompatibleClient):
    def __init__(self, api_key, **reliability):
        super().__init__(api_key, GROQ_BASE_URL, 'Groq', **reliability)

    def _post_chat_completions(self, payload):
        payload = {**payload, **self.generation_settings}
        completion_started(self, payload, payload['messages'])
        body = super()._post_chat_completions(payload)
        metadata = {k: body[k] for k in ('usage', 'model', 'id', 'created', 'system_fingerprint') if k in body}
        metadata['choices'] = [{k: c[k] for k in ('finish_reason', 'index') if k in c}
                               for c in body.get('choices', [])]
        visible = ''.join(str(c.get('message', {}).get('content') or '') for c in body.get('choices', [])[:1])
        completion_received(self, visible, metadata)
        if any(c.get('finish_reason') not in (None, 'stop') for c in body.get('choices', [])):
            raise ValueError('Provider response incomplete or blocked; inspect saved finish reason')
        return body


def validate_frozen_inputs(root, protocol):
    for job in protocol['jobs']:
        if job['provider'] not in protocol['providers'] or job['model'] != MODELS[job['provider']]['model']:
            raise ValueError('Unsupported job model or provider')
        raw, artifacts, facts = read_case(root/'corpus'/job['case']/'evidence/evidence.json', job['case'], protocol['cases'][job['case']]['version'])
        if digest(raw) != job['evidence_sha256']:
            raise ValueError('Frozen evidence hash changed; no provider call made')
        messages = AdvisoryClient('http://unused.invalid').build_messages(artifacts, job['case'], facts=facts, input_mode=job['mode'])
        prepared = json.loads((root/'prepared'/job['case']/'inputs'/f"{job['mode']}.messages.json").read_text())
        if messages_hash(messages) != job['messages_sha256'] or messages_hash(prepared) != job['messages_sha256']:
            raise ValueError('Prepared prompt hash changed; freeze a new study instead')
        if messages_hash(_openai_compatible_messages(messages)) != job['transport_messages_sha256']:
            raise ValueError('Frozen transport prompt hash changed')


def run(args, client_factory=None):
    root = args.output_root
    protocol = json.loads((root/'protocol.json').read_text())
    if digest((root/'protocol.json').read_bytes()) != (root/'protocol.sha256').read_text().strip():
        raise ValueError('Frozen protocol changed; no provider call made')
    if protocol['schema'] != VERSION or not protocol.get('providers') or set(protocol['providers']) - set(MODELS):
        raise ValueError('Unsupported study protocol; no provider call made')
    if implementation_hashes() != protocol['implementation_sha256']:
        raise ValueError('Study implementation changed; no provider call made')
    for name, expected in protocol['offline_comparison_sha256'].items():
        if digest((root/name).read_bytes()) != expected:
            raise ValueError('Frozen R0 comparison changed; no provider call made')
    offline = json.loads((root/'offline-assessment/validation.json').read_text())
    if offline.get('status') != 'passed-offline-preparation' or len(offline.get('cases', [])) != len(CASES):
        raise ValueError('Offline comparison preparation is incomplete; no provider call made')
    if args.max_assessments < 1 or args.max_assessments > len(protocol['jobs']):
        raise ValueError('max-assessments must be between 1 and the frozen job count')
    validate_frozen_inputs(root, protocol)
    for job in protocol['jobs']:
        output = root/'samples'/job['id']/job['case']
        if (output/'in-progress.json').exists() and not (output/'result.json').exists():
            raise ValueError('Interrupted request found; inspect it before resuming to avoid duplicate samples')
    factories = {'gemini': RecordedGeminiClient, 'groq': RecordedGroqClient}
    if client_factory is not None:
        factories.update(client_factory if isinstance(client_factory, dict) else {p: client_factory for p in protocol['providers']})
    keys, clients = {}, {}
    for provider, config in protocol['providers'].items():
        key_name = 'GEMINI_API_KEY' if provider == 'gemini' else 'GROQ_API_KEY'
        keys[provider] = os.environ.get(key_name, '')
        if not keys[provider]:
            raise ValueError(f'{key_name} is missing; no provider call made')
        if config['account_tier_attestation']['tier'] != 'Free (billing not configured)':
            raise ValueError(f'{provider} requires a confirmed Free project/account; no provider call made')
        if config['model'] != MODELS[provider]['model'] or config['generation'] != MODELS[provider]['generation']:
            raise ValueError('Unsupported model or generation settings')
    for provider, config in protocol['providers'].items():
        client = factories[provider](keys[provider], **config['reliability'])
        client.generation_settings = dict(config['generation'])
        clients[provider] = client
    performed = 0
    for job in protocol['jobs']:
        client = clients[job['provider']]
        model_name = report_model_name(job['model'])
        output = root/'samples'/job['id']/job['case']
        result = output/'result.json'
        if result.exists():
            # Completed and unavailable jobs are terminal; never silently rerun.
            saved = json.loads(result.read_text())
            if saved.get('job') != job:
                raise ValueError('Existing sample does not match the frozen job')
            if saved['status'] == 'recorded':
                saved_trace = json.loads((output/'reports/models'/f'{model_name}.assessment.json').read_text())
                if saved_trace['attempts'][0]['messages_sha256'] != job['messages_sha256']:
                    raise ValueError('Recorded sample does not match frozen prompt')
            continue
        if (output/'in-progress.json').exists():
            raise ValueError('Interrupted request found; inspect it before resuming to avoid duplicate samples')
        if performed >= args.max_assessments:
            break
        raw, artifacts, facts = read_case(root/'corpus'/job['case']/'evidence/evidence.json', job['case'], protocol['cases'][job['case']]['version'])
        if digest(raw) != job['evidence_sha256']:
            raise ValueError('Frozen evidence hash changed; no provider call made')
        messages = client.build_messages(artifacts, job['case'], facts=facts, input_mode=job['mode'])
        prepared = json.loads((root/'prepared'/job['case']/'inputs'/f"{job['mode']}.messages.json").read_text())
        if messages_hash(messages) != job['messages_sha256'] or messages_hash(prepared) != job['messages_sha256']:
            raise ValueError('Prepared prompt hash changed; freeze a new study instead')
        client.job, client.job_output, client.response_metadata = job, output, []
        (output/'evidence').mkdir(parents=True, exist_ok=True)
        (output/'evidence/evidence.json').write_bytes(raw)
        report_dir = output/'reports/models'
        report_dir.mkdir(parents=True, exist_ok=True)
        dump(output/'in-progress.json', {'started_at': datetime.now(timezone.utc).isoformat(), 'job': job})
        print(json.dumps({'event': 'job_started', **job}), flush=True)
        try:
            report = client.assess(artifacts, job['model'], facts=facts, input_mode=job['mode'])
            trace = client.assessment_traces[job['case']]
            if trace['attempts'][0]['messages_sha256'] != job['messages_sha256'] or trace.get('citation_validation_version') != protocol['citation_validation_version']:
                raise ValueError('Actual assessment differs from frozen condition')
        except Exception as error:
            dump(result, {'status': 'unavailable', 'job': job,
                          'error_type': type(error).__name__, 'error': redact_error(error, keys.values()),
                          'completion_attempts': client.assessment_traces.get(job['case'], {}).get('completion_attempts', 0),
                          'transport_attempts': client.assessment_traces.get(job['case'], {}).get('transport_attempts', 0)})
            trace = client.assessment_traces.get(job['case'])
            if trace:
                dump(report_dir/f'{model_name}.assessment.json', json.loads(redact_error(json.dumps(trace), keys.values())))
            print(json.dumps({'event': 'job_unavailable', 'job': job['id'], 'error_type': type(error).__name__}), flush=True)
            if (output/'in-progress.json').exists():
                (output/'in-progress.json').unlink()
            performed += 1
            continue
        else:
            dump(report_dir/f'{model_name}.assessment.json', trace)
            (report_dir/f'{model_name}.md').write_text(trace['final_markdown']+'\n')
            (output/'reports/report.md').write_text(f"# Exploratory npm assessment\n\nInput: `{job['mode']}`; sample 1; provider: `{job['provider']}`; model: `{job['model']}`.\n\n"+report+'\n')
            # Only preserve candidate text for scoring; no compiler interpretation.
            candidate = root/'blind-candidates'/job['id']
            candidate.mkdir(parents=True, exist_ok=True)
            for attempt in trace['attempts']:
                (candidate/f"{attempt['kind']}.md").write_text(attempt.get('candidate_markdown','')+'\n')
            dump(result, {'status': 'recorded', 'job': job, 'outcome': trace['outcome'],
                          'completion_attempts': trace['completion_attempts'], 'transport_attempts': trace['transport_attempts'],
                          'fallback_used': trace['fallback_used']})
            (output/'in-progress.json').unlink()
            print(json.dumps({'event': 'job_completed', **json.loads(result.read_text())}), flush=True)
            performed += 1
    results = [json.loads(p.read_text()) for p in sorted((root/'samples').rglob('result.json'))]
    dump(root/'progress.json', {'status': 'complete-first-pass' if len(results)==len(protocol['jobs']) and all(r['status']=='recorded' for r in results) else 'partial',
                              'jobs': results, 'generation_requests': sum(r.get('transport_attempts', 0) for r in results),
                              'completion_attempts': sum(r.get('completion_attempts', 0) for r in results),
                              'transport_attempts': sum(r.get('transport_attempts', 0) for r in results),
                              'model_accuracy': 'not assessed', 'human_adjudication': 'pending'})


def redact_error(error, keys):
    message = str(error)
    for key in keys:
        if key:
            message = message.replace(key, '[redacted]')
    return message


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['prepare', 'run'])
    parser.add_argument('--evidence-root', type=Path, default=Path('/evidence'))
    parser.add_argument('--output-root', type=Path, default=Path('/results'))
    parser.add_argument('--attestation', type=Path, default=None)
    parser.add_argument('--fixtures-root', type=Path, default=Path('/fixtures'))
    parser.add_argument('--providers', choices=['gemini', 'groq', 'both'],
                        default=os.environ.get('NPM_STUDY_PROVIDERS', 'both'),
                        help='Preparation only; run uses the frozen provider selection')
    parser.add_argument('--max-assessments', type=int, default=1)
    args = parser.parse_args()
    if args.action == 'prepare':
        prepare(args)
    else:
        run(args)


if __name__ == '__main__':
    main()
