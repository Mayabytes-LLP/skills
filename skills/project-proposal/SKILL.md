---
name: project-proposal
description: Write a formal, client-ready project proposal as a branded A4 PDF covering the complete scope of work, estimated timeline broken into development phases (with a Gantt chart and milestones), and the proposed technology stack. Reuses the visual template of the website-qa-audit reports (cover, running header/footer, navy/blue tables and cards). Use this skill whenever the user wants a proposal, statement of work, SOW, scope document, project plan, quote-ready estimate, "scope, timelines and tech stack" document, or says things like "we now need to prepare a proposal for the project", "draft the proposal for the client", "break the work into phases", "turn this brief into a proposal PDF" — even if they never say "PDF" or "template".
---

# Project proposal (PDF)

Turns a client brief into a proposal the client can approve: what will be built (scope), in what order and how long (phases and timeline), and with what (technology stack). The look matches the website-qa-audit reports so a client who has seen the QA report sees a consistent document set.

A proposal is judged on whether the client can say yes and later hold you to it. So every scope line must be checkable, every duration must come from a stated assumption, and nothing that was not in the brief may appear as fact.

## Inputs

Gather from the user's message, attached brief, earlier report, or ticket. Read files they name; don't go hunting. If the brief is missing something that changes the answer, ask once, bundled (not one question at a time):

- Client name, project name, what the site/app must do, target users
- Known requirements: features, integrations, content volume, languages, compliance, deadline
- Existing stack or constraints (CMS, hosting, brand rules, client preferences)
- Team size/shape available (only to size phases; do not print rates)
- Whether fees should appear. **Default: omit section 08 Investment and any hourly rate or labour cost.** Include only figures the user provides, and say they are the user's figures.
- Whether a "prepared by" line is wanted. Default: none (the QA template carries no author). Add it only if the user supplies the company name.

If the user cannot answer, proceed with clearly labelled assumptions rather than stalling. An estimate built on stated assumptions is useful; a silent guess is not.

## Workflow

1. **Read `references/proposal-guide.md`** for how to size phases, write scope lines and justify a stack.
2. **Draft the content** as an outline first (phases, durations, stack table). Check it for the traps in the guide before writing HTML.
3. **Fill `assets/proposal-template.html`**: copy it to `<client-slug>-project-proposal.html`, replace every `{{…}}`, duplicate or delete blocks. Keep the CSS, cover, running header/footer. Delete section 08 if no fees were supplied and renumber Contents and headings.
4. **Gantt**: set `--w` to total weeks; each bar's `--s` is the start week (0-based) and `--d` its duration. Phases may overlap only if the work genuinely can.
5. **Render**: `python3 scripts/render_pdf.py <file>.html <file>.pdf --title "<Client> — Project Proposal"` (needs Chromium or Brave on PATH and `pypdf` to strip author/tool metadata).
6. **Check the PDF**: `pdftoppm -r 50 -png <file>.pdf /tmp/prop` and look at every page. Check no table or card splits badly, Gantt bars line up with the phase table, the Contents list matches the headings, and no `{{` remains (`pdftotext <file>.pdf - | grep '{{'`).
7. **Consistency pass**: total weeks = sum of sequential phases (minus overlaps); every in-scope item maps to a phase; every phase deliverable appears in scope; every stack choice ties to a requirement; the executive-summary numbers equal the body.
8. Tell the user the file path, the assumptions that drive the timeline most, and anything you could not fill from the brief.

## Rules that keep the document trustworthy

- Lead with the answer: the executive summary states what, how long, which stack, how many phases.
- Durations are estimates. Show them as ranges or with the assumption beside them; never imply precision the brief does not support. Label anything inferred rather than given.
- Separate in-scope, out-of-scope and optional. The out-of-scope list is what prevents later disputes; always write one.
- Name technology versions only if you verified them; otherwise name the product and omit the version.
- No AI/tool provenance in the document or PDF metadata; the renderer blanks metadata except Title.
- Times as plain calendar dates or UTC; no personal contact details unless the user provides them for the document.
