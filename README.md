# Mayabytes Agent Skills

Custom agent skills by Mayabytes LLP for website audits, project proposals and research.

| Skill | What it does |
|---|---|
| `website-qa-audit` | Evidence-based website audits (UX, CRO, functional QA, accessibility) and follow-up QA rounds, producing anonymous client-ready HTML/PDF reports |
| `project-proposal` | Client-ready, branded A4 PDF project proposals with scope, phased timeline (Gantt) and tech stack |
| `evidence-research` | Source-backed research, comparisons and fact-checks with confidence labels and self-contained HTML reports |

## Try it

| Skill | Example request |
|---|---|
| `website-qa-audit` | "Re-test the findings in this report on the live site" |
| `project-proposal` | "Turn this brief into a proposal with phases and a timeline" |
| `evidence-research` | "Compare these two hosting plans for our usage" or "Could this claim be true?" |

## Install

```bash
# all skills
npx skills add Mayabytes-LLP/skills

# a single skill
npx skills add Mayabytes-LLP/skills --skill website-qa-audit
npx skills add Mayabytes-LLP/skills --skill project-proposal
npx skills add Mayabytes-LLP/skills --skill evidence-research
```

Browse at https://skills.sh
