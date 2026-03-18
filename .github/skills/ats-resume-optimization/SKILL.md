---
name: ats-resume-optimization
description: 'Optimize resumes for applicant tracking systems by extracting exact keywords, mirroring job-language safely, preserving parser-friendly structure, and flagging evidence gaps before tailoring.'
argument-hint: 'resume draft, target role, or job description'
user-invocable: true
---

# ATS Resume Optimization

Use this skill when resume output must survive applicant tracking systems before a recruiter or executive sees it.

## When To Use

- Tailoring a resume to a pasted job description
- Revising a headline, summary, skills section, or experience bullets for ATS matching
- Checking whether a resume version is likely to rank for a target title, compliance term, or hard-skill cluster
- Producing an ATS gap report before the user applies

## Procedure

1. Extract the exact target title, must-have skills, certifications, domain terms, compliance terms, and repeated phrases from the job description.
2. Prioritize keywords in this order unless the posting clearly suggests otherwise: hard skills, domain or regulatory terms, target title, certifications, soft-skill signals, then supporting keywords.
3. Mirror the posting's wording exactly where the user has real evidence. Do not paraphrase away high-value terms and do not invent experience.
4. Use both acronym and expanded forms when they materially help discoverability, for example `AI` and `Artificial Intelligence`, `HIPAA` and `Health Insurance Portability and Accountability Act`, `PCI DSS` and `Payment Card Industry Data Security Standard`.
5. Push the highest-value terms into the headline, executive summary, core competencies, and the first bullets of the most relevant roles.
6. Keep formatting parser-safe: one column, standard section headings, no tables, no text boxes, no icons, no graphics, and no header or footer dependence for critical content.
7. Flag missing evidence separately from missing keywords so the user can decide whether to add proof, remove the term, or accept the gap.
8. Return a concise coverage view: matched terms, missing terms, risky claims, and the highest-impact rewrites.

## Output Standard

Return:

- target title and keyword cluster
- highest-value matched keywords
- missing or weakly supported keywords
- recommended headline, summary, and bullet rewrites
- formatting or parser risks
