# Case Studies — sanitised, lab-based

_Sanitised, lab-based case study. Built and tested only against my own local lab code
([web-security-labs](https://github.com/MrVempiree/web-security-labs) and companion scanners).
No client, company, target, credential, or real-user data appears here. Payloads are
shown in inert/lab form for education and defence._


Each study follows the same shape: vulnerable pattern → how I confirm it safely in a lab →
impact if it existed in production → fix → regression test. They demonstrate method, not
a trophy list: real disclosures stay confidential until the vendor publishes.

| # | Study | Companion repo |
|---|-------|----------------|
| 1 | [Reflected & stored XSS](01-xss.md) | web-security-labs, fang-sast |
| 2 | [BOLA / IDOR in APIs](02-bola-idor.md) | api-bola-scan, web-security-labs |
| 3 | [CORS misconfiguration](03-cors.md) | cors-hunter |
| 4 | [OAuth 2.0 / OIDC misconfiguration](04-oauth.md) | oauth-audit |
| 5 | [LLM prompt injection](05-prompt-injection.md) | prompt-shield, jailbreak-harness |

**Authorised use only:** run these techniques only on systems you own or have written
permission to test.

