# Subagent brief template

Use one agent per area (e.g. UX, CRO, QA, special links/security, end-to-end), ~3–5 total. Agents run in the background; their final message arrives as a notification and the full transcript sits in an output file — parse the last assistant text for the JSON.

## Template

```
You are re-verifying findings of a website audit on the LIVE site <URL> on <date>. Drive the browser with the browser tool (<tool names>). If you cannot call it, return exactly "NO_BROWSER".

Rules:
- Open your own tabs in group "<qa-area>"; close only your own tabs at the end.
- Change nothing on the site. Submit NO form, send NO email, let NO request reach <submission endpoints>. To test failure handling, intercept in the page's MAIN world (script tag) and verify the patch before clicking (technique attached).
- Never confirm a booking. Never type a password.
- If you change stored state (cart, region, consent), save it first and restore it after.
- Measure with in-page JS; for phone widths use emulation and say which method you used.
- Before any screenshot, pin region/currency explicitly and dismiss geo banners; no capture may show detected time zone, country or tester accounts.
- Save screenshots to <evidence dir>/<ID>-<short>.png (viewport). Every FAIL needs one that clearly shows the defect.
- Judge strictly against the ORIGINAL acceptance criteria below (literal reading). Say explicitly where the previous report's claim differs from what you see.
- Report only what you observed today. Disclose any accidental side effect (e.g. a request that reached the server) with time in UTC and identity used.

Return ONLY a JSON array, one object per finding:
{"id","status":"PASS|FAIL|PARTIAL|DECLINED|PARKED|BLOCKED","actual","measurements","viewport","pages_checked":[],"screenshots":[{"path","caption"}],"reproduce":[],"disagrees_with_previous":bool,"note"}
plus optionally {"id":"NEW","new_issues":[{"title","page","evidence","screenshot"}]}.

Previous report's claims (may be wrong):
<<< … >>>

Your findings (verbatim from the original):
### <ID> — <title>
PAGE / ORIGINAL ISSUE / EXPECTED / DEVELOPER ACCEPTANCE / ORIGINAL TECHNICAL EVIDENCE
```

## Lessons from past rounds
- Subagent live submissions get refused by the permission system (the request reaches them as computed task text, not from the user). Don't delegate submissions; run them in the main session after explicit user approval, or mark the flows pending.
- An isolated-world `fetch` override let real submissions through once. Insist on main-world injection + verification.
- Agents in one browser can close each other's tabs and mutate shared storage — separate groups, save/restore state.
- Agents produce some blank screenshots and occasionally mislabeled ones; you must view every image you cite.
- Agents may be generous or harsh on literal criteria; normalise statuses yourself against the verbatim text before writing.
- Give agents names of fields/selectors from the original evidence — it speeds them up and makes results comparable.
- Cross-browser or device agents: one per target, each with its exact session settings and measurement method. Include the print-control warning; see cross-browser.md.
- Give every agent a **send-button denylist** by visible label ("Email this proposal", "Request our price", the final quote submit, "Request the trial", "Get the PDF", "Book the call"). "Submit nothing" alone is too abstract when a page has a dozen buttons.
- When an agent's run dies partway, relaunch with a "done / still to do" list instead of the original brief, so the new agent doesn't repeat the work.
- Agents note their own unusable screenshots (keyboard covering the page, wrong scroll position, a leaking banner). Ask for an `unusable_screenshots` list in the JSON, and exclude those shots.
- Findings that agents report as new should be confirmed on a second target, or re-checked in the main session, before they go in the report. Otherwise label them "seen once".
