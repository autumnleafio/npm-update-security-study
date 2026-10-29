"""Prepare paired npm inputs from frozen audit evidence; never call a model."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path

from ai_supply_chain_agent.ai_advisory import AdvisoryClient
from ai_supply_chain_agent.models import EvidenceFact
from ai_supply_chain_agent.research_evidence import PROJECTION_VERSION, observation_facts


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence-root", type=Path, default=Path("/evidence"))
    parser.add_argument("--output-root", type=Path, default=Path("/results"))
    args = parser.parse_args()
    paths = sorted(args.evidence_root.rglob("evidence.json"))
    if not paths:
        raise SystemExit("No frozen evidence.json files found")
    summary = {"projection_version": PROJECTION_VERSION, "model_requests": 0, "cases": []}
    client = AdvisoryClient("http://unused.invalid")
    for path in paths:
        original_bytes = path.read_bytes()
        evidence = json.loads(original_bytes)
        artifacts = evidence.get("collected_artifacts")
        if not isinstance(artifacts, list):
            raise ValueError(f"Frozen evidence lacks collected_artifacts: {path}")
        facts = [EvidenceFact(**fact) for fact in evidence.get("ai_input_facts", [])]
        before = digest([artifacts, [fact.to_dict() for fact in facts]])
        group_parts = path.relative_to(args.evidence_root).parts[:-2]
        group = "/".join(group_parts) or "repository-artifacts"
        messages = {mode: client.build_messages(artifacts, group, facts=facts, input_mode=mode)
                    for mode in ("source", "observations")}
        if messages["source"][0] != messages["observations"][0]:
            raise AssertionError("Review instructions differ between representations")
        def payload(prompt):
            return json.loads(prompt[1]["content"].split("```json\n", 1)[1].rsplit("\n```", 1)[0])

        source_artifacts = payload(messages["source"])["artifacts"]
        metadata = [{key: value for key, value in artifact.items() if key != "content"}
                    for artifact in source_artifacts]
        if metadata != payload(messages["observations"])["artifacts"] or len(metadata) != len(artifacts):
            raise AssertionError("Collection metadata or artifact scope differs between representations")

        # This perturbation changes only compiler judgements, never source or
        # observational fields. Neither model-facing input should change.
        changed = copy.deepcopy(facts)
        for fact in changed:
            fact.summary = "ANNOTATION_PERTURBATION"
            fact.details["has_review_signal"] = "ANNOTATION_PERTURBATION"
            fact.details["signals"] = ["ANNOTATION_PERTURBATION"]
            fact.details["risk_signal_fact_count"] = 999
        for mode, prompt in messages.items():
            if prompt != client.build_messages(artifacts, group, facts=changed, input_mode=mode):
                raise AssertionError(f"Judgement annotation affected {mode}: {group}")
        if before != digest([artifacts, [fact.to_dict() for fact in facts]]) or path.read_bytes() != original_bytes:
            raise AssertionError(f"Audit evidence was mutated: {group}")

        output = args.output_root.joinpath(*group.split("/"), "inputs")
        output.mkdir(parents=True, exist_ok=True)
        for mode, prompt in messages.items():
            (output / f"{mode}.messages.json").write_text(json.dumps(prompt, indent=2) + "\n")
        _, mapping = observation_facts(facts)
        trace = {"observation_to_audit_fact_ids": mapping,
                 "model_path_to_audit_path": {model["path"]: audit["path"] for model, audit in zip(source_artifacts, artifacts)},
                 "evidence_sha256": hashlib.sha256(original_bytes).hexdigest(),
                 "corpus_sha256": before, "prompt_hashes": {mode: digest(prompt) for mode, prompt in messages.items()}}
        (output / "projection-trace.json").write_text(json.dumps(trace, indent=2) + "\n")
        summary["cases"].append({"case": group, **trace, "judgement_annotation_invariance": True,
                                 "shared_review_instructions": True, "audit_evidence_unchanged": True})
    summary["status"] = "passed-input-preparation"
    summary["limitations"] = ["No model responses or performance were evaluated.",
                              "The structured projection retains predefined feature-selection limitations."]
    args.output_root.mkdir(parents=True, exist_ok=True)
    (args.output_root / "validation-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"status": summary["status"], "cases": len(paths), "model_requests": 0}))


if __name__ == "__main__":
    main()
