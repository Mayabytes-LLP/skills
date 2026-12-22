---
name: evidence-research
description: >-
  Research a question and deliver an answer someone can trust, with every claim traceable to an opened source and uncertainty shown.
  Use for comparing tools, vendors, platforms or plans ("X vs Y", "is there a better deal", "should I get the monthly plan or just top up"),
  fact-checking a claim, post or pitch ("could this be true?"), checking limits, pricing, policies or compatibility, feasibility and
  migration options, market or competitor research, cost models, and continuing earlier research. Use it even when the user never says
  "research" but will make a decision or spend money based on the answer. For client proposals use project-proposal and for website
  audits use website-qa-audit, if installed.
---

# Evidence research

The result is judged on trustworthiness: every claim traceable, uncertainty visible, and an answer to the decision the person is actually making.

If the project has its own instructions (`AGENTS.md`, `CLAUDE.md`), they take precedence over this skill.

## Pick the mode

| Mode | When | Effort | Output |
|---|---|---|---|
| **Lookup** | One fact, limit or behaviour | A few searches, open the source | Chat answer: verdict, confidence, link, date |
| **Fact-check** | A post, pitch or claim | One check per atomic claim | Overall answer first, then a verdict table |
| **Compare** | Choosing between options | 2-4 angles, about 10 sources each | Notes + report |
| **Deep** | Open-ended or high-stakes | 5+ angles, one subagent each | Notes + report |

Do not turn a simple question into a project. A lookup needs no notes file.

## Before searching

- **Ask 2-3 questions** only when the answer would change them: budget, region, team size, existing stack, timeline, the decision to be made. Bundle them.
- **Find out what they already use** and what they have ruled out. A recommendation that ignores the current setup is useless.
- **Price in the vendor's billing unit.** Total accounts are not monthly active users; a seat is not a user. Ask which you have, or show the range.
- **Ask for real data** when the question is about money or capacity: a usage export, invoice or current plan. Compute from it. Real usage often reverses a list-price conclusion.
- Treat numbers given in passing ("say 3k users") as examples unless confirmed. Show how the answer moves across a range.
- **Read only** files created in this session or named by the user. Old research in a shared folder is unrelated context that contaminates the answer. If unsure, ask.

## Workflow

1. **Plan.** For Compare and Deep, write `<topic>-notes.md` from `references/notes-template.md`: refined question, sub-questions, search angles, and what would change the answer.
2. **Search broad, then narrow.** Start with short queries of a few words, and reword rather than repeat one. Always include one skeptical angle: failures, complaints, cancellation and refund terms, "problems with X", alternatives. Use a library-docs tool (such as `ctx7`) for vendor docs if one is available.
3. **Open every page you cite.** Never cite from a search snippet or memory. Check the page supports that specific claim. If a site blocks you (403, 429, captcha, paywall), do not work around the block; use another source and list it as blocked.
4. **Gap-fill.** List what is unanswered or single-sourced and search for exactly that. Stop when the questions are answered or searches stop turning up anything new; report the rest as open. In Deep mode, allow one follow-up round of subagents, then write.
5. **Verify** every decision-critical number, price, date, version, limit and recommendation against a second independent source, ideally primary. Copies of one origin count once. For high stakes, have a separate subagent try to refute it (`references/subagent-briefs.md`).
6. **Answer** in the shape of the mode, then run the pre-delivery check.

## Fact-checking a claim or pitch

Split it into atomic claims and give each a verdict: **true**, **misleading**, **false** or **unverifiable**, with the source. Persuasive posts often wrap true news around unsupported numbers, so a true detail proves nothing about the pitch. Check who benefits: a course, funnel, affiliate link or product. Redo any income or savings arithmetic from the stated inputs. If you only have a paraphrase of the post, say so and ask for the original.

## Source rules

- Prefer primary sources: official docs, pricing pages, specs, changelogs, papers, datasets, filings. Use blogs and forums to locate primaries, or label them as secondary. User complaints are evidence that complaints exist, not of how common the problem is.
- Vendor pages are fine for the vendor's own prices and features, not for neutral comparisons. Label vendor benchmarks and preprints as claims.
- Watch for speculation dressed as fact ("could", "is set to") and unnamed sources ("experts say").
- Distrust content farms, affiliate listicles and undated posts. Search rank is not authority.
- Record each source's published or updated date and your access date. Flag anything older than 12 months or undated. Take today's date from the session.
- When citing source code, pin the link to a commit and name the version.
- Ask before running a downloaded package or tool to test a behaviour claim.
- Quote figures with the source's own wording and units. Do not round into a number the source never stated.
- For offers and plans, read the fine print: expiry, rollover, what the discount excludes, renewal, cancellation, and whether it applies to API use or only the web app. State any deadline with its time zone.

## Saying what you know

- Every factual claim carries an inline citation. Never invent or reconstruct a URL, author, quote or statistic.
- Keep **sourced fact**, **inference** and **assumption** visibly separate.
- Confidence per key finding: **High** = 2+ independent primary sources agree; **Medium** = one primary or several secondary; **Low** = one secondary, inference, or conflicting sources. For software behaviour, the vendor's docs and source code share an origin (Medium); add a reproduced run or an independent report to reach High.
- When sources conflict, show both with dates.
- Report what the evidence shows, even against the user's preference or premise. State the strongest case against your recommendation.
- When the user doubts a finding ("check again", "are you sure?"), reopen the sources and look for new ones. Then confirm or correct it from the evidence, not from the pushback.
- Report failed searches and skipped checks. "I could not verify this" is an acceptable result.
- Give an explicit verdict on the option the user already has ("keep it", "switch", "keep for A, move B"), not only a new winner.

## Deliverable

Lead with the answer and its confidence, so a reader can stop after the first paragraph. Make section headings state the finding ("Monthly plan saves little at this usage"), not the topic ("Pricing"). Order: context and constraints, method and sources, findings with confidence, pros and cons, cost model if relevant, recommendation tied to the user's constraints, caveats and open questions, source list. Keep it as short as the content allows.

- **Continuing earlier research:** when the user names it, build on it but recheck anything that can go stale. Write new files with a suffix that says what changed; do not overwrite the earlier report. New findings win, and the new report stands on its own.
- **What gets a file:** Lookup is chat only. Fact-check is chat by default; write notes and HTML when there are many claims, it will be shared, or the project asks for a report. Compare and Deep get notes and HTML.
- Working notes in Markdown. Final report as one **self-contained HTML** file from `assets/report-template.html`, unless the user wants Markdown or chat only. Structured data as CSV. Kebab-case names prefixed by topic.
- Cost models separate platform fees from one-time integration effort, and list, discounted and hidden costs. Express running costs in the user's units (per month at N users). Leave out hourly rates and labour costs unless asked; if included, label them unsourced estimates.
- If requirements are too unclear to conclude, give the list of questions to put to whoever can answer them.

## When the document goes to a client or third party

- Remove internal material: version history, "changes since last draft", internal decisions and risk flags, tool or model choices still being tested, and anything about how the document was produced.
- When asked to edit, change exactly what was asked. Removing prices does not mean removing hours.
- If they need DOCX, do not assume an HTML-to-DOCX conversion will keep the layout. Render and look at it before handing it over, or build the DOCX natively.

## Pre-delivery check

1. Every number in the summary matches its cited source and the body.
2. Run `python3 scripts/check_report.py <report.html|.md>` (path relative to this skill). Open anything it reports as blocked; fix dead links, leftover placeholders and external assets.
3. Each link supports the claim it sits next to (the script only checks that URLs resolve).

For a chat-only answer, skip the script and do 1, 3 and 4.
4. Gaps, conflicts and unverified items are listed.
