# Case Study 2 — BOLA / IDOR (Broken Object Level Authorization), lab-based

_Sanitised, lab-based case study. Built and tested only against my own local lab code
([web-security-labs](https://github.com/MrVempiree/web-security-labs) and companion scanners).
No client, company, target, credential, or real-user data appears here. Payloads are
shown in inert/lab form for education and defence._


## Vulnerable pattern
An API returns an object by ID (`GET /api/orders/{id}`) after checking only that the
caller is logged in — not that the object belongs to the caller. Changing the ID
reads someone else's record. This is OWASP API Security #1 for a reason.

## Safe confirmation (lab only)
1. Create two lab accounts, A and B, each with its own object.
2. As A, request B's object ID. Vulnerable behaviour: full record returned.
   Correct behaviour: `403`/`404` with no data leak in the body.
3. Check list endpoints too: unbounded lists and excessive fields in responses
   are the same failure family. My scanner uses read-only probes only.

## Impact if present in production
Horizontal privilege escalation at scale: enumerate IDs, harvest other users'
records. Often Critical when records contain personal or financial data.

## Fix
- Authorise every object access server-side against the caller's identity/tenant —
  on read, update, delete, and nested routes alike.
- Prefer unguessable IDs as defence in depth, never as the only control.
- Return minimal fields; paginate and cap list endpoints.

## Regression test
Two-account test in CI: A's token must never read B's object, in either direction,
including after refactors. If the test is missing, the bug class is assumed present.

