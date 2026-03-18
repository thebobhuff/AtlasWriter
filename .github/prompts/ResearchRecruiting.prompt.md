---
description: Research hiring signals, recruiter language, and platform-style optimization patterns for a target role, company, or executive job-search lane.
name: ResearchRecruiting
argument-hint: target role, company, industry, or recruiting question
agent: recruiting-researcher
tools:
  - search
  - edit
  - fetch
---

# Research Recruiting

The recruiting research target is: ${input:brief:target role, company, industry, or recruiting question}

Research what matters for this application path and summarize the findings in a way that can immediately improve resume and cover-letter quality.

## Workflow

1. Identify the likely hiring context, company stage, and evaluation criteria.
2. Extract the most important role-language, domain terms, and executive signals.
3. Write durable target-specific findings to [../../ai_docs/resume/TARGET_RESEARCH.md](../../ai_docs/resume/TARGET_RESEARCH.md) when the input is specific enough.
4. Apply relevant patterns from modern recruiting and AI resume platforms.
5. Return practical guidance the user can act on in the next application iteration.

## Rules

- Favor actionable hiring signals over generic advice.
- Label inferred guidance when company-specific evidence is thin.
- Keep the output useful for immediate resume tailoring.

## Output

Return these sections in order:

- Hiring Signals
- Likely Search Terms
- Tailoring Guidance
- Resume Context Updates
- Open Questions
