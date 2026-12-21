#!/usr/bin/env python3
"""Generate PORTFOLIO_STATUS.md from live GitHub data or a saved snapshot.

Honest-labels policy: every number in the output comes from the GitHub API
response (or the snapshot file) passed in. Nothing is estimated, rounded up,
or carried forward from an older count. Forks are listed separately and are
never counted as authored work. Maturity labels are a documented heuristic
(see MATURITY_RULES), not a quality guarantee.

Usage:
    # Live (unauthenticated GitHub REST API, public repos only):
    python3 scripts/generate_portfolio_status.py --owner MrVempiree

    # Offline from a snapshot: {"fetched": "YYYY-MM-DD", "repos": [ ... ]}
    # where each repo has name/description/language/stargazers_count/
    # forks_count/fork/updated_at/html_url (GitHub API field names).
    python3 scripts/generate_portfolio_status.py --input snapshot.json

    # Choose output path (default: PORTFOLIO_STATUS.md in cwd):
    python3 scripts/generate_portfolio_status.py --input snapshot.json --out PORTFOLIO_STATUS.md

Standard library only. No token needed for public data; set GITHUB_TOKEN
in the environment to raise the API rate limit (never commit a token).
"""
import argparse
import json
import os
import sys
import urllib.request
from collections import Counter
from datetime import date

# Flagship set is an editorial choice by the owner, reviewed manually.
# Order = current ranking (see docs/FLAGSHIP_RANKING.md for the reasoning).
FLAGSHIPS = [
    "web-security-labs",
    "fang-sast",
    "api-bola-scan",
    "cors-hunter",
    "prompt-shield",
    "vulnledger",
    "blanc-agent",
    "vempire-bot",
]

PROFILE_INFRA = {"MrVempiree", "portfolio"}

# Maturity heuristic (documented, deliberately conservative):
#   Flagship        - in FLAGSHIPS above (owner-reviewed, deepest work)
#   Active tool     - authored, non-flagship, updated within 45 days
#   Browser utility - authored JavaScript/HTML client-side tool
#   Experiment      - authored, not updated within 45 days
#   Profile / infra - profile README and portfolio site repos
#   Fork (upstream) - not authored here; listed for transparency only
ACTIVE_WINDOW_DAYS = 45


def maturity(repo, fetched):
    if repo.get("fork"):
        return "Fork (upstream)"
    if repo["name"] in PROFILE_INFRA:
        return "Profile / infra"
    if repo["name"] in FLAGSHIPS:
        return "Flagship"
    updated = (repo.get("updated_at") or "")[:10]
    try:
        age = (date.fromisoformat(fetched) - date.fromisoformat(updated)).days
    except ValueError:
        age = 10**9
    if age <= ACTIVE_WINDOW_DAYS and repo.get("language") not in ("JavaScript", "HTML"):
        return "Active tool"
    if repo.get("language") in ("JavaScript", "HTML"):
        return "Browser utility"
    return "Experiment"


def fetch_live(owner):
    repos, page = [], 1
    while True:
        url = f"https://api.github.com/users/{owner}/repos?per_page=100&page={page}&type=owner"
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=30) as resp:
            batch = json.load(resp)
        if not batch:
            break
        repos.extend(batch)
        page += 1
    return {"fetched": date.today().isoformat(), "owner": owner, "repos": repos}


def esc(text):
    return (text or "").replace("|", "\\|").strip()


def render(data):
    fetched = data.get("fetched") or date.today().isoformat()
    owner = data.get("owner", "MrVempiree")
    repos = data["repos"]
    authored = [r for r in repos if not r.get("fork")]
    forks = [r for r in repos if r.get("fork")]
    stars = sum(r.get("stargazers_count") or 0 for r in authored)
    forks_received = sum(r.get("forks_count") or 0 for r in authored)
    langs = Counter(r.get("language") or "—" for r in authored)
    by_name = {r["name"]: r for r in authored}

    lines = [
        "# Portfolio Status — MrVempiree",
        "",
        f"_Generated {fetched} by `scripts/generate_portfolio_status.py` from live GitHub data._",
        "_Do not hand-edit numbers here — re-run the generator. Forks are never counted as authored work._",
        "",
        "## Snapshot (verified counts)",
        "",
        f"- Public repositories: **{len(repos)}** ({len(authored)} authored, {len(forks)} forks of upstream projects)",
        f"- Stars on authored repos: **{stars}** · Forks received: **{forks_received}**",
        "- Authored repos by primary language: "
        + ", ".join(f"{lang} {n}" for lang, n in langs.most_common()),
        "- Test totals are **not** restated here: they are only claimed after a full",
        "  re-run of every suite. See the profile README for the last verified total and its date.",
        "",
        "## Flagship ranking (owner-reviewed order)",
        "",
        "Reasoning and promotion/demotion rules: [docs/FLAGSHIP_RANKING.md](docs/FLAGSHIP_RANKING.md).",
        "",
        "| # | Repository | Language | Stars | Last updated |",
        "|---|------------|----------|-------|--------------|",
    ]
    rank = 0
    for name in FLAGSHIPS:
        r = by_name.get(name)
        if not r:
            lines.append(f"| — | {name} | — | — | not found in live data — remove from FLAGSHIPS |")
            continue
        rank += 1
        lines.append(
            f"| {rank} | [{name}]({r['html_url']}) | {r.get('language') or '—'} "
            f"| {r.get('stargazers_count') or 0} | {(r.get('updated_at') or '')[:10]} |"
        )
    lines += [
        "",
        "## Maturity catalogue — all authored repositories",
        "",
        "Labels are a documented heuristic in the generator script, not a quality guarantee.",
        "Full notes: [docs/MATURITY_CATALOGUE.md](docs/MATURITY_CATALOGUE.md).",
        "",
        "| Repository | Maturity | Language | Stars | Last updated | What it is |",
        "|------------|----------|----------|-------|--------------|------------|",
    ]
    order = {"Flagship": 0, "Active tool": 1, "Browser utility": 2, "Experiment": 3, "Profile / infra": 4}
    for r in sorted(authored, key=lambda x: (order[maturity(x, fetched)], x["name"].lower())):
        lines.append(
            f"| [{r['name']}]({r['html_url']}) | {maturity(r, fetched)} | {r.get('language') or '—'} "
            f"| {r.get('stargazers_count') or 0} | {(r.get('updated_at') or '')[:10]} | {esc(r.get('description'))} |"
        )
    lines += ["", "## Forks (upstream work — not authored here)", ""]
    if forks:
        lines += ["| Repository | Language | Last updated |", "|------------|----------|--------------|"]
        for r in sorted(forks, key=lambda x: x["name"].lower()):
            lines.append(f"| [{r['name']}]({r['html_url']}) | {r.get('language') or '—'} | {(r.get('updated_at') or '')[:10]} |")
    else:
        lines.append("None.")
    lines += [
        "",
        "## Related",
        "",
        "- [Flagship ranking](docs/FLAGSHIP_RANKING.md) — why these repos lead, and what would change the order",
        "- [Maturity catalogue](docs/MATURITY_CATALOGUE.md) — per-repo honest status notes",
        "- [Case studies](case-studies/README.md) — sanitised, lab-based write-ups (no client or target data)",
        "- [Contribution tracker](CONTRIBUTIONS.md) — upstream PRs, labelled merged / open / closed-unmerged",
        "",
    ]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--owner", default="MrVempiree")
    ap.add_argument("--input", help="snapshot JSON instead of live API")
    ap.add_argument("--out", default="PORTFOLIO_STATUS.md")
    args = ap.parse_args(argv)
    if args.input:
        with open(args.input, encoding="utf-8") as fh:
            data = json.load(fh)
    else:
        data = fetch_live(args.owner)
    text = render(data)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {args.out}: {len(data['repos'])} repos, fetched {data.get('fetched')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
