# Codebase Context

## Initiative
- Name: SubstackWriting
- Research focus: Understand the workflow, users, constraints, and opportunities for a project that helps write and post long-form content to Substack and LinkedIn.

## Current Workspace Summary
- AtlasEngine initiative workspace is being used for discovery only.
- The workspace contains workflow docs, prompts, agents, skills, and templates, not an application implementation.
- No frontend, backend, API, database schema, or publishing integration code exists yet for this initiative.
- No established CSS, Tailwind, theme, or design-token source exists for this initiative in the current workspace.
- The intended product direction is now a personal writing workflow system rather than a team or SaaS product.
- The immediate problem is replacing a broken Gemini-assisted workflow for idea iteration and drafting.
- The core workflow target is a polished draft output rather than a lightweight ideation assistant.
- Draft generation should use multiple journalism frameworks and select among them based on the story shape.
- Channel-specific outputs are required: Substack-friendly article formatting and a LinkedIn social post with mentions and hashtags.
- Version one is generation-only with manual review; direct posting is a future phase.
- Current success direction is qualitative: stronger ideation and stronger draft quality.

## Relevant Files Or Areas
| File Or Area | Why It Matters | Notes |
| --- | --- | --- |
| ai_docs/WORKFLOW.md | Defines phase boundaries, stop-gates, and expected artifacts. | Authoritative workflow guide for this repository. |
| ai_docs/ideas/substack-writing/ | Stores the durable initiative artifacts for this workstream. | Created during bootstrap. |
| .github/prompts/ | Contains the workflow prompts that drive discovery and planning. | `/Idea` is the next required prompt. |

## Dependencies And Touchpoints
- Potential future touchpoints include Substack publishing workflows, LinkedIn posting workflows, AI-assisted writing tooling, and any research or content management services.
- Likely internal workflow touchpoints include idea capture, research aggregation, citation management, draft composition, and channel-specific publishing support.
- The intended product scope currently spans the full personal content workflow rather than a single isolated feature.
- The strongest near-term workflow touchpoint is AI-assisted idea iteration and draft generation.
- The draft generation system will likely need explicit editorial frameworks rather than freeform text generation.
- The publishing boundary is still open, which affects whether the system needs direct platform integrations in the first version.
- LinkedIn output will likely require platform-aware formatting guidance for mentions and hashtags even if direct posting is deferred.
- Version-one integrations can stay light because direct posting is out of scope for the first release.

## Constraints
- Do not start discovery inside bootstrap.
- Preserve this repo's documentation-first operating model.
- Treat this initiative as greenfield until a target implementation repository and stack are chosen.

## Risks And Unknowns
- The primary user is now clear: the user themselves.
- The long-term workflow scope is broad across idea generation, research, citations, drafting, and posting.
- The first implementation priority is clearer: idea iteration and drafting.
- The concrete session output is clearer: a polished draft.
- The framework strategy is clearer: adaptive journalistic structures chosen by agents.
- The channel adaptation requirement is clear and direct publishing is future scope.
- Success metrics are directionally clear but not yet measurable.
- The channels include both Substack and LinkedIn, which may imply different formatting, workflow, and integration needs.