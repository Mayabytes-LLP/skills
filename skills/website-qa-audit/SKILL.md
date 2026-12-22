---
name: website-qa-audit
description: Run evidence-based website audits (UX, CRO, functional QA, accessibility) and follow-up QA rounds that re-verify earlier findings on the live site against their acceptance criteria. The output is a client-ready, anonymous HTML/PDF report that matches the format of an earlier report. Use this skill whenever the user wants to audit a website, re-test or validate a previous audit or QA report, check fixes against acceptance criteria, cross-check a follow-up report against a ticket, brief or client comment, reformat a QA report to match an original, produce pass/fail findings with screenshots and reproduction steps, or re-check a site on other browsers and real phones (Firefox, Safari, iPhone, Android). When a BrowserStack MCP is connected the skill uses it by default for cross-browser and real-device testing. Use it even if they only say "validate this report", "re-test the fixes", "make it match the original", "test it on Safari and a real iPhone" or "QA the site".
---

# Website QA audit and follow-up re-verification

This skill turns a website audit or re-test into a report a client can trust. Every status is observed on the live site, judged against written acceptance criteria and backed by evidence. The report carries no trace of who made it, or where.

It works for any site, client, team or tracker. Nothing in it is tied to a particular product. Treat every name, URL and ticket in the user's materials as inputs, never as defaults.

## Modes

Decide which mode applies, from the user's materials:

- **Audit (first round).** There is a site and a brief, but no earlier findings. Produce findings with IDs, priorities and acceptance criteria. Read `references/report-format.md` § Audit report.
- **Follow-up (re-verification).** There is an earlier report with findings and acceptance criteria. Often there is also a client brief or ticket comment that defines the round, and sometimes a draft follow-up report to validate. Re-test every finding and produce a report in the original's format. Read `references/report-format.md` § Follow-up report.

If the user also hands you a draft report written by someone else, treat it as a set of claims to check. Do not copy it as truth.

## Workflow

### 1. Gather the inputs

- Read the original report as text (`pdftotext -layout`). Render a few pages to PNG (`pdftoppm -r 50`) so you can see its look: fonts, colours, running header and footer, card layout.
- Read the brief, ticket or comment. If it lives in a web app behind a login, open it with the browser tool. If a login is needed, hand off to the user. The brief defines what "done" means: which flows, targets and deliverables. Note anything it provides, such as test accounts, mailboxes or special links. Also note where it contradicts the draft report (for example, the draft says "not provided" but the ticket provides it).
- For each finding, extract **verbatim** into a table: ID, title, priority, effort, owner, page, issue, recommendation, expected, and **developer acceptance criteria**. Judge against this verbatim text, not against anyone's paraphrase. A small parser over the `pdftotext` output usually works; check that every ID has acceptance text.

### 2. Settle scope with the user before testing

Ask once, bundled, about anything that changes what you will do:

- **Live submissions.** These include forms, emails and test bookings. They are outward-facing and create records on the client's side. Ask explicitly, even when the brief asks for them.
- **Logins** to test mailboxes or admin panels. The user signs in themselves through a browser handoff, and you never type a password.
- **Test depth.** Ask whether to re-verify every finding or only the disputed ones.
- **Naming tools in the report.** Ask whether the report may name the accessibility engine (e.g. axe-core) or should say "automated accessibility ruleset". Ask also whether the device cloud may be named; it usually may.
- **Which locations may show.** US locations and time zones, a VPN exit country, or a zone set for a capture usually don't reveal the tester. Ask once, then don't spend effort redacting them.
- **Other browsers and real devices.** First check whether a BrowserStack MCP is connected (look for `mcp__browserstack__*` tools, or `searchTools "browserstack"`). **If it is connected, plan to use it: it is the preferred way to test on other browsers and real phones, and the default whenever the brief or original report mentions several browsers, platforms or devices**, even if the user did not say "BrowserStack". Propose the targets (for example Firefox on Windows, Safari on macOS, a current iPhone, a current Android phone), say that sessions use the user's paid minutes, and get approval for the number of sessions (one per target, plus possible restarts). If it is not connected, say so and ask whether the user will connect it or test those targets by hand. See `references/cross-browser.md`.
- **Out of scope for you.** Some testing may be done manually by the user (a later round, or targets BrowserStack cannot offer). Leave it out of the report or mark it pending, as the user says. Do not invent coverage. If the user said they would test other browsers by hand but BrowserStack is connected later in the session, ask once whether to run those targets now; if they agree, test them and update the report with the real results.

### 3. Test on the live site

Use the browser tool (for example the `browse` MCP) on the real site. Change nothing on the site.

When there are many findings, fan out to subagents, one per area (UX, CRO, functional QA, special links, and so on), with about 3–5 agents. `references/subagent-brief.md` has a prompt template and the lessons that matter. In short:

- **Each agent gets the verbatim acceptance criteria for its findings**, plus the previous report's claims for comparison.
- **Agents submit nothing.** A subagent's live submission is usually refused by the permission system because the request did not come from the user directly. Run approved submissions yourself in the main session, or mark them pending.
- **Isolate the agents.** They share one browser profile, so give each its own tab group and tell it to close only its own tabs. Agents that change stored state (carts, region, consent) must save it and restore it afterwards.
- **Use a structured return format:** one JSON object per finding, with status, measured actual result, viewport, screenshot paths and reproduction steps for fails.

In **audit mode**, first map the site: crawl the internal links, check their status codes and list the key pages. Then walk each commercially important journey the brief names, as a buyer would, following the real buttons up to the last safe step before anything is sent. Record findings as you go, each with ID, evidence, measurement and testable acceptance criteria. Keep the "what works well" observations too, because clients need both.

**Cross-browser and real devices (BrowserStack first).** When BrowserStack is connected and approved, run the targets in this step, not as an afterthought: start with the main-session pass on the primary browser, then one agent per target (references/cross-browser.md). Give every target the same finding matrix, and record, per target, which flows were only validated up to the send step and which were actually submitted. A flow submitted once on the main pass is not "run on every target"; say exactly what was done, and offer the user the choice of approving real submissions per target. Do not skip BrowserStack in favour of only emulating a phone viewport in the main browser: emulation cannot show Safari or real-device behaviour.

Techniques for measurement, overlap, accessibility, request interception, signed-link testing, time-zone-free recapture and screenshot redaction are in `references/testing-techniques.md`. For other browsers and real phones through a device cloud, read `references/cross-browser.md` first. It covers the agent-drivable mode, a smoke test, what cannot be measured there, and the print dialog that kills sessions. The most important one: **simulate request failures only with an interception installed in the page's own JavaScript context, and check that it is active before you click.** An interception installed from an isolated context silently fails, and the click then sends a real submission.

### 4. Verify before you write

- **Look at every screenshot you plan to use.** Montage them into contact sheets (`magick montage`) and open them. Captures under about 10 KB are usually blank. The image must show the defect the caption claims.
- **Re-check every status change from the previous round yourself** (PASS→FAIL, FAIL→PASS) in the main session before reporting it.
- **Read criteria literally and apply the same standard to every finding.** If a finding passes in substance but its criterion cannot pass as written, mark it PARTIAL and suggest a new wording. Do not quietly pass it.
- **Recompute totals** from the final statuses, and check every cross-reference (section numbers, N-xx IDs).
- **Check summary claims against coverage.** "Confirmed on every browser" or "a product page on every target" must be literally true. If a criterion could not be tested on some target (its width, a contrast ratio), word it as "where it could be tested, the result matched".
- **After any crop or recapture, re-read the caption.** A crop that cuts off the header cannot support a caption about the header.
- When the round is over, make sure no paid session is still running (for a device cloud, `get_plan` should show 0 running sessions).
- If an agent reports an accidental side effect, such as a real submission, it goes in the submission log with its true details, and you tell the user.

### 5. Build the report

Write self-contained HTML and print it to PDF with headless Chromium. `assets/report-template.html` has the CSS and skeleton. Adapt the colours and fonts to match the original, then run:

```bash
python3 <skill>/scripts/render_pdf.py report.html report.pdf --title "<Site> — Follow-up QA Report"
```

This prints the PDF and strips its metadata (Creator, Producer, Author, XMP). Embed screenshots as base64 JPEG, after `magick in.png -strip -resize '1400x1800>' -quality 80 out.jpg`.

Match the original: cover, contents, numbered sections, running header and footer, and the same field labels on each finding card. Keep bug fixes separate from new design suggestions, because clients usually ask for that separation.

### 6. Make it anonymous, then scan

The report describes the **site and the findings**, never the people or tools that produced it. Read `references/anonymity.md` and apply it while you write, not only at the end. Then run:

```bash
python3 <skill>/scripts/anon_scan.py report.html report.pdf --deny "<tester name>" "<agency>" "<ticket key>" ... --allow "<client domain>"
```

The scanner also OCRs every embedded screenshot (with `tesseract`); screenshots are where location leaks most often hide. Pass as `--deny` every name, handle, email, organisation, ticket key and tracker host you have seen in the user's materials or environment that is not the client's. Fix every hit, or confirm it is a false positive (for example a product name like "Windows Server"). Then re-render the PDF and scan again.

Practical notes:
- On a big report the scanner prints hundreds of lines. Redirect it to a file and filter out the categories you have confirmed (test-target browser names, the client's own addresses, disclosed test emails, US time zones if allowed), so the real leaks stand out.
- Add the site's own region and entity names to `--deny` (e.g. "Middle East", a local subsidiary). Then read each hit: a site that picked a region by default may have revealed where the tester was.
- OCR misses small header text. Look at a contact sheet of the top strip of every embedded image yourself.
- `render_pdf.py` may print "Object count … exceeds defined trailer size". That warning is harmless when the script ends with "metadata scrubbed".

### 7. Hand off

Tell the user, briefly:

- the file paths;
- the result counts;
- every status change from the previous report, and why;
- anything left out as unconfirmed;
- any side effects (submissions made, accidental or approved; paid device-cloud sessions used, and that none are still running);
- which targets were tested with BrowserStack and which, if any, were not covered;
- departures from the anonymity defaults that the user should confirm (verbatim criteria naming a tool, test-target browser names, locations left visible);
- open decisions, for example wording they may want to adjust before sending.

Close the browser tabs you opened.

## Status vocabulary

Use these statuses, defined once in the report and used consistently:

| Status | Meaning |
|---|---|
| PASS | Every acceptance criterion was observed to be met on the live site |
| FAIL | At least one criterion is not met. The card has reproduction steps and a screenshot |
| PARTIAL | Some criteria are met; at least one is not met as written, cannot be observed from outside, or needs a pending step. The card says which |
| DECLINED / PARKED | Client decision. The current state is recorded; not counted as fixed |
| PENDING | Not yet run; scheduled for a later round |
| BLOCKED | Could not be run, for a stated reason (use sparingly; prefer PENDING when the user chose to defer it) |

## Honesty rules

The client relies on the report to decide what to fix and what to pay for, so a wrong PASS costs more than an honest PARTIAL.

- Report only what was observed in this round. If it was not tested, say so; never fill the gap with an earlier report's claim.
- If the user's own materials contradict the draft report, the draft is wrong. Fix it, and tell the user what changed.
- Never claim coverage you do not have: browsers, devices, flows or emails.
- Quote measured numbers (px, ratios, counts, prices) exactly as measured, with the viewport.
