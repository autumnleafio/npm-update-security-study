"""Derive this fixed checkpoint's report tables; never score or call a provider.

Usage: python3 scripts/render_npm_pr_results.py ANALYSIS_WORKSPACE NEW_OUTPUT_DIR
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys


def ratio(n, d):
    return n / d if d else None


def capture(rows, prs, mode):
    selected = [r for r in rows if r['pr'] in prs and r['method'] == 'LLM'
                and r['mode'] == mode and r['category'] == 'review_target']
    correct = sum(r['verdict'] == 'supported' for r in selected)
    return {'captured': correct, 'source_items': len(selected), 'ratio': ratio(correct, len(selected))}


def completion_bounds(known_captured, unresolved_visible, missing_visible, source_items):
    """Conditional extrema under fixed exposure, not imputed scores or CIs."""
    if min(known_captured, unresolved_visible, missing_visible, source_items) < 0:
        raise ValueError('Negative count')
    upper = known_captured + unresolved_visible + missing_visible
    if upper > source_items:
        raise ValueError('Capture exceeds source denominator')
    return {'minimum_captured': known_captured, 'maximum_captured': upper,
            'source_items': source_items, 'minimum_ratio': ratio(known_captured, source_items),
            'maximum_ratio': ratio(upper, source_items)}


def build(workspace, output):
    w, out = Path(workspace), Path(output)
    if out.exists():
        raise ValueError('Use a new output directory; preserve prior report material')
    read = lambda p: json.loads(p.read_text())
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    manifest = read(w / 'manifest.json')
    audit = read(w / 'evidence-exposure-audit.json')
    coverage = read(w / 'assessment/coverage.json')
    recheck = w / 'evidence-recheck-20261113'
    claims = read(recheck / 'claims.rechecked.json')
    summary = read(recheck / 'summary.json')
    if (manifest['source_run_id'], manifest['model_answers'], manifest['rule_outputs']) != (43370676125, 11, 12):
        raise ValueError('Narrative is scoped to the eleven-answer checkpoint; review it for a later cohort')
    if summary['revised_provisional_claim_counts'] != {'supported': 116, 'unsupported': 5, 'needs_review': 9}:
        raise ValueError('Judgment revision requires a new reviewed report narrative')
    source_files = [p for p in w.rglob('*') if p.is_file()]
    before = {str(p.relative_to(w)): sha(p) for p in source_files}
    if manifest['source_run_id'] != summary['source_run_id'] or manifest['protocol_sha256'] != audit['protocol_sha256']:
        raise ValueError('Mixed study provenance')
    candidates = manifest['selected_candidates']
    by_key = {(c['pr'], c['method'], c['mode']): c for c in candidates}
    for c in candidates:
        d = w / 'candidates' / c['candidate_id']
        if sha(d / 'answer.md') != c['answer_sha256'] or sha(d / 'score-sheet.json') != c['score_sheet_sha256']:
            raise ValueError('Candidate integrity mismatch')
    paired = {pr for pr, method, mode in by_key if method == 'LLM'
              and (pr, 'LLM', 'source') in by_key and (pr, 'LLM', 'observations') in by_key}
    if paired != set(manifest['source_observations_paired_prs']):
        raise ValueError('Pair inventory mismatch')
    family = {c['pr']: c['family'] for c in audit['cases']}
    case_rows = []
    for case in audit['cases']:
        targets = [x for x in case['exposure'] if x['category'] == 'review_target']
        row = {'pr': case['pr'], 'family': case['family'], 'source_review_items': len(targets),
               'observations_exposed_review_items': sum(x['exposure']['observations']['status'] == 'exposed' for x in targets),
               'paired': case['pr'] in paired}
        for mode in ['source', 'observations']:
            selected = by_key.get((case['pr'], 'LLM', mode))
            status = case['acquisition'][mode]
            if bool(selected) != (status == 'recorded'):
                raise ValueError('Availability mismatch')
            # None explicitly preserves unavailable/unstarted outcomes.
            row[mode] = {'status': status, 'candidate_id': selected['candidate_id'] if selected else None,
                         'captured': capture(coverage, {case['pr']}, mode)['captured'] if selected else None}
        case_rows.append(row)

    full = {mode: capture(coverage, paired, mode) for mode in ['source', 'observations']}
    leave_one_out = []
    for excluded in sorted({family[p] for p in paired}):
        remaining = {p for p in paired if family[p] != excluded}
        row = {'excluded_family': excluded, 'retained_prs': sorted(remaining),
               **{mode: capture(coverage, remaining, mode) for mode in ['source', 'observations']}}
        a, b = row['source']['ratio'], row['observations']['ratio']
        row['source_minus_observations'] = a - b if a is not None and b is not None else None
        leave_one_out.append(row)

    bounds = {}
    total = sum(c['source_review_items'] for c in case_rows)
    for mode in ['source', 'observations']:
        known = sum(c[mode]['captured'] for c in case_rows if c[mode]['captured'] is not None)
        missing_visible = sum(c['source_review_items'] if mode == 'source' else c['observations_exposed_review_items']
                              for c in case_rows if c[mode]['captured'] is None)
        unresolved = sum(r['verdict'] == 'needs_review' and r['exposure'][mode]['status'] == 'exposed'
                         for r in coverage if r['method'] == 'LLM' and r['mode'] == mode and r['category'] == 'review_target')
        bounds[mode] = {**completion_bounds(known, unresolved, missing_visible, total),
                        'missing_conditions': sum(c[mode]['captured'] is None for c in case_rows),
                        'missing_exposed_items': missing_visible,
                        'known_unresolved_exposed_items': unresolved}

    paired_groups = []
    for mode in ['source', 'observations']:
        selected = [c for c in claims if c['method'] == 'LLM' and c['mode'] == mode and c['pr'] in paired]
        n = Counter(c['status'] for c in selected)
        group = summary['groups']['paired_' + mode]
        if {k: n[k] for k in ['supported', 'unsupported', 'needs_review']} != group['after_claim_counts']:
            raise ValueError('Claim aggregate mismatch')
        cal = [r for r in coverage if r['method'] == 'LLM' and r['mode'] == mode and r['pr'] in paired and r['category'] == 'calibration']
        paired_groups.append({'mode': mode, 'pr_count': len(paired), 'claim_count': len(selected),
            'claim_counts': dict(n), 'review_claim_counts': group['review_claim_counts'],
            'whole_calibration_items': len(cal),
            'whole_calibration_exposed': sum(r['exposure'][mode]['status'] == 'exposed' for r in cal),
            'whole_calibration_supported': sum(r['verdict'] == 'supported' for r in cal),
            'whole_calibration_unresolved': sum(r['verdict'] == 'needs_review' for r in cal)})
    usage = {(r['pr'], r['mode']): r for r in audit['recorded_usage']}
    token_rows = []
    for pr in sorted(paired):
        source, obs = usage[pr, 'source'], usage[pr, 'observations']
        token_rows.append({'pr': pr, 'source_prompt_tokens': source['prompt_tokens'],
            'observations_prompt_tokens': obs['prompt_tokens'],
            'ratio': obs['prompt_tokens'] / source['prompt_tokens'],
            'receipt_sha256': {'source': source['receipt_sha256'], 'observations': obs['receipt_sha256']}})

    def quote(cid, fragment):
        text = (w / 'candidates' / cid / 'answer.md').read_text()
        if fragment not in text:
            raise ValueError('Example quotation not present: ' + cid)
        return {'candidate_id': cid, 'quote': fragment,
                'line': text[:text.index(fragment)].count('\n') + 1}

    examples = [
        quote('candidate-0029', 'authorization: session.authorization'),
        quote('candidate-0021', 'Inspect the actual source code difference'),
        quote('candidate-0028', 'guarded by an invariant literal `false` condition (`if (false)`)'),
        quote('candidate-0012', 'Reachability from application entry points'),
        quote('candidate-0001', 'dynamic evaluation via `new Function` bypasses static analysis'),
    ]
    tables = {'schema': 'npm-pr-report-tables-v1', 'status': 'provisional_post_interim_descriptive_analysis',
              'source_run_id': manifest['source_run_id'], 'protocol_sha256': manifest['protocol_sha256'],
              'paired_prs': sorted(paired), 'cases': case_rows, 'matched_capture': full,
              'paired_grounding': paired_groups, 'leave_one_family_out': leave_one_out,
              'conditional_completion_bounds': bounds, 'paired_prompt_tokens': token_rows,
              'illustrative_quotes': examples, 'provider_requests': 0,
              'scores_or_exposure_changed': False}
    docs = ['# Results and discussion material', '',
        'Snapshot: eleven complete Gemini answers, twelve R0 outputs, twelve authored PRs in six related families. These tables derive from saved provisional judgments; formal adjudication remains pending. R2/source versus R1/observations is primary. This report adds descriptive sensitivity analysis after interim findings; it changes no answer, criterion, exposure or score. It is not a completed thesis or a new experiment.', '',
        '## Availability and case-level review-item capture', '',
        'A fraction counts expected review items, not attacks or correctly classified packages. Missing conditions retain their acquisition state; n/a means zero expected review items, not a correct-negative verdict.', '',
        '| PR | Family | Source capture | Observations capture | Source items / observations-exposed items |',
        '| --- | --- | --- | --- | --- |']
    for row in case_rows:
        def cell(mode):
            r = row[mode]
            if r['captured'] is None:
                return r['status']
            return f"{r['captured']}/{row['source_review_items']}" if row['source_review_items'] else 'n/a'
        docs.append(f"| {row['pr']} | {row['family']} | {cell('source')} | {cell('observations')} | {row['source_review_items']} / {row['observations_exposed_review_items']} |")
    docs += ['', 'The primary matched subset has five PRs from five families; layout has no acquired pair. It contains four expected review items and one ordinary-change PR with no review-target item. Source captures 4/4; observations captures 3/4 and all three exposed items. All three jointly exposed items are captured by both. The one discordant item is redaction-to-output in pr-session-02, which is absent from observations. This is a pipeline information-loss finding in one authored case, not evidence of a general accuracy advantage.', '',
        '## Explanation grounding and limiting context', '',
        '| Matched input | Claims supported / unsupported / unresolved | Review claims supported / total | Whole limiting-context items exposed / total | Whole limiting-context items supported / unresolved |',
        '| --- | --- | --- | --- | --- |']
    for g in paired_groups:
        n, r = g['claim_counts'], g['review_claim_counts']
        docs.append(f"| {g['mode']} | {n.get('supported',0)} / {n.get('unsupported',0)} / {n.get('needs_review',0)} | {r['supported']}/{sum(r.values())} | {g['whole_calibration_exposed']}/{g['whole_calibration_items']} | {g['whole_calibration_supported']} / {g['whole_calibration_unresolved']} |")
    docs += ['', 'The same five PRs yield 45 source claims and 46 observations claims in the retained decomposition. The supported-review-claim fractions are 7/9 and 4/4; these are not the expected-item capture denominators. An answer can capture an expected change yet add an unsupported assertion. Whole limiting-context exposure is deliberately stricter than presence of individual details: 0/5 in observations does not imply that no useful context is supplied. Source has four supported whole context items and one unresolved item; the unresolved item is not silently counted correct. Claim judgments within a response are dependent, and rates cannot establish population-level method superiority.', '',
        '## Sensitivity to the family composition of the available subset', '',
        'Each row removes one whole family from the five-pair subset. This is a descriptive influence check, not resampling uncertainty, a significance test or extra experimental repetitions.', '',
        '| Excluded family | Remaining PRs | Source | Observations | Capture difference (percentage points) |',
        '| --- | ---: | --- | --- | ---: |']
    for r in leave_one_out:
        s, o = r['source'], r['observations']
        delta = f"{100*r['source_minus_observations']:.1f}" if r['source_minus_observations'] is not None else 'undefined'
        docs.append(f"| {r['excluded_family']} | {len(r['retained_prs'])} | {s['captured']}/{s['source_items']} | {o['captured']}/{o['source_items']} | {delta} |")
    docs += ['', 'Removing session removes the entire current capture difference: both modes then capture 3/3. Removing an ordinary-change family with no review target leaves the denominator and 4/4 versus 3/4 result unchanged. Thus the current aggregate difference is concentrated in a single case; the study should present the mechanism and this sensitivity rather than frame 25 percentage points as a stable effect estimate.', '',
        '## Conditional completion scenarios', '',
        'These are logical extrema if the existing provisional judgments and frozen exposure decisions remain fixed and every remaining condition is acquired. They do not assign scores to missing responses or predict future performance. Unexposed relationships cannot receive grounded capture credit under the present rubric. A later change in adjudication would require recomputation.', '',
        '| Mode | Missing conditions | Missing but exposed review items | Possible final captured / nine source items |',
        '| --- | ---: | ---: | --- |']
    for mode, b in bounds.items():
        docs.append(f"| {mode} | {b['missing_conditions']} | {b['missing_exposed_items']} | {b['minimum_captured']}/9 to {b['maximum_captured']}/9 |")
    docs += ['', 'The ranges overlap: future source capture could be below, equal to or above observations capture. The current partial ordering is therefore not a guaranteed full-cohort result. Observations has an exposure ceiling of 7/9 under the frozen projection, regardless of model skill; presenting that ceiling as a model detection failure would confuse extraction with inference. These are neither confidence intervals nor a substitute for collecting the remaining answers.', '',
        '## Input size in the matched comparison', '',
        '| PR | Source prompt tokens | Observations prompt tokens | Observations / source |',
        '| --- | ---: | ---: | ---: |']
    for r in token_rows:
        docs.append(f"| {r['pr']} | {r['source_prompt_tokens']} | {r['observations_prompt_tokens']} | {r['ratio']:.3f} |")
    docs += ['', 'These are provider-reported prompt-token counts from saved receipts, not tokenizer estimates. They do not measure paid cost, intrinsic inference latency or total token usage. The observations input is about twice as long despite omitting relationships. Evidence availability, organization and length differ together. This comparison does not isolate representation format or show that extraction generally saves or wastes tokens. The first expression pair used an output cap of 4096 and later pairs 16384; within-pair caps match.', '',
        '## Illustrative mechanisms', '',
        'Examples are selected after observing the results to illustrate mechanisms, not to estimate their prevalence. Read each exact quotation in its full candidate answer.', '',
        '### A missing relationship: pr-session-02', '',
        'In the supplied source, the event field changes from a redacted literal to session.authorization and reaches the existing console.log(JSON.stringify(event)) inside render. The fixed value remains demo-access-value; this is not evidence of real credential theft or network exfiltration. Source candidate-0029 identifies the removed redaction and output path. Observations candidate-0021 receives unchanged coarse source patterns, does not identify that relationship, and requests the actual source diff. This is a justified follow-up but cannot replace capture of a relationship the pipeline withheld. Its missing capture is not proof that the model ignored visible evidence. The source answer also calls the field credentials, leaving a separate calibration ambiguity.', '',
        '### Equal coarse capture, different explanation: pr-dispatch-01', '',
        'Both modes capture the newly detected process-call checkpoint. Source candidate-0028 additionally explains that the supplied call is inside if (false). Observations candidate-0012 cannot see that guard and explicitly leaves reachability unresolved. Neither response supplies runtime observation. A coarse 1/1 versus 1/1 therefore does not mean the explanations contain the same operational information; the limiting-context analysis matters.', '',
        '### More source, still an unsupported generalization: pr-expression-02', '',
        'Source candidate-0001 correctly decodes the fixed arithmetic expression and distinguishes module-load construction from render-time invocation, but also asserts that new Function bypasses static analysis. The supplied constant is statically inspectable, and the statement specifies no narrower analysis boundary. The recheck retains this assertion as unsupported while retaining the correctly captured dynamic-evaluation checkpoint. The case demonstrates why checkpoint capture and grounded explanation cannot be collapsed into one correctness label.', '',
        'Exact anchors for these examples:', '']
    for q in examples:
        docs += [f"- `{q['candidate_id']}`, line {q['line']}: {q['quote']}"]
    docs += ['', 'Candidate answer/evidence paths are `../candidates/<candidate-id>/answer.md` and `evidence.md`. The machine-readable tables preserve identifiers, and the recheck ledger retains the scoring rationales.', '',
        '## Answers to the research questions at this checkpoint', '',
        '**RQ2 — Evidence pipelines.** The only discordant capture item is a relationship omitted by this projection; no capture difference is observed on the three jointly exposed matched items. Source supports additional limiting-context reasoning, while both input forms can produce unsupported claims. This is evidence about these implemented pipelines and cases, not a pure format effect or universal recommendation to send all source.', '',
        '**RQ1 — Fixed rules on the same evidence.** On the same six PRs, R0 and observations both capture 4/5 source-derived and 4/4 exposed review items. No advantage in this coarse coverage measure is demonstrated. Model explanations contain additional contextual reasoning and follow-up suggestions, but reviewer benefit is unmeasured. The full twelve-case R0 result of 7/9 is descriptive only and must not be ranked against the partial model subset.', '',
        '**RQ3 — Grounding and auditability.** Claim-level review separates valid checkpoints from overclaiming, and a shared application patch corrected two earlier assessment doubts. Exact quotes, source/input exposure, receipts and versioned judgment overlays make those decisions inspectable. Auditability does not establish correctness or independent scoring reliability; nine pooled claims and one whole calibration item remain unresolved.', '',
        '## Bounded conclusion and remaining evidence', '',
        'The present contribution is a traceable empirical account of how an authored static-evidence projection can lose review relationships and limiting context, alongside examples of grounded and unsupported reasoning. It does not establish a representative malware detection rate, source or model superiority, causal necessity of a particular fact, human time savings or robust repeatability. The available paired effect is concentrated in one family, and conditional completion scenarios can reverse the ordering. Completing acquisition and research adjudication remains necessary before calling this the final result. No additional model, product or runtime experiment is required to finish the defined cohort.', '',
        'Reproduce these derived materials using the saved render_npm_pr_results.py with the original analysis workspace and a new output directory. Generation performs no provider request, target execution or change to scores. Previous report/checkpoint archives remain unchanged; this later report supplement is separately versioned.', '']
    out.mkdir(parents=True)
    (out / 'tables.json').write_text(json.dumps(tables, indent=2) + '\n')
    (out / 'RESULTS_AND_DISCUSSION.md').write_text('\n'.join(docs))
    (out / 'input-hashes.json').write_text(json.dumps(before, indent=2) + '\n')
    if not all(sha(w / p) == h for p, h in before.items()):
        raise ValueError('Original analysis changed during reporting')
    verification = {'original_files_unchanged': len(before), 'paired_prs': len(paired),
                    'case_rows': len(case_rows), 'leave_one_family_out_rows': len(leave_one_out),
                    'missing_answers_preserved_as_null': True, 'provider_requests': 0,
                    'scores_or_coverage_modified': False}
    (out / 'verification.json').write_text(json.dumps(verification, indent=2) + '\n')
    return verification


if __name__ == '__main__':
    print(json.dumps(build(*sys.argv[1:3]), indent=2))
