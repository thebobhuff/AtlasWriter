---
name: job-description-tailoring
description: 'Convert a job description into a concrete tailoring plan for resume, cover letter, and executive narrative by mapping role demands to proven evidence and highlighting unsupported gaps.'
argument-hint: 'job description, company page, or role target'
user-invocable: true
---

# Job Description Tailoring

Use this skill when the user provides a target role and needs a specific, defensible application package rather than a generic resume refresh.

## When To Use

- The user pastes a job description
- A resume version must be tailored for one company or one role family
- A cover letter must align to the same evidence as the resume
- The user wants to know what to emphasize, what to de-emphasize, and where proof is missing
- The user needs a strong attached cover letter that stays within one page

## Procedure

1. Extract the hiring brief: target title, reporting level, company stage, domain, mandate, hard skills, leadership expectations, regulatory terms, and likely success metrics.
2. Group requirements into categories such as strategy, AI, engineering execution, security and compliance, finance and operations, people leadership, and market or founder fit.
3. Map each requirement to verified user evidence. Mark each item `strong`, `partial`, or `missing`.
4. Choose the best resume angle for the role: enterprise transformation executive, regulated-industry AI operator, founder-operator, or another clearly named variant.
5. Rewrite the headline, summary, core competencies, and top experience bullets to mirror the role's language while staying truthful.
6. Decide which older experiences to compress and which recent or domain-relevant experiences to expand.
7. Draft the cover letter from the same evidence base so the narrative is consistent across artifacts.
8. End with gaps, assumptions, and clarification questions only when they materially affect fit.
9. Keep the cover letter to one page by using a compact header, a sharp opening, and only the top 2 to 4 proof points.

## Output Standard

Return:

- role snapshot
- evidence map by requirement
- recommended resume angle
- highest-priority rewrites
- gaps, risks, and follow-up questions
