---
description: Create a Substack publication package with a 5-7 minute article, a 3-sentence LinkedIn post, and a Nano Banana image prompt.
name: substack
argument-hint: topic, notes, links, draft, or article idea
agent: writing-room-orchestrator
tools:
  - search
  - edit
  - agent
  - fetch
---

# Substack

The publication package to create is: ${input:brief:topic, notes, links, draft, or article idea}

Create a Substack-ready package optimized for publishing speed and reuse across channels.

## Workflow

1. Refine the angle and choose the best writing framework for the topic.
2. Use lightweight source review when the input includes links or when public verification would materially improve the draft.
3. Write a 5-7 minute Substack article, targeting roughly 900-1400 words unless the user explicitly asks for a different length.
4. Derive the companion LinkedIn or social post from the article, keeping it to exactly 3 sentences and ending with the exact placeholder "[LINK]".
5. Produce a Nano Banana hero-image package that uses the author's headshot as the identity reference and places them in a context-specific scene drawn from the article.

## Rules

- Use the persona and weekly cadence in [../../VOICE.md](../../VOICE.md).
- Name the writing framework explicitly and make the article structure visible in the draft.
- Keep the article sharp, opinionated, and practical rather than padded.
- Do not invent citations, quotes, or social handles.
- If no headshot is available, do not block; return the image prompt with the exact placeholder "[HEADSHOT_IMAGE]" where the reference image should be supplied.
- The image package must describe scene, wardrobe, mood, composition, and props that match the article's context.

## Output

Return these sections in order:

- Recommended Angle
- Chosen Framework
- Substack Draft
- LinkedIn Post
- Nano Banana Image Package
- Fact-Check Notes