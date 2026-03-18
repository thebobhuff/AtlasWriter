---
name: resume-review-loop-rubric
description: 'Run a consistent recruiter and executive hiring-manager review loop for resumes, score confidence, classify blockers, and drive refinement until the package is interview-ready without fabricating evidence.'
argument-hint: 'resume draft, target role, or review scope'
user-invocable: true
---

# Resume Review Loop Rubric

Use this skill when drafting, reviewing, scoring, or revising a resume package.

## When To Use

- Reviewing a newly drafted resume
- Running recruiter and executive hiring-manager critique loops
- Deciding whether a resume is ready to send
- Updating durable resume review notes and cycle state

## Review Dimensions

- target-title alignment
- recruiter searchability and ATS discoverability
- strategic and executive credibility
- business-outcome emphasis
- evidence strength and factual integrity
- role and company mandate fit
- clarity, brevity, and readability
- interview likelihood

## Confidence Rubric

- 0.00-0.49: weak fit, structurally misleading, or materially under-evidenced
- 0.50-0.79: directionally relevant but still unlikely to convert into interviews
- 0.80-0.94: strong draft with important gaps or weak claims still reducing confidence
- 0.95-1.00: both reviewers would likely interview or strongly consider hiring, with no blocking factual issues

## Procedure

1. Read the current resume draft, [../../../ai_docs/resume/BOB_HUFF_RESUME_CONTEXT.md](../../../ai_docs/resume/BOB_HUFF_RESUME_CONTEXT.md), and [../../../ai_docs/resume/TARGET_RESEARCH.md](../../../ai_docs/resume/TARGET_RESEARCH.md) when relevant.
2. Review the draft from two perspectives: recruiter screen and executive hiring-manager screen.
3. Score confidence separately for each reviewer.
4. Classify findings into blocking factual issues, blocking fit issues, non-blocking improvements, and optional polish.
5. Route the draft back for revision when either reviewer is below 0.95 confidence and the loop has not hit the cycle limit.
6. Continue for up to 5 cycles, always prioritizing blockers over cosmetic edits.
7. Stop early if the remaining gap is missing evidence the user must provide rather than something the workflow can fix honestly.

## Pass Criteria

- recruiter confidence is at least 0.95
- executive hiring-manager confidence is at least 0.95
- no blocking factual issues remain
- no unsupported achievements, titles, metrics, certifications, or company claims remain
- remaining suggestions are optional polish, not substantive repairs

## Factuality Rules

- Embellishment may improve wording, emphasis, sequencing, or strategic framing.
- Embellishment must not create new facts, metrics, credentials, titles, scope, or outcomes.
- Unsupported claims are blockers, not stylistic suggestions.
