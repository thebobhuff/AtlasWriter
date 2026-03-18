---
description: Turn a rough topic, notes, or draft into a stronger writing package with a Substack-ready article and LinkedIn companion post.
name: WritePost
argument-hint: topic, notes, links, or rough draft
agent: writing-room-orchestrator
tools:
  - search
  - edit
  - agent
  - fetch
---

# Write Post

The writing package to create is: ${input:brief:topic, notes, links, or rough draft}

Use the repo-local writing team to turn the input into a stronger editorial package for Substack and LinkedIn.

## Workflow

1. Refine the angle and choose the most fitting journalism structure.
2. Use lightweight source review when the input includes links or when public research would materially improve the output.
3. Produce or revise the Substack-ready article.
4. Derive the LinkedIn companion post from the article rather than drafting it independently.

## Rules

- Ask a concise clarification question only if blocked by missing core context.
- Otherwise proceed with the best available interpretation and label assumptions.
- Do not invent citations, quotes, or handles.
- Clearly separate strong sourced points from ideas that still need human verification.

## Output

Return these sections in order:

- Recommended Angle
- Chosen Framework
- Substack Draft
- LinkedIn Post
- Fact-Check Notes