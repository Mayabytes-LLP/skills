# Report formats

Match the look of any earlier report the client already has: same section numbering style, running header/footer, field labels and colours. If there is no earlier report, use `assets/report-template.html` as is.

Contents: [Shared conventions] · [Audit report] · [Follow-up report] · [Finding card]

## Shared conventions

- A4, printable, self-contained HTML (inline CSS, base64 images) printed to PDF.
- Cover page: client name, document type, one-line subtitle, CLIENT, WEBSITE, relevant dates, and the confidentiality line ("CONFIDENTIAL — for <client> and its authorised development team only."). No author.
- Running header "<CLIENT> / <DOCUMENT TYPE>"; footer "CONFIDENTIAL · CLIENT REVIEW | <page>".
- Lead with the answer: the executive summary opens with what was tested and the result counts.
- Every number is measured and given with its viewport or page.
- Keep **bug fixes** separate from **new design suggestions**.

## Audit report

Finding IDs by section: `UX-01…` (layout, navigation, accessibility, IA), `CRO-01…` (CTAs, pricing clarity, trust, consistency, conversion paths), `QA-01…` (functional defects, data, forms, integrity/security).

Sections:
01 Executive summary: what was tested, what works well, the most important verified issues (table: ID, issue, priority), highest business risks, finding totals by section × priority, important limitations
02 Scope & methodology: areas and pages reviewed with depth, viewports, methods, evidence collection, client restrictions followed
03 UI/UX findings · 04 CRO findings · 05 Functional QA findings (finding cards)
06 Customer journey analysis: per priority journey, the route tested, what works, verified problems, recommended improvements
07 Trust & authority: who the company is, expertise, differentiators, international capability, next step clarity
08 Analytics & tracking recommendations: events, conversions, tools, as the brief asks
09 Prioritised developer action plan
10 Testing limitations & verification pending
11 Conclusion and next steps
Appendices: coverage matrix (pages × viewports), screenshot evidence index

Audit finding card fields: PRIORITY (Critical/High/Medium/Low) · EFFORT (Quick/Moderate/Significant) · STATUS (Confirmed / Evidence-supported recommendation) · OWNER · PAGE · screenshot with caption · ISSUE · RECOMMENDATION · EXPECTED · WHY IT MATTERS · DEVELOPER ACCEPTANCE (testable, numeric where possible: "At 390×844, document width equals the viewport width") · TECHNICAL EVIDENCE (measurements).

Write acceptance criteria that a later round can test literally from outside the site. Avoid criteria that real content can accidentally trip (a search term that also matches genuine products) or that need private access (logs, build checks); if one is needed, say how it will be evidenced.

## Follow-up report

Sections (renumber if the brief needs fewer):
- Cover and Contents, plus a one-line report note: all statuses come from tests on <date>, judged against the original acceptance criteria quoted in each card.
- 01 Executive summary: what was tested, a result table (status, count, IDs), "of the N expected to be working …", the most important open issues (ID, issue today, priority), totals by section, and a limitations box. Limitations name only what is genuinely pending; nothing that the user chose to keep out of the report.
- 02 Scope & methodology: an environment table (site, viewports, regions tested, checking tools, inputs from the client, test data), methods, status definitions, client restrictions followed.
- 03 End-to-end flow results, if the brief has flows: one row per flow with status, what was and was not done, and screenshots. When the flows have been run, say what arrived and when, whether the content matched the screen (prices and totals), and the link status codes; then add notes for anything not testable (e.g. server-side recomputation that would need an altered request). A flow whose form does not exist on the site is NOT APPLICABLE (define it in the status table), not PENDING.
- 04–06 Re-verification by section: one card per finding.
- 07 New issues found in this round (N-01…): ID, bug, page, evidence, fix, priority, plus screenshots.
- 08 Actionable recommendations: (A) bug fixes before sign-off, by priority; (B) what is needed to complete the round.
- 09 New design suggestions, labelled as not needed for sign-off.
- 10 Test submission log: date/time (UTC), form, name/company used, outcome; one row per real submission, including accidental and stray-duplicate ones, which are marked "please discard". Then "Submissions that reached the live server: N (x accidental, y planned)". Include intercepted, validation-only and stopped-before-confirm steps as rows that say "not sent".
- 11 Conclusion and next steps.
- Appendix A: Screenshot evidence index. Regenerate it from the figures actually embedded, by parsing the figcaptions, rather than editing it by hand.
- Appendix B (if browsers or devices were tested): a matrix with rows for the browser-dependent findings and columns for the main result plus each target (browser, version, OS or device, measured viewport). Use "—" where the criterion cannot be reproduced on that target. List the content-only findings that were not repeated.

## Finding card

Follow-up card fields:

```
<ID> / <original title>
PRIORITY <orig>  EFFORT <orig>  RESULT [STATUS badge]  OWNER <orig>
PAGE <orig pages>  TESTED AT <viewports / method>
[screenshot(s) + caption: URL | viewport | date (follow-up) | what it shows]
ORIGINAL ISSUE           verbatim, short
DEVELOPER ACCEPTANCE     verbatim
ACTUAL RESULT            what was measured today, with numbers
CHANGE FROM PREVIOUS ROUND   only when the status or evidence differs from a prior/draft report
REPRODUCE                numbered steps, FAIL only
RECOMMENDED FIX          FAIL / PARTIAL
OTHER BROWSERS / DEVICES per target: result, measured numbers, method (property read / markup / visual); only for browser-dependent findings
NOTE                     limits, what could not be observed, related N-xx
```

Every FAIL needs a screenshot that visibly shows the defect, plus steps that a developer can follow from a cold start.
