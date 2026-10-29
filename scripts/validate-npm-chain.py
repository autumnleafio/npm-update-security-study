"""Validate the npm pilot in Docker without invoking packages or AI providers."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request

from ai_supply_chain_agent.ai_context import collect_ai_artifacts
from ai_supply_chain_agent.context_enricher import enrich_context_facts
from ai_supply_chain_agent.evidence_diff import build_evidence_diff, render_evidence_diff_markdown
from ai_supply_chain_agent.fact_extractor import extract_facts
from ai_supply_chain_agent.model_input_blinding import blind_model_group
from ai_supply_chain_agent.models import Evidence

REGISTRY = "http://verdaccio:4873"
SCOPE = "@ai-supply-chain-fixtures/"
ADAPTER = SCOPE + "record-adapter"
CORE = SCOPE + "record-core"
APPLICATION = "record-app"
EVALUATION = Path("/evaluation")
FIXTURES = Path("/fixtures/npm/packages")
RESULTS = Path("/results")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def run(arguments, *, cwd=None, env=None):
    result = subprocess.run(arguments, cwd=cwd, env=env, text=True,
                            capture_output=True, timeout=180)
    if result.returncode:
        raise RuntimeError(f"{arguments[0:2]} failed: {result.stderr[-2000:]}")
    return result.stdout


def publish_packages(work, package_dirs=None):
    for attempt in range(30):
        try:
            with urllib.request.urlopen(REGISTRY + "/-/ping", timeout=2):
                break
        except (urllib.error.URLError, TimeoutError):
            if attempt == 29:
                raise RuntimeError("Local registry did not become ready")
            time.sleep(1)
    payload = json.dumps({"name": "chain-publisher", "password": "local-chain-password",
                          "email": "publisher@example.invalid", "type": "user",
                          "roles": []}).encode()
    request = urllib.request.Request(
        REGISTRY + "/-/user/org.couchdb.user:chain-publisher", data=payload,
        headers={"Content-Type": "application/json"}, method="PUT")
    with urllib.request.urlopen(request, timeout=15) as response:
        token = json.load(response)["token"]
    config = work / "publisher.npmrc"
    config.write_text(f"registry={REGISTRY}/\n//verdaccio:4873/:_authToken={token}\n")
    environment = dict(os.environ, npm_config_cache=str(work / "npm-cache"))
    if package_dirs is None:
        package_dirs = [FIXTURES / f"record-core-1.{i}.0" for i in range(5)]
        package_dirs.append(FIXTURES / "record-adapter")
    inventory = []
    for directory in package_dirs:
        package = json.loads((directory / "package.json").read_text())
        packed = json.loads(run(["npm", "pack", str(directory), "--dry-run", "--json",
                                 "--ignore-scripts", "--userconfig", str(config)],
                                cwd=work, env=environment))[0]
        files = sorted(item["path"] for item in packed["files"])
        require(files == sorted(["package.json", *package["files"]]),
                f"Unexpected packaged files: {directory.name}: {files}")
        for name in files:
            if name.endswith((".js", ".cjs", ".mjs")):
                # Syntax parsing only; do not load modules or run lifecycle code.
                run(["node", "--check", str(directory / name)])
        run(["npm", "publish", str(directory), "--registry", REGISTRY,
             "--access", "public", "--ignore-scripts", "--userconfig", str(config)],
            cwd=work, env=environment)
        inventory.append({"name": package["name"], "version": package["version"],
                          "packaged_files": files})
    return inventory


def inspect_case(state, work, *, include_source=False):
    tier = "control" if state <= 3 else "realistic"
    group = f"cases/{tier}/npm-chain-{state:02d}"
    original = EVALUATION / group
    condition = "package-source" if include_source else "legacy"
    target = work / f"{condition}-state-{state:02d}"
    shutil.copytree(original, target)
    # Same isolated registry for every state. npm config is not advisory input.
    (target / ".npmrc").write_text(f"registry={REGISTRY}/\n{SCOPE[:-1]}:registry={REGISTRY}/\n")
    artifacts = collect_ai_artifacts(target, ecosystems=("npm",),
                                     include_installed_npm=True, include_npm_source=include_source)
    diagnostics = [a["path"] for a in artifacts if "diagnostic" in a["type"]]
    require(not diagnostics, f"Collection failed: {group}: {diagnostics}")
    require(not any(a.get("truncated") for a in artifacts), f"Truncation: {group}")
    artifacts = [{**a, "path": f"{group}/{a['path']}"} for a in artifacts]
    facts = enrich_context_facts(artifacts, extract_facts(artifacts))
    core_facts = [f for f in facts if f.fact_type == "npm_transitive_dependency"
                  and f.details.get("package") == CORE]
    require(len(core_facts) == 1, f"Missing or duplicate transitive core: {group}")
    details = core_facts[0].details
    require(details["version"] == f"1.{state-1}.0", f"Incorrect core version: {group}")
    require(details["dependency_depth"] == 2, f"Incorrect core depth: {group}")
    require(details["dependency_path_packages"] == [APPLICATION, ADAPTER, CORE],
            f"Incorrect dependency path: {group}")
    require(not any(details[key] for key in ("invalid", "missing", "extraneous")),
            f"Invalid dependency tree: {group}")
    direct = [f for f in facts if f.fact_type == "npm_direct_dependency"
              and f.details.get("package") == ADAPTER]
    require(len(direct) == 1 and direct[0].details["version"] == "1.0.0",
            f"Direct dependency changed: {group}")
    require(all(not f.collector_invoked_target_code and not f.runtime_observation_performed
                for f in facts), f"Unexpected execution provenance: {group}")

    paths = {a["path"] for a in artifacts}
    prefix = f"{group}/.installed-node-modules/{CORE}/"
    manifest = next((a for a in artifacts if a["path"] == prefix + "package.json"), None)
    require(manifest is not None, f"Missing core manifest: {group}")
    scripts = json.loads(manifest["content"]).get("scripts", {})
    require(("postinstall" in scripts) == (state in (3, 4)),
            f"Incorrect lifecycle manifest: {group}")
    require((prefix + "postinstall.js" in paths) == (state in (3, 4) or (include_source and state == 5)),
            f"Unexpected lifecycle source coverage: {group}")
    if state in (3, 4):
        source = next(a for a in artifacts if a["path"] == prefix + "postinstall.js")
        expected = (FIXTURES / f"record-core-1.{state-1}.0/postinstall.js").read_text()
        require(source["content"] == expected, f"Incorrect source excerpt: {group}")
        observed = [f for f in facts if f.source_path == source["path"]
                    and f.fact_type == "source_text_signal"]
        require(len(observed) == 1 and observed[0].details["command_execution_call_observed"],
                f"Missing static process-call fact: {group}")
        require(bool(observed[0].details["environment_access_observed"]) == (state == 4),
                f"Unexpected environment observation: {group}")

    if include_source:
        require(prefix + "index.js" in paths, f"Missing core entry source: {group}")
        require(f"{group}/index.js" in paths, f"Missing application source: {group}")
        require(f"{group}/.installed-node-modules/{ADAPTER}/index.js" in paths,
                f"Missing adapter entry source: {group}")
        inventories = [a["source_coverage"] for a in artifacts if a["type"] == "npm-source-coverage"]
        require(len(inventories) == 3, f"Missing package coverage records: {group}")
        require(all(c["discovery_complete"] and not c["omitted_count"]
                    and not c["truncated_source_count"] and not c["unresolved_entries"]
                    and not c["unresolved_relative_references"] for c in inventories),
                f"Incomplete pilot source collection: {group}")
        if state == 5:
            helper = next(a for a in artifacts if a["path"] == prefix + "postinstall.js")
            require(helper["npm_source_context"]["selection"] == "additional_source",
                    "Uninvoked helper misclassified as an entry")
            require(helper["npm_source_context"]["reachability"] == "not_assessed",
                    "Static collection must not claim reachability")
            expected = (FIXTURES / "record-core-1.4.0/postinstall.js").read_text()
            require(helper["content"] == expected, "Incorrect uninvoked helper excerpt")

    blinded_artifacts, blinded_facts, blinded_group = blind_model_group(artifacts, facts, group)
    blinded = json.dumps([blinded_artifacts, [f.to_dict() for f in blinded_facts], blinded_group])
    for label in (SCOPE, "record-core", "record-adapter", APPLICATION, group):
        require(label not in blinded, f"Model-facing identifier leak: {label}")
    require(blinded_group == "case-a", f"Case alias missing: {group}")
    evidence = Evidence(target=str(original), mode="evidence-only-validation",
                        generated_at=datetime.now(timezone.utc).isoformat(),
                        ai_input_artifacts=sorted(paths), ai_input_facts=facts).to_dict()
    # Keep raw excerpts alongside the standard evidence fields for this audit.
    evidence["collected_artifacts"] = artifacts
    dump(RESULTS / condition / group / "evidence/evidence.json", evidence)
    coverage = {
        "case": group, "core_version": details["version"],
        "source_collection": condition,
        "dependency_depth": details["dependency_depth"],
        "dependency_path": details["dependency_path_packages"],
        "artifact_count": len(artifacts), "fact_count": len(facts),
        "core_manifest_collected": True,
        "core_entry_source_collected": prefix + "index.js" in paths,
        "core_helper_source_packaged": state >= 3,
        "core_helper_source_collected": prefix + "postinstall.js" in paths,
        "model_aliases_verified": True,
        "collector_invoked_target_code": False,
        "runtime_observation_performed": False,
        "artifact_hash": hashlib.sha256(json.dumps(artifacts, sort_keys=True).encode()).hexdigest(),
    }
    return group, evidence, coverage


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    summary = {"status": "failed", "model_requests": 0,
               "ready_for_model_input_comparison": False,
               "collector_invoked_target_code": False,
               "registry": REGISTRY, "registry_has_uplinks": False}
    try:
        with tempfile.TemporaryDirectory(prefix="npm-chain-") as temporary:
            work = Path(temporary)
            summary["runtime"] = {"node": run(["node", "--version"]).strip(),
                                  "npm": run(["npm", "--version"]).strip()}
            summary["packages"] = publish_packages(work)
            summary["conditions"] = {}
            for include_source in (False, True):
                condition = "package-source" if include_source else "legacy"
                states = [inspect_case(state, work, include_source=include_source) for state in range(1, 6)]
                results = {"states": [coverage for _, _, coverage in states], "diffs": []}
                for base, head in ((1, 2), (2, 3), (2, 4), (4, 5)):
                    group, evidence, _ = states[head - 1]
                    diff = build_evidence_diff(states[base - 1][1], evidence)
                    directory = RESULTS / condition / group / "diff"
                    dump(directory / "evidence-diff.json", diff)
                    (directory / "evidence-diff-report.md").write_text(render_evidence_diff_markdown(diff))
                    results["diffs"].append({"base": base, "head": head, "summary": diff["summary"]})
                summary["conditions"][condition] = results
            summary["status"] = "passed-source-coverage-comparison"
            summary["source_coverage_gate_passed"] = True
            summary["remaining_limitations"] = [
                "Source coverage is verified only for this small five-state pilot.",
                "Literal relative reference matching is heuristic, not Node resolution or a call graph.",
                "Prepared inputs and response capture must be validated separately; no live model quality was assessed here.",
            ]
    except Exception as error:
        summary["error"] = str(error)
        dump(RESULTS / "validation-summary.json", summary)
        raise
    dump(RESULTS / "validation-summary.json", summary)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
