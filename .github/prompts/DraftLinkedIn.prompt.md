---
description: Turn an article, outline, or draft into a LinkedIn companion post with safe mention and hashtag suggestions.
name: DraftLinkedIn
argument-hint: article, outline, or working draft to adapt
agent: linkedin-adapter
tools:
  - search
  - edit
---

# Draft LinkedIn

The material to adapt is: ${input:brief:article, outline, or working draft}

Create a LinkedIn-ready companion post that preserves the core argument of the source material and suggests relevant hashtags and only safe-to-verify mentions.

## Output

- Recommended LinkedIn Post
- Alternate Short Version
- Suggested Hashtags
- Mention Verification Notes