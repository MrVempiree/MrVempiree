<img src="https://raw.githubusercontent.com/MrVempiree/portfolio/main/New%20premium%20banner.png" alt="Lavish Gangwar — Cybersecurity Engineer" width="100%"/>

### LAVISH GANGWAR

**Junior Application Security Engineer · Web & API Security · Python Security Automation**

Cybersecurity researcher working web, API and AI flaws — OWASP Top 10, CORS, subdomain takeover, XSS, SQL injection, broken access control, JWT and crypto misuse — and building the open-source tools that automate those checks. Every finding is reproduced in the lab and reported with proof.

🌐 [Portfolio](https://mrvempiree.github.io/portfolio/) · 💻 [GitHub](https://github.com/MrVempiree) · ✉️ mrvempiree@gmail.com · 💚 [Fiverr](https://www.fiverr.com/mrvempiree)

> **Open to opportunities** — Junior Application Security Engineer roles — Web & API Security, Python Security Automation (remote preferred, India) and freelance security-testing engagements: web, API and AI-chatbot assessments. Reach me by email, on GitHub or on Fiverr.

---

## START HERE

**What I do** — cybersecurity research, application security and offensive security: penetration testing, vulnerability research, bug bounty research, and the open-source tools that come out of that work.

**Strongest proof — all of it checkable:**

- A CVE dataset contribution merged upstream: [PR #1 adding CVE-2020-36170 (Ultimate Member)](https://github.com/gravion-ux/wp-cve-hunter/pull/1) to gravion-ux/wp-cve-hunter, merged 21 Nov 2026
- **662 tests passing across 14 of my own repos** — every suite executed and passing on 10 Dec 2026 (itemised under GITHUB AT A GLANCE below)
- Responsible disclosure, done properly: findings reproduced first, then reported privately with evidence, impact and a suggested fix — authorised testing only
- 65 tests passing in [web-security-labs](https://github.com/MrVempiree/web-security-labs) — vulnerable + secure pairs, zero runtime dependencies
- Two lightweight Python scanners, tested offline: [cors-hunter](https://github.com/MrVempiree/cors-hunter) (zero-dependency) and [takeover-check](https://github.com/MrVempiree/takeover-check) (one dependency, dnspython)
- 40 public repositories, MIT-licensed, built in 6 months

**Three doors in:**

- **Offensive security** — the six flagship builds below: web-security-labs, fang-sast, vulnledger, cors-hunter, api-bola-scan, prompt-shield
- **Research** — labs and scanner findings, documented with scope, method, impact and remediation
- **AI (secondary specialisation)** — [prompt-shield](https://github.com/MrVempiree/prompt-shield): LLM prompt-injection and jailbreak testing with canary leak detection — plus [Aureluis-Ai](https://github.com/MrVempiree/Aureluis-Ai), a multi-provider Telegram AI assistant, and [ClipForge](https://github.com/MrVempiree/ClipForge), an AI-agent skill that turns long-form video into short-form clips

---

### 01 / FROM THOUGHT TO THING

```
$ hunt()

recon → test → verify → report
```

**THINK** — Map the trust boundaries first: origins, DNS records, input points.
**EXECUTE** — Test methodically in the lab, and capture the evidence — not just the claim.
**BUILD** — Automate the check into a tested tool, so it never gets skipped.

- Offensive security & web penetration testing
- CORS misconfigurations & subdomain takeover
- XSS, SQL injection & broken access control
- JWT, crypto misuse & security headers

### 02 / LIFE OUTSIDE THE COMMIT

1. **Building security tools** — lightweight Python scanners, each shipped with a real test suite, run and passing.
2. **Web security labs** — hands-on practice material for the flaws I hunt, in web-security-labs.
3. **AI development** — AI applications, AI agents and automation, and prompt engineering for code and file analysis.
4. **Open-source collaboration** — trading pull requests, reviews and fixes with fellow researchers.

**BELIEF** — A finding isn't real until it's reproduced, evidenced and written down.

---

<img src="banner-strip.svg" alt="TEST. VERIFY. REPORT." width="100%"/>

---

## 03 / MY ONLINE ROOM

<img src="orbit-diagram.png" alt="Tech orbit — Web Security, Offensive Security, Bug Bounty, Python, AI Security, Burp Suite" width="100%"/>

**Languages**

![Python](https://img.shields.io/badge/Python-0A0E1A?style=for-the-badge&logo=python&logoColor=3776AB)
![TypeScript](https://img.shields.io/badge/TypeScript-0A0E1A?style=for-the-badge&logo=typescript&logoColor=3178C6)
![JavaScript](https://img.shields.io/badge/JavaScript-0A0E1A?style=for-the-badge&logo=javascript&logoColor=F7DF1E)

**Security**

![Burp Suite](https://img.shields.io/badge/Burp_Suite-0A0E1A?style=for-the-badge&logo=burpsuite&logoColor=FF6633)
![OWASP](https://img.shields.io/badge/OWASP-0A0E1A?style=for-the-badge&logo=owasp&logoColor=FFFFFF)

**Workflow**

![Git](https://img.shields.io/badge/Git-0A0E1A?style=for-the-badge&logo=git&logoColor=F05032)
![GitHub](https://img.shields.io/badge/GitHub-0A0E1A?style=for-the-badge&logo=github&logoColor=FFFFFF)

**What I do, in full:** Cybersecurity Research · Application Security · Web Penetration Testing · Bug Bounty Research · Vulnerability Assessment · Security Automation · Offensive Security · Python Development · AI Development · AI Application Development · AI Agents & Automation · Prompt Engineering · Security Research · Open-Source Development

---

## FLAGSHIP WORK

Six flagship builds carry the portfolio, chosen for the roles I'm aiming at — web and API security first, Python security automation throughout, LLM security second. Each one explains the problem, what I built, the evidence, and the limits. The scanner/lab flagship READMEs include real Demo sections with actual tool output: [web-security-labs](https://github.com/MrVempiree/web-security-labs#demo) · [fang-sast](https://github.com/MrVempiree/fang-sast#demo) · [vulnledger](https://github.com/MrVempiree/vulnledger) · [cors-hunter](https://github.com/MrVempiree/cors-hunter#demo) · [api-bola-scan](https://github.com/MrVempiree/api-bola-scan#demo) · [prompt-shield](https://github.com/MrVempiree/prompt-shield#demo).

### 1. [web-security-labs](https://github.com/MrVempiree/web-security-labs) — learn the flaw by fixing it

**Problem:** Reading about XSS, SQL injection and broken access control doesn't teach you to recognise them — you need to see the vulnerable code run and the fixed code behave differently. **Implementation:** A zero-dependency TypeScript lab server where each lab ships both the vulnerable implementation and the remediated one, with walkthroughs showing both behaviours verbatim. **Evidence:** 65/65 tests passing (locally executed and in CI on a Node 22/24 matrix, typecheck clean), and one of two repos in the account with a fork received (the other is Aureluis-Ai). **Limitations:** Three lab classes only (XSS, SQLi, broken access control) — no SSRF, CSRF or auth labs; a teaching environment, not a production system.

### 2. [fang-sast](https://github.com/MrVempiree/fang-sast) — secure code review, dependency-free

**Problem:** Small teams need a fast, dependency-free way to catch common security flaws in Python and JavaScript/TypeScript before code review. **Implementation:** A zero-dependency SAST-lite scanner — a regex rule engine with string-literal-aware matching, secret detection with entropy heuristics, `.sastignore` and inline suppression, and CI exit codes for gating. **Evidence:** 120/120 tests passing (verified with both unittest and pytest) on clean/vulnerable fixture pairs; CI green on Python 3.11/3.12. **Limitations:** Pattern-based only — no AST parsing and no data-flow/taint analysis, so it can miss context-dependent bugs; the README says so explicitly and it is not a replacement for Semgrep or Bandit.

### 3. [vulnledger](https://github.com/MrVempiree/vulnledger) — findings management, full-stack

**Problem:** Security findings scattered across chat messages and spreadsheets don't get fixed — teams need one place to import, prioritise, assign, track and report them. **Implementation:** A self-hostable full-stack platform (Express + Drizzle + PostgreSQL API, React + Vite UI, shared typed contracts, DB migrations, Docker Compose) with a documented threat model, security design and incident-response plan. **Evidence:** Web suite 5/5 passing; API suite 12/12 passing in CI (Postgres service + migrations, `TEST_DATABASE_URL` set); CI green on format, lint, typecheck, tests, build, audit and secret-scan. **Limitations:** a drizzle-orm SQL injection (GHSA-gpj5-g38j-94v9) is recorded, with an approved upgrade still to land; there is no end-to-end test job yet.

### 4. [cors-hunter](https://github.com/MrVempiree/cors-hunter) — CORS checks with correct browser semantics

**Problem:** A misconfigured CORS policy can let a malicious site read another site's authenticated responses — but most checkers get the browser semantics wrong, and a dead target can silently pass as "clean". **Implementation:** A stdlib-only Python scanner with seven checks (wildcard, reflected and null origins, preflight) and a severity model calibrated to real browser behaviour, emitting evidence-rich JSON, Markdown and terminal reports with a `--fail-on` CI gate. **Evidence:** 48/48 tests passing on main (includes 8 new regression tests for unreachable-target handling, merged 2 Dec 2026); CI green on Python 3.11/3.12. **Limitations:** Unreachable targets are now reported inconclusive (exit 2); there is no allowlist/scope-file flag, so the operator's target list is the only scope control.

### 5. [api-bola-scan](https://github.com/MrVempiree/api-bola-scan) — API security, read-only by design

**Problem:** Broken object-level authorization — one user's ID returning another user's data — is the OWASP API #1 risk, and testing for it should never risk mutating the target. **Implementation:** A stdlib-only Python API tester that probes with unauthenticated GET requests only, comparing responses across IDs to detect BOLA/IDOR, broken authentication and excessive data exposure, with OpenAPI-spec input and JSON output. **Evidence:** 25/25 tests passing against a local fixture API with planted vulnerabilities (clean endpoints correctly unflagged); the read-only, unauthenticated-only design was verified in source, not just claimed. **Limitations:** Unauthenticated GET only — no authenticated BOLA, no JWT/session testing, no write-method testing; a focused probe, not full API security testing.

### 6. [prompt-shield](https://github.com/MrVempiree/prompt-shield) — LLM security (secondary specialisation)

**Problem:** LLM apps leak system prompts, canary secrets and tool access through prompt injection — and teams need a CI-safe way to test for that before shipping. **Implementation:** A zero-dependency Python toolkit with 42 probes across injection, canary-leak, data-exfiltration, tool-abuse and indirect/RAG injection categories, mock and OpenAI-compatible HTTP targets, a heuristic classifier, severity-weighted risk scoring and per-failure remediation guidance. **Evidence:** 80/80 tests passing; all 42 probes verified by loading the probe data; CI green on Python 3.11/3.12. **Limitations:** The classifier is heuristic pattern matching, not a ground-truth judge; probes are CI-safe marker-word tests rather than genuine adversarial red-teaming (that is jailbreak-harness's role — the two projects are kept separate deliberately).

**How the toolkit fits together** — **Hunt:** probe the target (cors-hunter, api-bola-scan, web-security-labs). **Review:** read the code for flaws (fang-sast). **Manage:** track findings to fixed (vulnledger). **AI, secondary:** test LLM apps before shipping (prompt-shield). **Verify:** reproduce each finding under enforced scope, with evidence, before believing it. **Report:** every tool emits scored, prioritised, remediation-ready output by default.

Also in the toolkit: [takeover-check](https://github.com/MrVempiree/takeover-check) — subdomain-takeover checker, first alternate for this list (49 tests on main, including the merged CNAME-matching fix) — plus [Aureluis-Ai](https://github.com/MrVempiree/Aureluis-Ai) and [ClipForge](https://github.com/MrVempiree/ClipForge). The six newest tools are in NEW IN DECEMBER 2026 below.

---

## NEW IN DECEMBER 2026

Six new tools, shipped December 2026:

| Project | What it does |
| --- | --- |
| [bundle-secrets](https://github.com/MrVempiree/bundle-secrets) | Find hardcoded API secrets in shipped JavaScript bundles — and prove which ones the app actually uses. |
| [mcp-vuln-scan](https://github.com/MrVempiree/mcp-vuln-scan) | Live security scanner for MCP servers — prompt injection, tool poisoning, secret leaks and unsafe tools, tested against the running server. |
| [jailbreak-harness](https://github.com/MrVempiree/jailbreak-harness) | Red-team harness for LLM apps — run categorized jailbreak and prompt-injection campaigns against any OpenAI-compatible endpoint and get a graded report. |
| [api-bola-scan](https://github.com/MrVempiree/api-bola-scan) | API security tester — finds BOLA/IDOR, broken auth and excessive data exposure with safe unauthenticated probes. |
| [tlsgrade](https://github.com/MrVempiree/tlsgrade) | Grade any site's TLS and security headers A-F — live handshake analysis, CSP parsing, cookie flags, exact fixes. |
| [bounty-recon-kit](https://github.com/MrVempiree/bounty-recon-kit) | Bug-bounty recon pipeline — subdomains, live hosts, tech detection and redirect-param discovery in one CLI. |

---

## CURRENTLY BUILDING

Next in the toolkit, in development now: checkers for OAuth/OIDC misconfiguration, GraphQL security, cloud-storage exposure, e-commerce business-logic tampering (price, quantity and coupon abuse) and AI-agent / MCP tool abuse. Each will be linked here once it is published with its test suite passing in CI — no links to work that is not live yet.

---

## CASE STUDIES

Short version of four pieces of work — the problem, what I did, and the outcome that can be checked.

### 1. web-security-labs — learning the flaw by fixing it

**Problem.** Most XSS / SQLi tutorials hand you a payload and a `curl` command. You never see why the fix works.
**What I built.** [web-security-labs](https://github.com/MrVempiree/web-security-labs) — XSS, SQL injection and broken-access-control labs, each with a vulnerable implementation and a remediated one side by side.
**Outcome.** 65 tests passing, 0 failing, zero runtime dependencies. The server binds to `127.0.0.1` only and refuses non-loopback binds, so deliberately vulnerable code cannot be deployed by accident.

### 2. cors-hunter & takeover-check — scanners that explain the fix

**Problem.** CORS and subdomain takeover flaws are found late, and reports rarely say how to fix them.
**What I built.** Two lightweight Python scanners, tested offline with mocked HTTP — cors-hunter zero-dependency, takeover-check one dependency (dnspython). Each finding shows the request/response evidence and a concrete remediation, with `--fail-on` exit codes for CI.
**Outcome.** Both tools are CI-runnable, with terminal, JSON and Markdown reporting. They are built for authorised testing, with evidence and a concrete fix in every finding.

### 3. Aureluis-Ai — a self-hosted AI assistant that does not depend on one provider

**Problem.** A Telegram AI bot tied to one provider stops working when that provider rate-limits or retires a model.
**What I built.** [Aureluis-Ai](https://github.com/MrVempiree/Aureluis-Ai) — TypeScript monorepo, Node 24, pnpm workspaces. Gemini → Groq → OpenRouter fallback, live `/ping` checks, code generation returned as downloadable files, admin controls that fail closed.
**Outcome.** Shipped and self-hostable with your own keys. Vitest suite 80/80 passing, typecheck clean, `/clearall` really clears sessions. Persistent sessions shipped Dec 2026.

### 4. CVE dataset contribution — proof in someone else's repo

**Problem.** The WordPress CVE dataset in [gravion-ux/wp-cve-hunter](https://github.com/gravion-ux/wp-cve-hunter) was missing an entry.
**What I did.** Submitted a PR adding CVE-2020-36170 (Ultimate Member) to the dataset.
**Outcome.** [Merged upstream as PR #1](https://github.com/gravion-ux/wp-cve-hunter/pull/1) on 21 Nov 2026 — the only third-party proof on this account, and the pattern I want to repeat.

---

## REAL WORK. REAL IMPACT.

| 40 | 65 | 01 |
| --- | --- | --- |
| **PUBLIC REPOSITORIES** — open source on GitHub, MIT-licensed | **TESTS PASSING** — in web-security-labs, 65/65, 0 failing | **EXTERNAL CVE DATASET PR** — CVE-2020-36170, [merged upstream](https://github.com/gravion-ux/wp-cve-hunter/pull/1) (21 Nov 2026) |

- **Tooling author** — flagship scanners are lightweight Python (cors-hunter zero-dependency; takeover-check one dependency, dnspython), fully unit-tested offline, with terminal, JSON and Markdown reporting.
- **Offensive security** — web penetration testing, vulnerability assessment and security automation, authorised testing only.
- **Open-source contributor** — pull request adding CVE-2020-36170 to the [wp-cve-hunter](https://github.com/gravion-ux/wp-cve-hunter) CVE dataset.
- **GitHub achievements** — Pull Shark, Quickdraw and YOLO, live on this profile.

**CORE CRAFT**

```
Web application pentesting  ████████████████████
CORS & browser trust flaws  ████████████████████
Subdomain takeover & DNS    ████████████████████
XSS automation              ████████████████████
```

*Bars mark focus areas, not scores.*

---

## GITHUB AT A GLANCE

| 40 | 65 | 01 |
| --- | --- | --- |
| **PUBLIC REPOSITORIES** | **TESTS PASSING IN WEB-SECURITY-LABS** | **EXTERNAL PR** |

40 public repositories. 662 tests passing across 14 of my own repos — every suite executed locally and passing on 10 Dec 2026: web-security-labs 65, fang-sast 120, vulnledger 17 (API 12 + web 5), cors-hunter 48, api-bola-scan 25, prompt-shield 80, takeover-check 49, Aureluis-Ai 80, bundle-secrets 17, mcp-vuln-scan 18, tlsgrade 37, bounty-recon-kit 11, jailbreak-harness 25, ClipForge 50 unit + 20 self-test. Account created 29 May 2026 — 6 months of focused security work. Figures verified by running the suites on 10 Dec 2026.

![GitHub stats for @MrVempiree](https://github-readme-stats.vercel.app/api?username=MrVempiree&show_icons=true&theme=dark&hide_border=true)
![Top languages for @MrVempiree](https://github-readme-stats.vercel.app/api/top-langs/?username=MrVempiree&layout=compact&theme=dark&hide_border=true)
![GitHub streak stats for @MrVempiree](https://github-readme-streak-stats.herokuapp.com/?user=MrVempiree&theme=dark&hide_border=true)

---

## LET'S CONNECT.

### BUILD SOMETHING GREAT.

|  |  |
| --- | --- |
| 💻 GitHub | [@MrVempiree](https://github.com/MrVempiree) |
| 🌍 Portfolio | [mrvempiree.github.io/portfolio](https://mrvempiree.github.io/portfolio/) |
| 💚 Fiverr | [mrvempiree](https://www.fiverr.com/mrvempiree) |
| ✉️ Email | mrvempiree@gmail.com |
| 📍 Based in | India · Open to remote work |

---

*Profile updated 11 Dec 2026. Test. Verify. Report.*
