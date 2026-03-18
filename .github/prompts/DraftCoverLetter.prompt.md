---
description: Draft an executive cover letter or direct outreach note for Bob Huff using the stored resume context and optional job description.
name: DraftCoverLetter
argument-hint: job description, company, target role, or outreach goal
agent: executive-cover-letter-writer
tools:
  - search
  - edit
  - fetch
---

# Draft Cover Letter

The target role or outreach brief is: ${input:brief:job description, company, target role, or outreach goal}

Draft a concise executive cover letter or direct outreach note grounded in [../../ai_docs/resume/BOB_HUFF_RESUME_CONTEXT.md](../../ai_docs/resume/BOB_HUFF_RESUME_CONTEXT.md).

Use ai_docs/templates/COVER_LETTER.template.md as the default structure for attached cover-letter output.

## Workflow

1. Read the stored profile and role context.
2. Choose the strongest executive angle for this opportunity.
3. Write a concise letter that ties Bob Huff's background to the company's likely mandate.
4. Keep the tone direct, senior, and evidence-backed.
5. Keep the document within one page using a compact header and only the highest-value proof points.

## Rules

- Use only verified or user-provided evidence.
- Keep the letter concise and specific.
- Favor 2 to 4 concrete proof points over a full chronology.
- Cover letters used as attached documents must fit on one page.
- Use a compact one-line or two-line header instead of a tall stacked contact block.
- Omit the street address unless the target specifically requires it.

## Output

Return these sections in order:

- Recommended Angle
- Cover Letter Draft
- Evidence Gaps
