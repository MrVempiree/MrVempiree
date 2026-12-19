<img src="https://raw.githubusercontent.com/MrVempiree/portfolio/main/New%20premium%20banner.png" alt="Lavish Gangwar — Cybersecurity Researcher" width="100%"/>

# Lavish Gangwar — Cybersecurity Researcher

**Web & API Security · Bug Bounty · AI Security · Python Security Automation · India, open to remote**

I find web, API and AI-application flaws, reproduce them in a lab first,
and build the open-source tools that automate those checks — so the same
bug never gets skipped twice. Every claim below links to something you
can check.

[Portfolio](https://mrvempiree.github.io/portfolio/) ·
[GitHub](https://github.com/MrVempiree) ·
mrvempiree@gmail.com ·
[Fiverr](https://www.fiverr.com/mrvempiree)

> **Open to work:** Cybersecurity Researcher roles (remote
> preferred) and authorised freelance web / API / AI-chatbot security
> assessments. Fastest route: email.

---

## Proof first

- **External contribution, merged upstream:**
  [PR #1 adding CVE-2020-36170 (Ultimate Member)](https://github.com/gravion-ux/wp-cve-hunter/pull/1)
  to `gravion-ux/wp-cve-hunter`, merged 21 Nov 2026. This is currently my
  main third-party proof — I state that plainly rather than padding it.
  2 further upstream contributions open for review (CI green):
  [PR #26 adding CVE-2023-6553](https://github.com/gravion-ux/wp-cve-hunter/pull/26)
  and [PR #27 adding Bricks CVE-2024-25600](https://github.com/gravion-ux/wp-cve-hunter/pull/27)
  to `gravion-ux/wp-cve-hunter` — open, not merged yet.
- **1,213 automated tests passing across 20 of my public repos** —
  itemised below; latest addition vempire-bot published 19 Dec 2026.
- **Responsible disclosure as a habit:** findings are reproduced first,
  then reported privately to the owner with evidence, impact and a
  suggested fix. Authorised testing only. Verified credits and fixes
  are listed below; private report details stay private.
- **46 public repositories** (44 of my own, plus 2 forks), account
  created 29 May 2026. The work is young; the test suites are how I make
  it checkable anyway.

## Responsible disclosure credits & acknowledgements

Recognition granted:

- **Catalogic** — confirmed a valid Medium-severity finding; advisory
  credit confirmed under the name Lavish Gangwar once the fix is live.
- **Events Manager** — confirmed finding recognised with a scoreboard
  point and listing.
- **TourConnect** — report resolved as Done, payment processed.
- **MedicarePro** — reflected-XSS report rewarded with $100.

Fixed or acknowledged by the vendor (no credit claimed):

- **Paytm** — open-redirect fix implemented by Paytm Security and
  re-tested/validated by me.
- **Systeo** — issue confirmed fixed, with thanks from the team.
- **DaySmart** — reported reflected XSS fixed and closed as resolved.
- **Corussoft** — issue fixed, exposed secrets rotated.
- **Lutice** — exposed test page disabled after my report.
- **HipermerCode (facilpyme.es)** — thanked for the report; to be
  considered in future security reviews.

<img src="banner-strip.svg" alt="TEST. VERIFY. REPORT." width="100%"/>

---

## Flagship work

Six builds carry the portfolio: web/API security first, Python automation
throughout, LLM security second. All six have a Demo section with actual
tool output (vulnledger's is illustrative — it is a tracker, not a scanner).

| Project | What it does | Tests | Demo |
|---|---|---:|---|
| [fang-sast](https://github.com/MrVempiree/fang-sast) | Zero-dependency SAST-lite for Python & JS/TS — secrets, SQLi, XSS sinks, weak crypto, with evidence + fix per finding | 136/136 | [Demo](https://github.com/MrVempiree/fang-sast#demo) |
| [web-security-labs](https://github.com/MrVempiree/web-security-labs) | XSS, SQL injection, broken-access-control & SSRF labs — vulnerable and remediated code side by side, proven different by tests | 88/88 | [Demo](https://github.com/MrVempiree/web-security-labs#demo) |
| [vulnledger](https://github.com/MrVempiree/vulnledger) | Self-hostable findings-management platform (Express + PostgreSQL + React) — import, triage, assign, sanitised export. A tracker, not a scanner | API 12/12 · web 7/7 | [Demo](https://github.com/MrVempiree/vulnledger#demo) |
| [cors-hunter](https://github.com/MrVempiree/cors-hunter) | CORS misconfiguration scanner with correct browser semantics — reflected/null origins, wildcard-with-credentials, broken preflights | 69/69 | [Demo](https://github.com/MrVempiree/cors-hunter#demo) |
| [api-bola-scan](https://github.com/MrVempiree/api-bola-scan) | API tester for BOLA/IDOR, broken auth, excessive data exposure & unbounded-list enumeration — safe, read-only, unauthenticated probes only | 43/43 | [Demo](https://github.com/MrVempiree/api-bola-scan#demo) |
| [prompt-shield](https://github.com/MrVempiree/prompt-shield) | Prompt-injection & jailbreak testing for LLM apps — 42 probes, canary leak detection, graded report | 91/91 | [Demo](https://github.com/MrVempiree/prompt-shield#demo) |

**How they fit together:** probe the target (cors-hunter, api-bola-scan) →
learn the flaw by fixing it (web-security-labs) → review the code
(fang-sast) → track findings to fixed (vulnledger) → test the AI layer
(prompt-shield). Each README states its limits as clearly as its
features — pattern-based SAST is not taint analysis, unauthenticated
probes are not full API testing, and the READMEs say so.

**Also worth a look:**
[takeover-check](https://github.com/MrVempiree/takeover-check) —
subdomain-takeover checker (25 services), 88/88 tests ·
[Aureluis-Ai](https://github.com/MrVempiree/Aureluis-Ai) — self-hosted
Telegram AI assistant (Gemini → Groq → OpenRouter fallback), TypeScript
monorepo, 80/80 tests, CI green ·
[ClipForge](https://github.com/MrVempiree/ClipForge) — AI-agent video
clipping skill, 50 unit + 20 self-test checks.

**December 2026 wave:**
[bundle-secrets](https://github.com/MrVempiree/bundle-secrets) (31 tests) ·
[mcp-vuln-scan](https://github.com/MrVempiree/mcp-vuln-scan) (18) ·
[tlsgrade](https://github.com/MrVempiree/tlsgrade) (37) ·
[bounty-recon-kit](https://github.com/MrVempiree/bounty-recon-kit) (11) ·
[jailbreak-harness](https://github.com/MrVempiree/jailbreak-harness) (25).

---

## Skills

- **Web & API security:** OWASP Top 10 / OWASP API risks, XSS, SQL
  injection, broken access control & BOLA/IDOR, CORS & browser trust
  flaws, subdomain takeover, JWT/crypto misuse, security headers
- **Security automation:** Python (stdlib-first, zero-dependency where
  possible), CI gates with `--fail-on` exit codes, JSON/Markdown
  reporting, offline unit tests with planted-vulnerability fixtures
- **Building:** TypeScript / JavaScript, Node, Express, React, PostgreSQL
- **AI security (secondary):** prompt injection & jailbreak testing,
  canary leak detection, MCP/agent tool-abuse checks
- **Tools & workflow:** Burp Suite, Git/GitHub, responsible disclosure
  with evidence, impact and a suggested fix in every report

**How I work:** `recon → test → verify → report`. Map the trust
boundaries first, reproduce before believing, automate the check into a
tested tool, and write the finding so someone else can re-run it.
A finding isn't real until it's reproduced, evidenced and written down.

<img src="orbit-diagram.png" alt="Tech orbit — Web Security, Offensive Security, Bug Bounty, Python, AI Security, Burp Suite" width="100%"/>

---

## New tools — December 2026

Five new checkers, published 17 Dec 2026 with verified test suites:
[oauth-audit](https://github.com/MrVempiree/oauth-audit) — OAuth2/OIDC
misconfiguration (65 tests) ·
[graphql-audit](https://github.com/MrVempiree/graphql-audit) — GraphQL
security (45) ·
[bucket-hunter](https://github.com/MrVempiree/bucket-hunter) — S3/GCS/Azure
storage exposure (48) ·
[cart-logic-scan](https://github.com/MrVempiree/cart-logic-scan) — e-commerce
business-logic tampering: price, quantity and coupon abuse (45) ·
[agent-shield](https://github.com/MrVempiree/agent-shield) — AI-agent / MCP
tool abuse (70).

Latest, 19 Dec 2026: [vempire-bot](https://github.com/MrVempiree/vempire-bot) —
security-first GitHub automation bot (PR risk scan, issue triage, CI
diagnosis, community welcomes), 134 tests, CI green, v0.3.0 release.

---

## The numbers, itemised

1,213 tests passing across 20 of my own repos, latest addition
vempire-bot published 19 Dec 2026: fang-sast 136, web-security-labs 88,
prompt-shield 91, Aureluis-Ai 80, takeover-check 88, cors-hunter 69,
tlsgrade 37, api-bola-scan 43, jailbreak-harness 25, mcp-vuln-scan 18,
bundle-secrets 31, vulnledger 19 (API 12 + web 7), bounty-recon-kit 11,
ClipForge 70 (50 unit + 20 self-test), oauth-audit 65, graphql-audit 45, bucket-hunter 48, cart-logic-scan 45, agent-shield 70, vempire-bot 134. If a number here ever disagrees
with a repo README, the repo README wins and this page gets fixed.

---

## Hire me / contact

|  |  |
|---|---|
| Role sought | Cybersecurity Researcher — remote, based in India |
| Also available for | Authorised freelance web, API and AI-chatbot security assessments |
| Email | mrvempiree@gmail.com |
| Portfolio | [mrvempiree.github.io/portfolio](https://mrvempiree.github.io/portfolio/) |
| GitHub | [@MrVempiree](https://github.com/MrVempiree) |
| Fiverr | [mrvempiree](https://www.fiverr.com/mrvempiree) |

*Profile updated 19 Dec 2026. Test. Verify. Report.*
