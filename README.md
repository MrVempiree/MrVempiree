# LAVISH GANGWAR

**Cybersecurity Engineer · Application Security · Web Penetration Testing**

I test web applications against the OWASP Top 10 — and I build the open-source tools that automate the checks. Every finding is reproduced and evidenced before it is reported.

> **Test. Verify. Report.** A finding isn't real until it's reproduced, evidenced, and written down.

💻 [GitHub](https://github.com/MrVempiree) · 💼 [LinkedIn](https://www.linkedin.com/in/mrvempiree) · 🌍 [Portfolio](https://mrvempiree.github.io/portfolio/) · ✉️ mrvempiree@gmail.com

📍 India · Open to remote work

**Looking for:** Junior Penetration Tester / Application Security Engineer — remote roles. *(Confirm the exact target role with me — see the note at the end of this draft's companion audit.)*

---

## What I do — and the proof

Each focus area below is backed by a real repository. If there is no repo behind a claim, it is not on this page.

| Focus area | Evidence on this profile |
|---|---|
| Cybersecurity engineering | web-security-labs, vulnledger, cors-hunter, takeover-check |
| Application security | web-security-labs (XSS / SQLi / IDOR, vulnerable + secure pairs), vulnledger |
| Web penetration testing | cors-hunter, takeover-check, fang-scan, grave-dns, ValnScanner, XXS-AUTOMATION |
| Bug bounty research | fang-bounty (scope checks, dedupe, CVSS 3.1 scoring, report generation), crimson-recon |
| Vulnerability assessment | cors-hunter (6 checks, evidence + fix per finding), takeover-check (15 service fingerprints), vulnledger (findings tracking) |
| Security automation | cors-hunter, takeover-check, XXS-AUTOMATION, ValnScanner — zero-dependency, CI-runnable scanners |
| Python development | cors-hunter, takeover-check, crimson-recon, fang-bounty, vamp-bot, nightnotes |
| JavaScript and TypeScript development | web-security-labs, Aureluis-Ai, vulnledger, ValnScanner, XXS-AUTOMATION, client-side tools |
| AI application development | Aureluis-Ai — multi-provider Telegram assistant (Gemini → Groq → OpenRouter) |
| AI agents and automation | Aureluis-Ai — provider fallback, code generation as files, admin controls |
| Prompt engineering | Aureluis-Ai — file analysis from uploads, code extraction (40+ languages), provider routing |
| Security research | web-security-labs, CVE dataset contribution (CVE-2020-36170) |
| Open-source development | 30 public repositories, MIT-licensed; 1 external CVE dataset PR merged upstream |

**Method:** `recon → test → verify → report`. Map trust boundaries first (origins, DNS, input points). Test methodically and capture evidence, not just the claim. Automate the check into a tested tool so it never gets skipped.

**Scope:** authorised testing only. Every tool on this profile is built and documented for systems you own or have explicit permission to test.

---

## 🚩 Flagship projects

Judge me on these four. Everything else on this profile supports them.

### 1. web-security-labs — learn the flaw by fixing it

Reproducible web application security labs. Each lab pairs a **working vulnerable implementation** with a **remediated one**, plus automated tests that prove the two behave differently.

- **Labs:** XSS (CWE-79) · SQL injection (CWE-89) · Broken access control / IDOR (CWE-639)
- **65 tests passing, 0 failing** — zero runtime dependencies. Node ≥ 22.6 is the only requirement.
- **Safety is the design:** binds to `127.0.0.1` only, refuses non-loopback binds, exits non-zero on refusal. Deliberately vulnerable code that cannot be deployed by accident.

```bash
git clone https://github.com/MrVempiree/web-security-labs.git
cd web-security-labs
npm test        # 65 passing
npm start       # lab server on http://127.0.0.1:8080
```

[web-security-labs →](https://github.com/MrVempiree/web-security-labs) · TypeScript · MIT

### 2. cors-hunter & takeover-check — the scanner pair

Two zero-dependency Python scanners, unit-tested offline with mocked HTTP, built for authorised testing only.

| Tool | What it finds |
|---|---|
| [cors-hunter](https://github.com/MrVempiree/cors-hunter) | Reflected origins, trusted `null` origin, wildcard-with-credentials, subdomain trust, lookalike-domain trust, broken preflight — 6 targeted checks, each with evidence and a concrete fix. Terminal, JSON, and Markdown reports; `--fail-on` exit codes for CI. |
| [takeover-check](https://github.com/MrVempiree/takeover-check) | Dangling CNAMEs matched against **15 service fingerprints**, classified with evidence. |

```bash
python -m cors_hunter.cli https://api.example.com
python -m takeover_check example.com
```

Python · MIT · CI · zero dependencies

### 3. Aureluis-Ai — a self-hosted AI assistant on Telegram

A TypeScript monorepo (Node 24, pnpm workspaces) that turns any Telegram chat into a multi-provider AI assistant — code generation, file analysis, and defensive cybersecurity tooling.

- **Multi-provider fallback:** Gemini → Groq → OpenRouter, automatically, on failure or rate limit — with live `/ping` latency checks per provider.
- **Code generation that ships as files:** fenced code blocks are extracted (40+ languages) and sent back as downloadable files, plus a combined JSON bundle.
- **Admin controls:** stats, user tracking, ban/unban, broadcast, public/private mode — every admin command checks the sender's Telegram ID. Private by default, fails closed.
- **Self-hosted by design:** no SaaS, no database — you bring your own API keys, bot token, and server.

```bash
git clone https://github.com/MrVempiree/Aureluis-Ai.git
cd Aureluis-Ai
pnpm install --frozen-lockfile
```

[Aureluis-Ai →](https://github.com/MrVempiree/Aureluis-Ai) · TypeScript · MIT

> Honest note: this is my most ambitious project and my least finished one. Sessions are in-memory, there is no test suite yet, typecheck reports pre-existing errors, and `/clearall` is a known stub. Fixing those is my next milestone — see the roadmap below.

### 4. vulnledger — a vulnerability findings platform

A self-hostable platform to import, prioritise, assign, track, and export sanitised vulnerability findings. TypeScript · Express · React · PostgreSQL.

> Honest note: this has not yet been run end-to-end — the Docker Compose setup and PostgreSQL flow are unproven. Running it end-to-end and enabling its CI workflow is on the roadmap below. I will not present it as production-ready until that run is recorded.

[vulnledger →](https://github.com/MrVempiree/vulnledger) · TypeScript · MIT

---

## 📦 All public repositories

30 public repositories, verified 29 November 2026. Grouped by what they are for. Forks are labelled as forks — they are not presented as my own work.

### Security scanners & recon

| Project | What it does | Stack |
|---|---|---|
| [cors-hunter](https://github.com/MrVempiree/cors-hunter) | CORS misconfiguration scanner — 6 checks, evidence + fix per finding | Python |
| [takeover-check](https://github.com/MrVempiree/takeover-check) | Subdomain takeover checker — 15 service fingerprints | Python |
| [ValnScanner](https://github.com/MrVempiree/ValnScanner) | Security scanning for web technologies and security automation | TypeScript |
| [XXS-AUTOMATION](https://github.com/MrVempiree/XXS-AUTOMATION) | Automation toolkit for web app testing and vulnerability research | TypeScript |
| [crimson-recon](https://github.com/MrVempiree/crimson-recon) | Offline attack-surface review from saved nmap, header & DNS evidence — zero network calls | Python |
| [fang-bounty](https://github.com/MrVempiree/fang-bounty) | Offline bug-bounty workflow — scope checks, dedupe, CVSS 3.1 scoring, report generation | Python |
| [nightcrawl](https://github.com/MrVempiree/nightcrawl) | Recon checklist planner for authorised security testing | JavaScript |

### Labs & learning

| Project | What it does | Stack |
|---|---|---|
| [web-security-labs](https://github.com/MrVempiree/web-security-labs) | Hands-on OWASP Top 10 labs — vulnerable + secure, 65 tests | TypeScript |

### Client-side security tools — nothing leaves the browser

| Project | What it does | Stack |
|---|---|---|
| [fang-scan](https://github.com/MrVempiree/fang-scan) | Security headers checker — grades HTTP headers A–F with fixes | JavaScript |
| [grave-dns](https://github.com/MrVempiree/grave-dns) | DNS security analyser — SPF, DMARC, DKIM, CAA, MX graded with fixes | JavaScript |
| [crypt-keeper](https://github.com/MrVempiree/crypt-keeper) | Password strength analyser and secure generator | JavaScript |
| [fang-jwt](https://github.com/MrVempiree/fang-jwt) | JWT inspector — decode, check expiry, flag weak patterns | JavaScript |
| [crypt-share](https://github.com/MrVempiree/crypt-share) | Encrypted note sharing with AES-GCM links — no server, no uploads | JavaScript |
| [crypt-cipher](https://github.com/MrVempiree/crypt-cipher) | Cipher playground with frequency analysis | JavaScript |

### Platforms & apps

| Project | What it does | Stack |
|---|---|---|
| [vulnledger](https://github.com/MrVempiree/vulnledger) | Vulnerability findings platform — import, prioritise, assign, track, export | TypeScript |
| [Aureluis-Ai](https://github.com/MrVempiree/Aureluis-Ai) | Self-hosted Telegram AI assistant — multi-provider fallback | TypeScript |
| [vamp-bot](https://github.com/MrVempiree/vamp-bot) | Chat-bot framework — router, middleware, rate limiting, offline simulator | Python |
| [nightnotes](https://github.com/MrVempiree/nightnotes) | Notes app — stdlib backend, SQLite, PBKDF2 auth, zero dependencies | Python |
| [bat-signal](https://github.com/MrVempiree/bat-signal) | Uptime & status dashboard with latency sparklines | JavaScript |

### Forks & collaborations — not my original work

| Project | What it is | Note |
|---|---|---|
| [mcp-shield](https://github.com/MrVempiree/mcp-shield) | Defensive security auditor for MCP servers | Fork of [gravion-ux/mcp-shield](https://github.com/gravion-ux/mcp-shield) by Priyanshu Kumar Thakur |
| [wp-cve-hunter](https://github.com/MrVempiree/wp-cve-hunter) | WordPress CVE fingerprinter | Fork of [gravion-ux/wp-cve-hunter](https://github.com/gravion-ux/wp-cve-hunter) by Priyanshu Kumar Thakur |

**Contribution:** pull request adding **CVE-2020-36170** (Ultimate Member) to the [gravion-ux/wp-cve-hunter](https://github.com/gravion-ux/wp-cve-hunter) CVE dataset.

### Side projects — not security work

Small tools, kept separate so they don't dilute the security story: [Vclipper](https://github.com/MrVempiree/Vclipper) (local-first browser video clipper) · [shadow-qr](https://github.com/MrVempiree/shadow-qr) (QR generator/decoder) · [moonlit-md](https://github.com/MrVempiree/moonlit-md) (markdown editor) · [bloodline](https://github.com/MrVempiree/bloodline) (GitHub stats card generator) · [vamp-pomodoro](https://github.com/MrVempiree/vamp-pomodoro) (focus timer).

### Kept for reference — duplicates, not promoted

[vamp-vault](https://github.com/MrVempiree/vamp-vault) duplicates `crypt-share` (encrypted notes) and [nightwatch](https://github.com/MrVempiree/nightwatch) duplicates `bat-signal` (uptime monitoring). Both repos are kept for reference; the canonical versions are linked above.

### This profile & portfolio

[MrVempiree](https://github.com/MrVempiree/MrVempiree) — this profile README and brand assets · [portfolio](https://github.com/MrVempiree/portfolio) — personal portfolio site

---

## 🛠 Skills & stack

**Languages:** Python · TypeScript · JavaScript · SQL · HTML/CSS

**Security:** OWASP Top 10 · CORS & subdomain takeover · XSS / SQLi / IDOR · Security headers & email DNS (SPF / DMARC / DKIM) · JWT & crypto misuse · CVSS 3.1 · Burp Suite

**Engineering:** Python (stdlib-first, zero-dependency scanners) · TypeScript / Node 22–24 · Express 5 · React + Vite · PostgreSQL + Drizzle · SQLite · WebCrypto / AES-GCM · Zod · pnpm workspaces · GitHub Actions CI

**AI:** Multi-provider LLM fallback (Gemini, Groq, OpenRouter) · Telegram Bot API · Prompt design for code extraction & file analysis · In-memory session management

**What I don't claim:** no cloud, DevOps, or Docker expertise is claimed here — [vulnledger](https://github.com/MrVempiree/vulnledger) is honest that its Docker setup hasn't been run yet. I list what the repos prove.

---

## 📊 By the numbers — honest ones

| 30 | 65 | 3 | 1 |
|---|---|---|---|
| **Public repositories** (verified 29 Nov 2026) | **Tests passing in web-security-labs** (65/65, 0 failing) | **Flagship labs** (XSS, SQLi, IDOR) | **External CVE dataset PR** |

- **Account created:** 29 May 2026 — this profile is 6 months old.
- **GitHub achievements:** Quickdraw + YOLO, live on this profile.
- **Most-starred repo:** Aureluis-Ai.

No star total is claimed here: the star count on this account moved sharply on 29 November 2026 and has not been verified as organic community interest, so it is not used as proof. The work above is the argument.

---

## 🗺️ Roadmap — what I'm fixing next

1. **Aureluis-Ai:** add a test suite, fix the pre-existing typecheck errors, make `/clearall` actually clear sessions, and move sessions out of memory.
2. **vulnledger:** run it end-to-end (PostgreSQL + Docker Compose), record the run, and enable the CI workflow it already ships.
3. **Docs & hygiene:** add SECURITY.md to the flagship scanners, fix the licence holder errors, add topics to every repo, and publish live demos only where they verifiably load.
4. **web-security-labs:** add a fourth lab in the same vulnerable + secure + tested pattern.

---

## 📫 Let's connect

|  |  |
| --- | --- |
| 💻 GitHub | [@MrVempiree](https://github.com/MrVempiree) |
| 💼 LinkedIn | [mrvempiree](https://www.linkedin.com/in/mrvempiree) |
| 🌍 Portfolio | [mrvempiree.github.io/portfolio](https://mrvempiree.github.io/portfolio/) |
| ✉️ Email | mrvempiree@gmail.com |
| 📍 Based in | India · Open to remote work |

---

*Test. Verify. Report.*
