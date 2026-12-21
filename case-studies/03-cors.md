# Case Study 3 — CORS Misconfiguration, lab-based

_Sanitised, lab-based case study. Built and tested only against my own local lab code
([web-security-labs](https://github.com/MrVempiree/web-security-labs) and companion scanners).
No client, company, target, credential, or real-user data appears here. Payloads are
shown in inert/lab form for education and defence._


## Vulnerable pattern
The API reflects any `Origin` back in `Access-Control-Allow-Origin` while also
sending `Access-Control-Allow-Credentials: true` — or trusts `null`, or uses a
wildcard with credentials. Any website can then read authenticated responses
cross-origin in a victim's browser.

## Safe confirmation (lab only)
1. Send lab requests with crafted `Origin` values (untrusted origin, `null`,
   subdomain look-alikes) and record the response headers.
2. Vulnerable: the untrusted origin is reflected **and** credentials are allowed.
   Not a finding by itself: wildcard `*` without credentials on public data.
3. Verify preflight behaviour matches the actual response policy.

## Impact if present in production
Cross-origin reading of authenticated API data by attacker-controlled sites —
data theft without needing XSS. Severity scales with the sensitivity of the API.

## Fix
- Allowlist exact trusted origins; never reflect arbitrary origins with credentials.
- Never allow `null` origin with credentials; avoid regex origin matching.
- Keep CORS policy identical across preflight and actual responses, and test it.

## Regression test
Header-assertion tests for trusted, untrusted, and `null` origins run in CI;
the scanner flags reflection-with-credentials as the reportable combination,
which keeps false positives (public wildcard APIs) out of reports.

