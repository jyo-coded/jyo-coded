"""Find the repo jyo-coded most recently pushed to (excluding the profile repo),
render pins/latest.svg and point the README link at it. Run by the workflow."""
import json, os, re, time, urllib.request
from pathlib import Path
from make_pin_cards import card, ROOT

USER = os.environ.get("GH_PROFILE_USER", "jyo-coded")
SKIP = {f"{USER}/{USER}".lower()}


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def latest_repo():
    for ev in get(f"https://api.github.com/users/{USER}/events/public?per_page=100"):
        name = ev["repo"]["name"]
        if ev["type"] in ("PushEvent", "CreateEvent", "PullRequestEvent") and name.lower() not in SKIP:
            return name
    # fallback: most recently pushed owned repo
    for r in get(f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=10"):
        if r["full_name"].lower() not in SKIP:
            return r["full_name"]


def main():
    full = latest_repo()
    if not full:
        return
    r = get(f"https://api.github.com/repos/{full}")
    fork = r["parent"]["full_name"] if r.get("fork") and r.get("parent") else None
    label = r["name"] if r["owner"]["login"].lower() == USER.lower() else full
    (ROOT / "pins" / "latest.svg").write_text(
        card(label, r.get("language") or "—", r.get("description") or "", fork), encoding="utf-8")
    block = (f'<!-- LATEST:START -->\n<a href="{r["html_url"]}"><img src="./pins/latest.svg?v={int(time.time())}" '
             f'width="400" alt="{label}"/></a>\n<!-- LATEST:END -->')
    readme = ROOT / "README.md"
    s = readme.read_text(encoding="utf-8")
    readme.write_text(re.sub(r"<!-- LATEST:START -->.*?<!-- LATEST:END -->", block, s, flags=re.S), encoding="utf-8")
    print("latest:", full)


if __name__ == "__main__":
    main()
