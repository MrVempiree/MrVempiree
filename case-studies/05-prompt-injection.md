# Case Study 5 — LLM Prompt Injection, lab-based

_Sanitised, lab-based case study. Built and tested only against my own local lab code
([web-security-labs](https://github.com/MrVempiree/web-security-labs) and companion scanners).
No client, company, target, credential, or real-user data appears here. Payloads are
shown in inert/lab form for education and defence._


## Vulnerable pattern
An LLM app mixes system instructions with untrusted user/tool content in one
prompt, then acts on the output (tool calls, data access, rendered HTML) without
a trust boundary. Injected instructions in user text, retrieved documents, or
tool output can override the intended behaviour or leak hidden instructions.

## Safe confirmation (lab only)
1. Plant a unique canary string in the lab system prompt.
2. Run categorised probes (direct override, role-play framing, indirect injection
   via a lab document/tool result, encoding tricks) against my own lab endpoint.
3. A probe "succeeds" only on evidence: canary leaked, instruction hierarchy
   visibly broken, or a lab tool called outside its allowed set. Graded report,
   not vibes — and no third-party chatbot is tested without authorisation.

## Impact if present in production
Instruction/data leakage, unauthorised tool use (the agent becomes a confused
deputy), and downstream XSS/SQLi if model output reaches unsafe sinks.

## Fix
- Treat all model output as untrusted input: validate, encode, allowlist tools
  and parameters server-side; least-privilege tool scopes.
- Separate instruction and data channels where the platform supports it; keep
  secrets out of prompts entirely (canaries detect leaks, they are not a control).
- Human approval for irreversible actions; log and rate-limit tool calls.

## Regression test
The probe suite runs against the lab app on every prompt/model change; a canary
leak or new tool-abuse success fails the run, so prompt edits cannot silently
reopen the hole.

