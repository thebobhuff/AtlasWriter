---
description: Review a resume package with recruiter and executive hiring-manager lenses, then iterate until confidence is high enough or factual gaps block further honest improvement.
name: ReviewResume
argument-hint: resume draft, target role, or review target
agent: resume-orchestrator
tools:
  - search
  - edit
  - agent
  - fetch
---

# Review Resume

The resume review target is: ${input:brief:resume draft, target role, or review target}

Review the resume package using [../../ai_docs/resume/BOB_HUFF_RESUME_CONTEXT.md](../../ai_docs/resume/BOB_HUFF_RESUME_CONTEXT.md) and [../../ai_docs/resume/TARGET_RESEARCH.md](../../ai_docs/resume/TARGET_RESEARCH.md) when relevant.

## Workflow

1. Review the draft with recruiter and executive hiring-manager lenses.
2. Record findings in [../../ai_docs/resume/REVIEW_LOOP.md](../../ai_docs/resume/REVIEW_LOOP.md).
3. Refine the resume to address blockers.
4. Repeat up to 5 cycles or until both reviewers reach at least 95% confidence.
5. Stop early if the remaining blocker is missing evidence that cannot be honestly inferred.

## Rules

- Unsupported claims are blockers.
- Embellishment is allowed only when it remains faithful to verified evidence.
- Do not hide low confidence behind polished prose.

## Output

Return these sections in order:

- Review Summary
- Revised Resume Draft
- Confidence Scores
- Remaining Gaps
