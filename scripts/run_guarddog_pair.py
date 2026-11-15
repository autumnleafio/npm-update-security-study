#!/usr/bin/env python3
"""Collect independent GuardDog base/head reports; never infer change semantics."""
import argparse
import hashlib
import json
import re
import subprocess
import time
import uuid
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(root):
    root = Path(root).resolve(strict=True)
    if not root.is_dir() or not (root / "package.json").is_file():
        raise ValueError("Expected an extracted package directory with package.json")
    result = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Symlinks are not accepted: {path.relative_to(root)}")
        if path.is_file():
            data = path.read_bytes()
            result[path.relative_to(root).as_posix()] = {
                "sha256": digest(data), "bytes": len(data)
            }
        elif not path.is_dir():
            raise ValueError("Special files are not accepted")
    return result


def command(image, root, name, isolation):
    if not re.fullmatch(r"sha256:[0-9a-f]{64}", image):
        raise ValueError("Use a local immutable Docker image ID, not a mutable tag")
    root = Path(root).resolve(strict=True)
    if "," in str(root):
        raise ValueError("Docker bind paths containing commas are unsupported")
    if isolation not in ("kernel", "docker"):
        raise ValueError("Unknown isolation profile")
    cmd = [
        "docker", "run", "--rm", "--pull", "never", "--name", name,
        "--network", "none", "--read-only", "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges", "--pids-limit", "64",
        "--memory", "1g", "--cpus", "1", "--user", "1000:1000",
        "--tmpfs", "/tmp:rw,noexec,nosuid,size=64m",
        "--mount", f"type=bind,src={root},dst=/target,readonly",
        image, "npm", "scan", "/target", "--output-format", "json",
    ]
    # Explicit choice; never silently fall back after a sandbox failure.
    cmd.append("--sandbox" if isolation == "kernel" else "--no-sandbox")
    return cmd


def assess_process(returncode, stdout):
    if returncode != 0:
        return "unavailable", None, "nonzero_exit"
    try:
        report = json.loads(stdout)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return "unavailable", None, "invalid_json"
    if not isinstance(report, dict) or not all(
        key in report for key in ("results", "errors", "issues", "risk_score", "risks")
    ):
        return "unavailable", None, "unexpected_report_schema"
    if not isinstance(report["results"], dict) or not isinstance(report["errors"], dict):
        return "unavailable", report, "unexpected_report_schema"
    if report["errors"]:
        return "unavailable", report, "analysis_errors"
    if not report["results"]:
        return "unavailable", report, "no_rule_results"
    return "complete", report, None


def scan(image, root, output, state, isolation, timeout):
    before = inventory(root)
    name = "npm-review-guarddog-" + uuid.uuid4().hex
    cmd = command(image, root, name, isolation)
    started = time.monotonic()
    try:
        proc = subprocess.run(cmd, capture_output=True, timeout=timeout, check=False)
        raw, stderr, code = proc.stdout, proc.stderr, proc.returncode
        status, report, reason = assess_process(code, raw)
    except subprocess.TimeoutExpired as exc:
        raw, stderr, code = exc.stdout or b"", exc.stderr or b"", None
        status, report, reason = "unavailable", None, "timeout"
    finally:
        # Killing a Docker client does not necessarily stop its container.
        cleanup = subprocess.run(
            ["docker", "rm", "--force", name], capture_output=True,
            timeout=30, check=False,
        )
    elapsed = time.monotonic() - started
    after = inventory(root)
    if after != before:
        status, reason = "unavailable", "source_changed_during_scan"
    (output / f"{state}.stdout.json").write_bytes(raw)
    (output / f"{state}.stderr.txt").write_bytes(stderr)
    return {
        "state": state, "status": status, "reason": reason,
        "command": cmd, "exit_code": code, "elapsed_seconds": elapsed,
        "stdout_sha256": digest(raw), "stderr_sha256": digest(stderr),
        "inventory_before": before, "inventory_after": after,
        "cleanup_exit_code": cleanup.returncode,
        "rule_ids": sorted(report["results"]) if report else [],
    }


def run_pair(base, head, image, output, isolation="kernel", timeout=300):
    # Preflight both states before writing any output or invoking Docker.
    inventory(base)
    inventory(head)
    command(image, base, "preflight", isolation)
    command(image, head, "preflight", isolation)
    if timeout <= 0:
        raise ValueError("Timeout must be positive")
    output = Path(output).resolve()
    for source in (Path(base).resolve(), Path(head).resolve()):
        if output == source or source in output.parents:
            raise ValueError("Output must be outside both input directories")
    output.mkdir(parents=True, exist_ok=False)
    result = {
        "schema_version": 1, "purpose": "static_baseline_collection",
        "image_id": image, "isolation": isolation,
        "profile": "upstream_local_source_only_no_registry_metadata",
        "collector_invoked_target_code": False,
        "runtime_observation_performed": False,
        "automatic_change_classification": False,
        "states": [],
    }
    for state, root in (("base", base), ("head", head)):
        result["states"].append(scan(image, root, output, state, isolation, timeout))
        (output / "manifest.json").write_text(json.dumps(result, indent=2) + "\n")
    result["status"] = (
        "complete" if all(x["status"] == "complete" for x in result["states"])
        else "unavailable"
    )
    (output / "manifest.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, required=True)
    parser.add_argument("--head", type=Path, required=True)
    parser.add_argument("--image", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--isolation", choices=("kernel", "docker"), default="kernel")
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()
    result = run_pair(**vars(args))
    print(json.dumps({"status": result["status"], "output": str(args.output)}))
    raise SystemExit(0 if result["status"] == "complete" else 1)


if __name__ == "__main__":
    main()
