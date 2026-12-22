# Subagent briefs

A subagent sees only what you send it. State today's date, the constraints and the return format every time. Do not send private names, emails or client details that the searches do not need.

Split the question into angles that do not overlap and together cover it: for example pricing, features, integrations and user complaints, or one angle per option or region. Run them in parallel.

## Angle researcher (one per angle)

> Today is <date>. Research this angle only: <angle>. Constraints: <constraints>.
> Open every page you cite; never cite a search snippet or memory. Prefer primary sources. If a site blocks you, say so and use another source.
> Use about 10 search and fetch calls, 15 at most. Stop earlier if the questions are answered or nothing new turns up.
> For each question return:
> - Takeaway: one or two sentences
> - Findings: claim | URL | published or updated date | exact quote | primary/secondary/vendor
> - Inferences: what you concluded that no source states
> - Gaps: what you could not find, and why

## Refuter (for high-stakes claims)

Give it the claim, **not** your conclusion or preferred option.

> Today is <date>. Try to prove this claim wrong: "<one atomic claim>".
> Look for newer changes, exceptions, regional or plan limits, and contradicting primary sources. Open every page you cite.
> Return: verdict (refuted / supported / not found), URL, date, exact quote, and any qualification the claim needs.

## Merging

Subagent output is a set of claims, not verified fact. Open the sources behind anything decision-critical yourself before it goes into the report.
