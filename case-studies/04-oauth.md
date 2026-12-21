# Case Study 4 — OAuth 2.0 / OIDC Misconfiguration, lab-based

_Sanitised, lab-based case study. Built and tested only against my own local lab code
([web-security-labs](https://github.com/MrVempiree/web-security-labs) and companion scanners).
No client, company, target, credential, or real-user data appears here. Payloads are
shown in inert/lab form for education and defence._


## Vulnerable pattern
A login flow that skips the protections the specs added after real attacks:
no PKCE on a public client, missing/unchecked `state` (login CSRF), missing
`nonce` in OIDC, loose redirect-URI matching (open redirect → code/token theft),
implicit flow still enabled, or `alg=none`/weak JWT validation on the API side.

## Safe confirmation (lab only)
1. Walk the lab authorization request and inventory parameters: `response_type`,
   PKCE challenge/method, `state`, `nonce`, `redirect_uri` handling.
2. Tamper one variable at a time against the lab IdP (e.g. altered redirect URI,
   dropped `state`) and record whether the flow still completes.
3. Present malformed lab tokens (`alg=none`, wrong audience/issuer) to the lab API
   and confirm rejection. No real identity provider is ever probed.

## Impact if present in production
Account takeover paths: stolen authorization codes via redirect flaws, login CSRF,
token replay/confusion between clients or audiences.

## Fix
- Authorization Code flow + PKCE (S256) for public clients; disable implicit flow.
- Exact-match redirect URIs; generate and verify `state` and `nonce`.
- Validate JWT signature, issuer, audience, and expiry server-side; pin algorithms.

## Regression test
Config-audit checks (my oauth-audit tool) run against the lab client registration
in CI, so a dropped PKCE requirement or a loosened redirect URI fails the build
instead of reaching production.

