---
description: Build or revise Bob Huff's executive resume using stored context and optional role-specific tailoring.
name: Resume
argument-hint: target role, company, job description, or resume goal
agent: resume-orchestrator
tools:
  - search
  - edit
  - agent
  - fetch
---

# Resume

The resume objective is: ${input:brief:target role, company, job description, or resume goal}

Build or revise an executive resume package grounded in [../../ai_docs/resume/BOB_HUFF_RESUME_CONTEXT.md](../../ai_docs/resume/BOB_HUFF_RESUME_CONTEXT.md).

When a specific role or company is provided, also use and update [../../ai_docs/resume/TARGET_RESEARCH.md](../../ai_docs/resume/TARGET_RESEARCH.md).

Use the executive resume templates in ai_docs/templates/ to choose the best structure for the role family instead of defaulting to one generic format.

## Workflow

1. Read the stored Bob Huff resume context before drafting.
2. Decide whether the output should be a master executive resume or a tailored version for a specific role.
3. Select the best resume template for the role family and evidence profile.
4. Shape the executive narrative for C-level, AI, regulated-industry, or founder fit as appropriate.
5. Optimize the result for recruiter searchability and ATS parsing without inventing evidence.
6. When the work is target-specific, run recruiter and executive hiring-manager review loops with up to 5 refinement cycles or until both reviewers reach at least 95% confidence.
7. Call out the highest-value gaps that still need confirmation.

## Rules

- Ask a concise clarification question only if blocked by missing core evidence.
- Otherwise proceed with the best available interpretation and label assumptions.
- Do not invent titles, metrics, certifications, or company experience.
- If a job description is provided, mirror the target title and important language where defensible.
- Embellishment may improve wording and strategic emphasis, but unsupported claims are blockers.
- Default to two pages for senior executive resumes unless the evidence set is narrow enough to justify one page.

## Output

Return these sections in order:

- Recommended Positioning
- Resume Draft
- ATS Match Notes
- Review Confidence
- Open Gaps
