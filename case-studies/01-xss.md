# Case Study 1 — Cross-Site Scripting (XSS), lab-based

_Sanitised, lab-based case study. Built and tested only against my own local lab code
([web-security-labs](https://github.com/MrVempiree/web-security-labs) and companion scanners).
No client, company, target, credential, or real-user data appears here. Payloads are
shown in inert/lab form for education and defence._


## Vulnerable pattern
User input is reflected into HTML without context-appropriate output encoding
(e.g. a search term echoed into the page, or a comment stored and rendered as markup).
In the lab, the vulnerable route and the remediated route sit side by side so the
difference is provable, not asserted.

## Safe confirmation (lab only)
1. Submit a unique inert marker string and check whether it returns unencoded in HTML.
2. Confirm execution context with a harmless lab payload that only changes the lab
   page title — never a payload that exfiltrates data or touches a real session.
3. Re-run against the remediated route: the same input must render as inert text.

## Impact if present in production
Session-context script execution in a victim's browser: actions performed as the
victim, UI redress, and — combined with weak cookie flags — session theft. Severity
depends on where it fires (authenticated/admin surfaces are worse).

## Fix
- Encode on output for the exact context (HTML, attribute, JS, URL) — framework
  auto-escaping on, no raw-HTML sinks for user data.
- Sanitise rich text with an allowlist sanitiser if HTML input is truly required.
- Defence in depth: strict Content-Security-Policy, `HttpOnly` + `Secure` +
  `SameSite` cookies.

## Regression test
Automated test asserts the marker payload is encoded in the remediated route and
that the vulnerable route is the only one executing it — the lab pair keeps the
bug class permanently demonstrable and the fix permanently verified.

