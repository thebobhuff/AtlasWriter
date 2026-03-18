# Team Memory

## Confirmed Facts
- Initiative name: SubstackWriting.
- The user wants to build a project to help write and post articles to Substack and LinkedIn.
- The content focus includes programming, tech, executive news, techniques, and related topics.
- The product is for the user's own writing workflow, not a broader multi-user product.
- The desired workflow includes idea generation, news research, citations, and related writing assistance.
- The user wants the tool to cover all of those workflow stages rather than only one narrow slice.
- The highest-friction part of the current workflow is working through ideas, iterating on them, and drafting the article.
- The user had been using Gemini for this workflow, and that tool is now broken for their needs.
- A successful session should produce a polished draft.
- The draft should be structured using well-known journalism frameworks.
- The tool should support multiple journalism frameworks and let agents choose the best fit based on the idea and narrative.
- The tool should adapt the article into a Substack-friendly format.
- The tool should generate a LinkedIn social post with appropriate mentions and hashtags.
- Version one should generate final publish-ready outputs for manual review rather than directly posting.
- Direct posting to Substack and LinkedIn is a future capability the user wants eventually.
- The highest-level success outcomes are better ideation and higher-quality drafts.
- A version-one success case is going from idea to a publish-ready Substack draft plus LinkedIn post in a single session.
- The user wants the practical delivery target in this repository to be a Copilot chat command set plus supporting agents rather than a separate standalone application.

## Assumptions
- The product may combine drafting support with publishing support across more than one channel.
- Planning will still need to prioritize the first implementation slice even if the long-term scope is end-to-end.

## Unresolved Questions
- What success metrics will indicate the tool is materially improving the writing workflow?
- What concrete signs would distinguish a strong draft or strong ideation session from the current process?
- Exact quantitative baseline metrics are still unknown and should be defined during planning.

## Risks
- The initiative could sprawl across ideation, drafting, editing, scheduling, and multi-channel publishing unless the first release is tightly bounded.
- If the replacement for Gemini is not clearly defined, the product may reproduce generic chat behavior instead of a workflow-specific writing system.
- If the publishing boundary is not explicit, the product may overreach into brittle platform automation too early.
- Direct posting remains future scope and should not leak into version-one commitments.
- If the implementation lacks an explicit workflow state model and canonical draft lineage, the product will lose transparency and continuity.
- Provider or prompt drift can silently reduce draft quality and LinkedIn fidelity unless generation versions are logged.
- Session continuity is a core technical risk because angle state, framework choice, draft lineage, and derivative outputs must stay synchronized through revision.
- Output quality will remain partly subjective until early sessions establish an operational baseline for usable-with-light-edits.
- Over-coupling to one provider prompt path could make framework choice and derivative quality unstable.

## Cross-Agent Findings
- Source agent: agent
  Summary: Discovery started; the repo is still greenfield for this initiative and no implementation surface exists yet.
- Source agent: product-researcher
  Summary: Comparable tools compete on ideation and writing assistance, but workflow fit, structured editing, and channel adaptation remain differentiators.
- Source agent: senior-engineer
  Summary: This repo is planning-only; implementation must be treated as greenfield with no code reuse assumptions.
- Source agent: solution-architect
  Summary: A workflow-first web app with session orchestration, editorial engine, content workspace, and channel adapters is the most credible version-one direction.
- Source agent: data-metrics-analyst
  Summary: One-session usable output rate is the right north-star, with draft quality and ideation speed tracked through session metrics.
- Source agent: qa-strategist
  Summary: PRD quality depends on testable definitions for publish-ready, framework fit, and adaptation fidelity.
- Source agent: security-reviewer
  Summary: Main risks are untrusted research input, provider-boundary data leakage, and fabricated claims, not direct posting in version one.
- Source agent: scrum-master
  Summary: Scope discipline and milestone ordering are critical because the initiative spans several hard workflow problems at once.
- Source agent: senior-engineer
  Summary: The first build slice should be a single-user session workspace with angle lock, framework transparency, canonical article drafting, and manual review; Substack and LinkedIn outputs should derive from that canonical draft instead of parallel generation.

## Constraints
- This repository is documentation-first and discovery must proceed through the workflow prompts.
- No application code, API surface, or existing design system for this initiative exists in the workspace yet.
- The current implementation target is repo-local Copilot prompt and agent customization in this repository.
- Version one must remain generation-only, document-first, and tightly scoped around one-session completion.
- The architecture should preserve one canonical article artifact so adaptation, revision, observability, and export do not fork across separate content states.

## Notes For Next Agent
- Discovery threshold met. Use INTERVIEW.md to start /PRD and turn qualitative success outcomes into operational metrics and acceptance criteria.
- User approval to begin implementation planning has been received through the implementation-plan request.
- The implementation target has pivoted from a separate app to repo-local Copilot commands and agents for the writing workflow.
- Build order should start with prompt and agent scaffolding for angle refinement, source review, article drafting, and LinkedIn adaptation.
- Treat research-note ingestion as lightweight session context in the first slice; do not expand into retrieval or citation infrastructure yet.