"""Read-only GitHub checks for the dated portfolio. Requires an authenticated gh CLI."""
import json
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import unquote

from validate_profile import ENGINEERING, PROJECTS, PROJECT_REPOSITORIES, ROOT, validate_engineering_index


def github(path):
    command = ["gh", "api", "--hostname", "github.com", "--method", "GET", "repos/REliasCheng/" + path]
    for attempt in range(3):
        try:
            result = subprocess.run(command, capture_output=True, timeout=60, check=True)
            return json.loads(result.stdout)
        except (subprocess.SubprocessError, json.JSONDecodeError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def check(record, links, get=github):
    repo, sha = record["repository"], record["main_sha"]
    if repo not in PROJECT_REPOSITORIES:
        raise ValueError("unknown repository")
    if get(f"{repo}/commits/main")["sha"] != sha:
        raise ValueError("main moved")
    tree = get(f"{repo}/git/trees/{sha}?recursive=1")
    if tree["truncated"]:
        raise ValueError("incomplete Git tree")
    files = {item["path"] for item in tree["tree"] if item["type"] == "blob"}
    paths = {record[k] for k in ("source", "tests", "documentation") if record[k]}
    missing = (paths | links) - files
    if missing:
        raise ValueError(f"missing paths: {sorted(missing)}")
    number = record["pr"].rsplit("/", 1)[1]
    pr = get(f"{repo}/pulls/{number}")
    if not (pr["merged"] and pr["base"]["ref"] == "main" and pr["merge_commit_sha"] == sha):
        raise ValueError("merge does not identify this main commit")
    if record["main_ci"] is None:
        if repo != "Embedded-Systems-Foundations":
            raise ValueError("missing CI")
        return "documentation only"
    return check_run(repo, sha, record["main_ci"], "push", get)


def check_run(repo, sha, url, event, get=github):
    if not re.fullmatch(rf"https://github.com/REliasCheng/{re.escape(repo)}/actions/runs/[1-9][0-9]*", url):
        raise ValueError("invalid workflow run URL")
    run_id = url.rsplit("/", 1)[1]
    run = get(f"{repo}/actions/runs/{run_id}")
    if (run["head_branch"], run["head_sha"], run["status"], run["conclusion"], run["event"]) != (
        "main", sha, "completed", "success", event
    ):
        raise ValueError("CI event, status or main commit mismatch")
    jobs = get(f"{repo}/actions/runs/{run_id}/jobs?per_page=100")
    if (not jobs["jobs"] or len(jobs["jobs"]) != jobs["total_count"]
            or any(j["conclusion"] != "success" for j in jobs["jobs"])):
        raise ValueError("missing or unsuccessful CI job")
    return f"{len(jobs['jobs'])} successful jobs"


def main():
    index = json.loads(ENGINEERING.read_text(encoding="utf-8"))
    errors = validate_engineering_index(json.loads(PROJECTS.read_text(encoding="utf-8")), index)
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    docs = ["engineering-evidence-quality-review", "technical-interview-evidence",
            "technical-interview-review-questions"]
    paths = {r["repository"]: set() for r in index["records"]}
    shas = {r["repository"]: r["main_sha"] for r in index["records"]}
    for doc in docs:
        text = (ROOT / "docs" / (doc + ".md")).read_text(encoding="utf-8")
        for repo, commit, path in re.findall(r"github\.com/REliasCheng/([^/]+)/blob/([^/]+)/([^)#]+)", text):
            if commit != shas[repo]:
                raise ValueError(f"{doc} links to a different commit for {repo}")
            paths[repo].add(unquote(path))
    failed = False
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = {r["repository"]: pool.submit(check, r, paths[r["repository"]]) for r in index["records"]}
        for repo, result in results.items():
            try:
                print(f"{repo} {shas[repo]} OK ({result.result()})")
            except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as exc:
                print(f"{repo} UNVERIFIED ({exc})", file=sys.stderr)
                failed = True
    for repo, url in json.loads((ROOT / "data/integration-runs.json").read_text(encoding="utf-8")).items():
        try:
            result = check_run(repo, shas[repo], url, "workflow_dispatch")
            print(f"{repo} integration rerun OK ({result})")
        except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as exc:
            print(f"{repo} integration rerun UNVERIFIED ({exc})", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
