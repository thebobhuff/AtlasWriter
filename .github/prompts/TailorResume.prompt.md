---
description: Tailor Bob Huff's resume to a specific job description for ATS coverage and executive-reader clarity.
name: TailorResume
argument-hint: paste the full job description or company role brief
agent: resume-orchestrator
tools:
  - search
  - edit
  - agent
  - fetch
---

# Tailor Resume

The target job description is: ${input:job:paste the full job description or company role brief}

Use [../../ai_docs/resume/BOB_HUFF_RESUME_CONTEXT.md](../../ai_docs/resume/BOB_HUFF_RESUME_CONTEXT.md) as the evidence base and produce a role-specific resume version.

Use and update [../../ai_docs/resume/TARGET_RESEARCH.md](../../ai_docs/resume/TARGET_RESEARCH.md) as the durable research ledger for this target.

## Workflow

1. Extract the hiring mandate, target title, repeated competencies, and likely recruiter search terms.
2. Record reusable company and role findings in [../../ai_docs/resume/TARGET_RESEARCH.md](../../ai_docs/resume/TARGET_RESEARCH.md).
3. Map those signals to Bob Huff's verified evidence.
4. Rewrite the headline, summary, competencies, and highest-value bullets for this exact role.
5. Check ATS-safe structure and keyword coverage.
6. Run recruiter and executive hiring-manager review loops with up to 5 refinement cycles or until both reviewers reach at least 95% confidence.
7. Surface missing evidence and risky claims separately.

## Rules

- Do not optimize by fabricating experience.
- Prefer exact job-title alignment when the user is a defensible match.
- Preserve executive readability; do not turn the document into keyword soup.
- Embellishment may improve framing and emphasis, but unsupported claims are blockers.

## Output

Return these sections in order:

- Target Role Snapshot
- Tailored Resume Draft
- Keyword Coverage
- Review Confidence
- Missing Evidence
