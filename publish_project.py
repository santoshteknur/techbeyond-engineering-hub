"""Publish today's reviewed lab to a separate, public, contributor-friendly repository.
Remote writes are restricted to a deterministic TechBeyond repo name. Never run generated code here.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

OWNER = "santoshteknur"
EMAIL = "54737601+santoshteknur@users.noreply.github.com"
DAY = dt.datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat()
ROOT = Path(__file__).resolve().parent
BASE = "https://api.github.com"


def request(method, path, data=None, missing=False):
    assert path.startswith("/") and not path.startswith("//")
    token = os.environ.get("PROJECT_REPO_TOKEN", "")
    if not token:
        raise RuntimeError("Repository creation not authorized: configure PROJECT_REPO_TOKEN.")
    headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json", "User-Agent": "TechBeyond-Project-Publisher", "X-GitHub-Api-Version": "2022-11-28"}
    body = None if data is None else json.dumps(data).encode()
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(BASE + path, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=45) as res:
            raw = res.read(2_000_000)
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        if missing and exc.code == 404:
            return None
        raise RuntimeError(f"GitHub {method} failed with HTTP {exc.code}") from None


def prepare():
    folder = ROOT / "labs" / DAY
    if not folder.is_dir():
        print("::warning::Publication skipped. No verified lab for today yet.")
        if os.getenv("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
                summary.write("No project published. Waiting for a verified lab.\n")
        return None
    paths = ["README.md", "lab.py", "test_lab.py", "meta.json"]
    assert all((folder / name).is_file() and not (folder / name).is_symlink() and (folder / name).stat().st_size < 50000 for name in paths)
    files = {name: (folder / name).read_text() for name in paths}
    meta = json.loads(files["meta.json"])
    assert meta["day"] == DAY and re.fullmatch(r"[\w .,:;()&+/#'!?-]+", meta["title"])
    assert hashlib.sha256(files["lab.py"].strip().encode()).hexdigest() == meta["sha256"]
    slug = re.sub(r"[^a-z0-9]+", "-", meta["title"].lower()).strip("-")[:65].rstrip("-")
    assert slug
    name = slug
    description = meta["title"][:120]
    files["README.md"] += "\n## Architecture\n\nThis self-contained learning project separates the example implementation, its test suite and source metadata.\n\n\x60\x60\x60mermaid\nflowchart LR\n  A[Synthetic inputs] --> B[lab.py engineering pattern]\n  B --> C[Results]\n  D[test_lab.py] --> B\n  E[meta.json source provenance] --> F[README]\n\x60\x60\x60\n\n## Quick start\n\nClone this repository and run \x60python -m unittest -v\x60 using Python 3.12 or newer. No third-party packages required. The complete runnable educational implementation is in lab.py.\n\n## Contribute\n\nPublic issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). AI-assisted examples are not production software.\n\nMaintainer: **Santosh Teknur**. Automatically generated with AI assistance.\n\nPart of the [TechBeyond Engineering Hub](https://github.com/santoshteknur/techbeyond-engineering-hub).\n"
    files["CONTRIBUTING.md"] = "# Contributing\n\nReal contributions are welcome! Open an issue with a reproducible problem or proposal. Fork, create a branch, implement a small focused change and run python -m unittest -v before opening a pull request. Describe the motivation, trade-offs and tests. Use synthetic data; never submit credentials or personal data. Disclose significant AI assistance. Be respectful; maintainers review changes before merging.\n"
    files["CODE_OF_CONDUCT.md"] = "# Community guidelines\n\nBe respectful and constructive. No harassment, threats, spam or sharing other people's private information. Keep discussion focused on engineering and report problems through a repository issue without exposing sensitive information. Maintainers may remove abusive or off-topic material.\n"
    files[".github/ISSUE_TEMPLATE/bug_report.md"] = "---\nname: Bug report\nabout: Report a reproducible engineering problem\n---\n\n## Problem\n\n## Steps to reproduce\n\n## Expected and actual result\n\n## Environment\n"
    files[".github/ISSUE_TEMPLATE/feature_request.md"] = "---\nname: Improvement idea\nabout: Propose a focused extension\n---\n\n## Problem or opportunity\n\n## Proposed design\n\n## Trade-offs\n"
    files[".github/pull_request_template.md"] = "## Summary\n\n## Why this matters\n\n## Verification\n\n## Limitations or AI assistance\n"
    files[".gitignore"] = "__pycache__/\n*.py[cod]\n.venv/\n.env\n"
    files["LICENSE"] = """MIT License

Copyright (c) 2026 santoshteknur

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
    files["PROJECT.json"] = json.dumps({"origin": "techbeyond-engineering-hub", "day": DAY, "sha256": meta["sha256"], "title": meta["title"], "source": meta["source"], "ai_assisted": True}, indent=2) + "\n"
    return name, description, meta, files


def publish(project):
    name, description, meta, files = project
    account = request("GET", "/user")
    if account.get("login", "").lower() != OWNER:
        raise RuntimeError("Token belongs to the wrong GitHub account")
    import base64
    claim = f"Pending automated project {DAY} {meta['sha256'][:12]}"
    # No branding or date in repository names. Only use relevant suffixes on a collision.
    for candidate in (name, name + "-python", name + "-example"):
        path = f"/repos/{OWNER}/{candidate}"
        repo = request("GET", path, missing=True)
        if repo is None:
            repo = request("POST", "/user/repos", {"name": candidate, "description": claim, "private": False, "auto_init": True, "has_issues": True, "has_projects": False, "has_wiki": False})
        if repo.get("private") or repo.get("owner", {}).get("login", "").lower() != OWNER:
            continue
        branch = repo["default_branch"]
        project_marker = request("GET", path + "/contents/PROJECT.json?ref=" + urllib.parse.quote(branch, safe=""), missing=True)
        if project_marker:
            try:
                old = json.loads(base64.b64decode(project_marker["content"]))
                if old.get("origin") != "techbeyond-engineering-hub" or old.get("sha256") != meta["sha256"] or old.get("day") != DAY:
                    continue
            except (ValueError, KeyError, TypeError):
                continue
        elif repo.get("description") != claim:
            continue  # Never overwrite an unrelated existing repository.
        name = candidate
        break
    else:
        raise RuntimeError("All descriptive project names already exist; no existing work modified.")
    if project_marker:
        print("Project already published; not rewriting contributor changes.")
    else:
        ref_path = path + "/git/ref/heads/" + urllib.parse.quote(branch, safe="/")
        for attempt in range(5):
            ref = request("GET", ref_path, missing=True)
            if ref:
                break
            time.sleep(5)
        if not ref:
            raise RuntimeError("New repository initialization not ready; will retry")
        parent = ref["object"]["sha"]
        tree = request("GET", path + "/git/commits/" + parent)["tree"]["sha"]
        entries = [{"path": filename, "mode": "100644", "type": "blob", "content": content} for filename, content in files.items()]
        new_tree = request("POST", path + "/git/trees", {"base_tree": tree, "tree": entries})["sha"]
        commit = request("POST", path + "/git/commits", {"message": "Publish " + meta["title"] + "\n\nAutomated AI-assisted project generated and validated by the workflow; not manually authored.", "tree": new_tree, "parents": [parent], "author": {"name": "Santosh Teknur", "email": EMAIL}, "committer": {"name": "Santosh Teknur", "email": EMAIL}})["sha"]
        request("PATCH", path + "/git/refs/heads/" + urllib.parse.quote(branch, safe="/"), {"sha": commit, "force": False})
        print("Published project commit: " + commit)
    if repo.get("description") == claim:
        request("PATCH", path, {"description": description})
    # Optional discovery/community configuration must not block a successful publish.
    try:
        source_topic = re.sub(r"[^a-z0-9-]", "-", meta.get("repo", "").lower().split("/")[-1]).strip("-")[:35]
        topics = sorted(set(["python", "engineering", "automation", "open-source", "techbeyond", "ai-assisted"] + ([source_topic] if source_topic else [])))
        request("PUT", path + "/topics", {"names": topics})
        request("PATCH", path, {"has_issues": True, "has_discussions": True})
    except RuntimeError as exc:
        print("Optional settings warning: " + str(exc))
    print(f"Project: https://github.com/{OWNER}/{name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    project = prepare()
    if project:
        if args.preview:
            print("Preview only: " + project[0] + " with " + str(len(project[3])) + " files. No remote writes.")
        else:
            publish(project)
