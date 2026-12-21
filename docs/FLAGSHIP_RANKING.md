# Flagship Ranking — MrVempiree

_Last reviewed: 2026-12-21. Counts live in [../PORTFOLIO_STATUS.md](../PORTFOLIO_STATUS.md), which is generated — this file holds the reasoning, not the numbers._

## How ranking works (honest rules)

Ranking is **editorial**, not a star contest — most repos here have 0–1 stars, so stars cannot separate them. A repo ranks higher when it has:

1. **Depth** — real logic and edge cases, not a wrapper around one check.
2. **Proof** — automated tests that demonstrate the behaviour (counts are claimed in each repo's README with a run date, never copied stale).
3. **Usefulness to a stranger** — someone else can run it on their own authorised target/lab and get a correct, safe result.
4. **Safety design** — read-only probes, redacted evidence, authorised-use framing.
5. **Maintenance signal** — recent, meaningful updates (not churn commits).

Promotion/demotion: a repo enters the flagship set only after a test-suite re-run and a README accuracy check. A flagship that goes unmaintained for a full quarter, or whose README claims stop matching the code, is demoted — the list is not permanent.

## Current ranking

| # | Repo | Why it leads |
|---|------|--------------|
| 1 | [web-security-labs](https://github.com/MrVempiree/web-security-labs) | Vulnerable-vs-remediated lab pairs (XSS, SQLi, broken access control) with tests proving the two behave differently. Best single proof of web-security understanding. |
| 2 | [fang-sast](https://github.com/MrVempiree/fang-sast) | Rust SAST scanner, zero dependencies, single binary: secrets, eval, SQLi, XSS sinks, TLS-verify-off, weak crypto, redacted evidence. Deepest scanner in the account. |
| 3 | [api-bola-scan](https://github.com/MrVempiree/api-bola-scan) | Rust BOLA/IDOR scanner with read-only probes — directly matches real API bug-bounty work. |
| 4 | [cors-hunter](https://github.com/MrVempiree/cors-hunter) | Rust CORS misconfiguration scanner: origin reflection, null origin, wildcard-with-credentials, preflight. Narrow, correct, safe. |
| 5 | [prompt-shield](https://github.com/MrVempiree/prompt-shield) | LLM prompt-injection/jailbreak testing with canary leak detection and graded reports. AI-security direction. |
| 6 | [vulnledger](https://github.com/MrVempiree/vulnledger) | Full-stack findings-management platform (import, prioritise, assign, export sanitised reports). Shows product building, not only scanning. |
| 7 | [blanc-agent](https://github.com/MrVempiree/blanc-agent) | Personal AI agent: any-model API, specialist sub-agents, connectors, voice, memory. Largest build; younger than the security tools, hence ranked below them for now. |
| 8 | [vempire-bot](https://github.com/MrVempiree/vempire-bot) | GitHub automation bot (PR risk scan, issue triage, CI diagnosis) running in Actions. Useful and dogfooded across this account; 0 stars is stated plainly. |

## Near-flagship (next candidates)

- **Aureluis-Ai** — most-starred authored repo (3 stars, 1 fork received) but ranked outside the flagship set until its structure/README pass the same accuracy check as the eight above. Traction alone does not promote it.
- **oauth-audit, graphql-audit, bucket-hunter, agent-shield, cart-logic-scan** — new Rust/Python scanners (Dec 2026); promote only after sustained maintenance, not on launch week.
- **ClipForge** — real utility, but outside the security core this profile leads with.

## What this ranking does not claim

- No repo here is presented as widely adopted: total stars on authored repos are in the generated status file, and they are small.
- "Flagship" means "best current proof of skill", not "production-grade for everyone" — check each repo's README limits before relying on it.
