<img src="hero-banner.png" alt="VEMPIRE — Cybersecurity Researcher & Web Pentester" width="100%"/>

<img src="avatar.png" alt="Lavish Gangwar" width="90" align="left"/>

# LAVISH GANGWAR

**Cybersecurity Researcher · Web Pentester · Security Automation**

I test web applications against the OWASP Top 10 — and I build the open-source tools that automate the checks. Every finding is reproduced and evidenced before it is reported.

> **Test. Verify. Report.** A finding isn't real until it's reproduced, evidenced, and written down.

💻 [GitHub](https://github.com/MrVempiree) · 💼 [LinkedIn](https://www.linkedin.com/in/mrvempiree) · 🌍 [Portfolio](https://mrvempiree.github.io/portfolio/) · ✉️ mrvempiree@gmail.com

📍 India · Open to remote work

---

## What I do

```
recon → test → verify → report
```

|  |  |
| --- | --- |
| **THINK** | Map the trust boundaries first: origins, DNS records, input points. |
| **EXECUTE** | Test methodically — and capture the evidence, not just the claim. |
| **BUILD** | Automate the check into a tested tool, so it never gets skipped. |

**My hunting ground:** CORS misconfigurations · Subdomain takeover & dangling DNS · XSS automation · OWASP Top 10 web flaws · Security headers & email DNS (SPF / DMARC / DKIM) · JWT & crypto misuse

---

<img src="banner-strip.svg" alt="TEST. VERIFY. REPORT." width="100%"/>

---

## 🚩 Flagship projects

These three are the work I want to be judged on. Everything else on this profile supports them.

### 1. web-security-labs — learn the flaw by fixing it

Reproducible web application security labs. Each lab pairs a **working vulnerable implementation** with a **remediated one**, plus automated tests that prove the two behave differently.

- **Labs:** XSS (CWE-79) · SQL injection (CWE-89) · Broken access control / IDOR (CWE-639)
- **65 tests passing, 0 failing** — and zero runtime dependencies. Node ≥ 22.6 is the only requirement.
- **Safety is the design:** binds to `127.0.0.1` only, refuses non-loopback binds, exits non-zero on refusal. Deliberately vulnerable code that cannot be deployed by accident.
- **Why it matters:** most tutorials hand you a payload. This shows you both sides of the fix, in one readable file, with a test that fails if you break either.

```bash
git clone https://github.com/MrVempiree/web-security-labs.git
cd web-security-labs
npm test        # 65 passing
npm start       # lab server on http://127.0.0.1:8080
```

[web-security-labs →](https://github.com/MrVempiree/web-security-labs) · TypeScript · MIT

### 2. Aureluis-Ai — a self-hosted AI assistant on Telegram

A TypeScript monorepo (Node 24, pnpm workspaces) that turns any Telegram chat into a multi-provider AI assistant — with code generation, file analysis, and defensive cybersecurity tooling.

- **Multi-provider fallback:** Gemini → Groq → OpenRouter, automatically, on failure or rate limit — with live `/ping` latency checks per provider.
- **Code generation that ships as files:** fenced code blocks are extracted (40+ languages) and sent back as downloadable files, plus a combined JSON bundle.
- **Admin controls:** stats, user tracking, ban/unban, broadcast, public/private mode — every admin command checks the sender's Telegram ID. Private by default, fails closed.
- **Self-hosted by design:** no SaaS, no database — you bring your own API keys, bot token, and server.

```bash
git clone https://github.com/MrVempiree/Aureluis-Ai.git
cd Aureluis-Ai
pnpm install --frozen-lockfile
```

[ Aureluis-Ai →](https://github.com/MrVempiree/Aureluis-Ai) · TypeScript · MIT · ⭐ most-starred repo on this profile

> Honest note: this is my most ambitious project and my least finished one. Sessions are in-memory, there is no test suite yet, and `/clearall` is a known stub. Fixing those three things is my next milestone — see the roadmap below.

### 3. cors-hunter & takeover-check — the scanner pair

Two zero-dependency Python scanners, fully unit-tested offline with mocked HTTP, built for authorised testing only.

| Tool | What it finds |
| --- | --- |
| [cors-hunter](https://github.com/MrVempiree/cors-hunter) | Reflected origins, trusted `null` origin, wildcard-with-credentials, subdomain trust, lookalike-domain trust, broken preflight — 6 targeted checks, each with evidence and a concrete fix. Terminal, JSON, and Markdown reports; `--fail-on` exit codes for CI. |
| [takeover-check](https://github.com/MrVempiree/takeover-check) | Dangling CNAMEs matched against **15 service fingerprints**, classified with evidence. |

```bash
python -m cors_hunter.cli https://api.example.com
python -m takeover_check example.com
```

Python · MIT · CI · zero dependencies

---

## 📦 Everything I've built

All public repositories, as listed on 29 November 2026. Grouped by what they are for — not by when they were made.

### Security scanners & recon

| Project | What it does | Stack |
| --- | --- | --- |
| [cors-hunter](https://github.com/MrVempiree/cors-hunter) | CORS misconfiguration scanner — 6 checks, evidence + fix per finding | Python |
| [takeover-check](https://github.com/MrVempiree/takeover-check) | Subdomain takeover checker — 15 service fingerprints | Python |
| [ValnScanner](https://github.com/MrVempiree/ValnScanner) | Security scanning for web technologies — work in progress | TypeScript |
| [XXS-AUTOMATION](https://github.com/MrVempiree/XXS-AUTOMATION) | Automation toolkit for web app testing and vulnerability research | TypeScript |
| [crimson-recon](https://github.com/MrVempiree/crimson-recon) | Offline attack-surface review from saved nmap, header & DNS evidence — zero network calls | Python |
| [fang-bounty](https://github.com/MrVempiree/fang-bounty) | Offline bug-bounty workflow — scope checks, dedupe, CVSS 3.1 scoring, report generation | Python |
| [nightcrawl](https://github.com/MrVempiree/nightcrawl) | Recon checklist planner for authorised security testing | JavaScript |

### Labs & learning

| Project | What it does | Stack |
| --- | --- | --- |
| [web-security-labs](https://github.com/MrVempiree/web-security-labs) | Hands-on OWASP Top 10 labs — vulnerable + secure, 65 tests | TypeScript |

### Client-side security tools — nothing leaves the browser

| Project | What it does | Stack |
| --- | --- | --- |
| [fang-scan](https://github.com/MrVempiree/fang-scan) | Security headers checker — grades HTTP headers A–F with fixes | JavaScript |
| [grave-dns](https://github.com/MrVempiree/grave-dns) | DNS security analyser — SPF, DMARC, DKIM, CAA, MX graded with fixes | JavaScript |
| [crypt-keeper](https://github.com/MrVempiree/crypt-keeper) | Password strength analyser and secure generator | JavaScript |
| [fang-jwt](https://github.com/MrVempiree/fang-jwt) | JWT inspector — decode, check expiry, flag weak patterns | JavaScript |
| [crypt-share](https://github.com/MrVempiree/crypt-share) | Encrypted note sharing with AES-GCM links — no server, no uploads | JavaScript |
| [vamp-vault](https://github.com/MrVempiree/vamp-vault) | Client-side encrypted notes vault with WebCrypto | JavaScript |
| [shadow-qr](https://github.com/MrVempiree/shadow-qr) | QR code generator and decoder in the browser, with security tips | JavaScript |
| [crypt-cipher](https://github.com/MrVempiree/crypt-cipher) | Cipher playground with frequency analysis | JavaScript |

### Platforms & full-stack

| Project | What it does | Stack |
| --- | --- | --- |
| [vulnledger](https://github.com/MrVempiree/vulnledger) | Self-hostable vulnerability findings platform — import, prioritise, assign, track, export sanitised reports | TypeScript · Express · React · PostgreSQL |
| [Aureluis-Ai](https://github.com/MrVempiree/Aureluis-Ai) | Self-hosted Telegram AI assistant — multi-provider fallback | TypeScript · Node 24 |
| [vamp-bot](https://github.com/MrVempiree/vamp-bot) | Platform-agnostic chat-bot framework — router, middleware, rate limiting, offline simulator | Python |
| [nightwatch](https://github.com/MrVempiree/nightwatch) | Full-stack uptime monitor — SQLite history, incidents, dark status page | Python |
| [nightnotes](https://github.com/MrVempiree/nightnotes) | Full-stack notes app — stdlib backend, SQLite, PBKDF2 auth, zero dependencies | Python |
| [bat-signal](https://github.com/MrVempiree/bat-signal) | Uptime & status dashboard with latency sparklines | JavaScript |

### Apps & Vempire side projects

| Project | What it does | Stack |
| --- | --- | --- |
| [Vclipper](https://github.com/MrVempiree/Vclipper) | Local-first browser video clipper & editor, bring-your-own-API-key | JavaScript |
| [bloodline](https://github.com/MrVempiree/bloodline) | GitHub profile stats card generator | JavaScript |
| [moonlit-md](https://github.com/MrVempiree/moonlit-md) | Vempire-themed markdown editor with live preview | JavaScript |
| [vamp-pomodoro](https://github.com/MrVempiree/vamp-pomodoro) | Vempire-themed Pomodoro focus timer | JavaScript |
| [portfolio](https://github.com/MrVempiree/portfolio) | Personal portfolio site | HTML |

### This profile

| Project | What it does |
| --- | --- |
| [MrVempiree](https://github.com/MrVempiree/MrVempiree) | This profile README, banners, and brand assets |

---

<img src="orbit-diagram.png" alt="Tech orbit — Web Security, CORS, Subdomain Takeover, XSS, Python, Burp Suite" width="100%"/>

## 🛠 Skills & stack

**Languages**

![Python](https://img.shields.io/badge/Python-0A0E1A?style=for-the-badge&logo=python&logoColor=3776AB) ![TypeScript](https://img.shields.io/badge/TypeScript-0A0E1A?style=for-the-badge&logo=typescript&logoColor=3178C6) ![JavaScript](https://img.shields.io/badge/JavaScript-0A0E1A?style=for-the-badge&logo=javascript&logoColor=F7DF1E)

**Security**

![Burp Suite](https://img.shields.io/badge/Burp_Suite-0A0E1A?style=for-the-badge&logo=burpsuite&logoColor=FF6633) ![OWASP](https://img.shields.io/badge/OWASP-0A0E1A?style=for-the-badge&logo=owasp&logoColor=FFFFFF)

**Workflow & platforms**

![Git](https://img.shields.io/badge/Git-0A0E1A?style=for-the-badge&logo=git&logoColor=F05032) ![GitHub](https://img.shields.io/badge/GitHub-0A0E1A?style=for-the-badge&logo=github&logoColor=FFFFFF)

**What I actually use, from these repos:** Python (stdlib-first, zero-dependency scanners) · TypeScript / Node 22–24 · Express 5 · React + Vite · PostgreSQL + Drizzle · SQLite · WebCrypto / AES-GCM · Zod · pnpm workspaces · GitHub Actions CI

**What I don't claim:** no cloud, DevOps, or Docker expertise is claimed here — [vulnledger](https://github.com/MrVempiree/vulnledger) is honest that its Docker setup hasn't been run yet. I list what the repos prove.

---

## 🤝 Open-source contributions

- **CVE dataset contribution** — pull request adding **CVE-2020-36170** (Ultimate Member) to the [wp-cve-hunter](https://github.com/gravion-ux/wp-cve-hunter) CVE dataset.
- **Tooling author** — flagship scanners are zero-dependency, unit-tested offline, with terminal, JSON, and Markdown reporting.

*Want a contribution from me? The fastest way is an issue on one of the flagship repos above.*

---

## 📊 By the numbers — honest ones

<img src="builder-pass.png" alt="BUILDER PASS — Lavish Gangwar, @MrVempiree, Cybersecurity Researcher & Web Pentester, 30 public repos, 66 tests, GitHub Achievements Quickdraw and YOLO" width="100%"/>

| 30 | 8 | 1 | 65 |
| --- | --- | --- | --- |
| **Public repositories** | **Total stars** (verified 29 Nov 2026) | **Follower** | **Tests passing in web-security-labs** |

- **Account created:** 29 May 2026 — this profile is 6 months old.
- **Public gists:** 0 · **Following:** 1
- **GitHub achievements:** Quickdraw + YOLO, live on this profile.
- **Most-starred repo:** Aureluis-Ai (2 stars).

These numbers are small and I know it. I'm not hiding them behind a badge — the work above is the argument, and the numbers will follow it.

---

## 🗺️ Roadmap — what I'm fixing next

1. **Aureluis-Ai:** add a test suite, fix the pre-existing typecheck errors, make `/clearall` actually clear sessions, and move sessions out of memory (the Drizzle/PostgreSQL scaffolding is already in the repo).
2. **vulnledger:** run it end-to-end locally (PostgreSQL + Docker Compose), enable the CI workflow it already ships, and set the repository topics its own README suggests.
3. **Small tools:** add topics to every repo, publish live demos for the client-side tools, and merge the two overlapping encrypted-notes tools into one canonical project.
4. **web-security-labs:** add a fourth lab in the same vulnerable + secure + tested pattern.

---

## 📫 Let's connect

|  |  |
| --- | --- |
| 💻 GitHub | [@MrVempiree](https://github.com/MrVempiree) |
| 💼 LinkedIn | [mrvempiree](https://www.linkedin.com/in/mrvempiree) |
| 🌍 Portfolio | [mrvempiree.github.io/portfolio](https://mrvempiree.github.io/portfolio/) |
| ✉️ Email | mrvempiree@gmail.com |
| 🌍 Based in | India · Open to remote work |

---

*Test. Verify. Report.*
