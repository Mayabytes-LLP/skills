# Proposal writing guide

Contents: Scope lines · Phases and durations · Timeline · Stack table · Assumptions and risks · Traps

## Scope lines
One row per deliverable: ref (S-01…), name, one-sentence description a client can verify, phase. Prefer "Contact form with validation, spam protection and email delivery to the client's address" to "Forms". Everything in the brief maps to a row or to the out-of-scope list.

## Phases and durations
Typical web/app sequence (adapt; drop what the project does not need):
1. Discovery & planning — requirements, sitemap/architecture, content inventory, plan sign-off
2. Design — wireframes, UI design, design system, client approval
3. Development — split into sprints or modules (core platform, features, integrations, CMS)
4. Content & integration — migration, third-party services, analytics
5. QA & hardening — functional, cross-browser/device, accessibility, performance, security checks, fixes (this is where the website-qa-audit approach fits)
6. Launch & handover — deployment, DNS/cutover, monitoring, documentation, training
7. Post-launch support (optional)

Each phase: objective, activities, deliverables, testable acceptance, client input needed, milestone. Include review/feedback time for the client explicitly; slipping approvals are the most common cause of delay.

Estimate in weeks with a short reason ("12 templates × ~2 days + review"). If unsure, give a range and the assumption that decides it. Add a contingency line (commonly 10–20%) as a stated assumption, not hidden padding.

## Timeline
Gantt from the phase table; milestones with the dependency that gates each (e.g. design sign-off). State the critical path in one sentence.

## Stack table
Layer · proposed · why (tied to a requirement from the brief) · alternative considered. Layers as relevant: frontend, backend/API, CMS, database, hosting/infra, CI/CD, auth, payments/email/analytics, testing/monitoring. Honour the client's existing stack unless there is a stated reason. Don't list a technology you can't justify; if the choice is open, say what decision is needed from the client.

## Assumptions and risks
Assumptions = things that, if false, change scope or dates. Dependencies = what the client must provide and by when. Risks = likelihood, impact, mitigation. Keep to those that apply to this project.

## Traps
- Scope that quietly grows in the phase text but not in the scope table
- Total duration that ignores overlaps or client review time
- "Modern, scalable, robust" filler with no requirement behind it
- Invented prices, rates, versions or client facts
- Sections left with `{{placeholders}}` or generic text copied from the template
