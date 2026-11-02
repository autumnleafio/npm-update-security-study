"""Publish selected packages to the isolated Docker registry; never public npm."""
import json
import os
from pathlib import Path
import subprocess
import time
import urllib.error
import urllib.request

REGISTRY = "http://verdaccio:4873"

def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def run(arguments, *, cwd=None, env=None):
    result = subprocess.run(arguments, cwd=cwd, env=env, text=True,
                            capture_output=True, timeout=180)
    if result.returncode:
        raise RuntimeError(f"{arguments[0:2]} failed: {result.stderr[-2000:]}")
    return result.stdout


def publish_packages(work, package_dirs):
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
