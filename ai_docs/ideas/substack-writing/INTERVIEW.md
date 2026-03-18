# Interview Handoff

## Title

SubstackWriting Discovery Handoff

## Initiative Summary

SubstackWriting is a personal writing workflow product for generating publish-ready long-form content for Substack plus companion LinkedIn social posts. The product is intended to replace a broken Gemini-based workflow the user previously relied on for idea iteration and article drafting.

## Problem Statement

The user needs a workflow-specific writing system that can take rough ideas, research directions, and source material and turn them into high-quality polished drafts without relying on generic chat behavior. The current pain point is working through ideas, iterating on angles, and drafting coherent articles efficiently. The product must help the user move from idea exploration to a publish-ready Substack draft and a LinkedIn-ready social post in a single session.

## Goals
- Improve ideation quality for programming, tech, executive news, techniques, and related topics.
- Produce polished drafts that are close to publishable.
- Adapt the same core article into a Substack-friendly article format and a LinkedIn social post.
- Use well-known journalism frameworks as structured drafting aids instead of generic freeform generation.
- Let agents choose the most appropriate article structure based on the narrative and topic.

## Non-Goals
- Version one will not directly post to Substack or LinkedIn.
- Version one is not a multi-user or team collaboration product.
- Version one is not intended to manage publishing calendars, team approvals, or broad social media automation.
- Version one should not depend on a fixed single article template for every topic.

## Target Users And Stakeholders
- Primary user: the repository owner and writer.
- Primary stakeholder: the same user acting as author, editor, and publisher.
- Secondary planning stakeholders in later phases: product, UX, UI, engineering, testing, security, and release-planning agents.

## Core User Journeys Or Scenarios
- Start from a rough article idea and iterate toward stronger angles worth writing.
- Gather or organize relevant research and source material for the chosen angle.
- Generate a polished long-form article draft using a journalism framework selected to fit the story.
- Produce a Substack-friendly final article structure suitable for manual review and paste/publish.
- Generate a LinkedIn companion post with appropriate mentions and hashtags tailored to the article.
- Complete the end-to-end generation flow in a single working session.

## Confirmed Requirements
- The product is for the user's own writing workflow.
- The product must support ideation, iteration, drafting, and content adaptation.
- The main friction to solve first is idea iteration and article drafting.
- A successful session should end in a polished draft.
- The polished draft should be guided by well-known journalism frameworks.
- The system should support multiple journalism frameworks rather than a single rigid structure.
- Agents should decide which framework best fits the idea and narrative.
- The article output should be adapted into a Substack-friendly format.
- The workflow should also generate a LinkedIn social post with relevant mentions and hashtags.
- Version one should generate publish-ready outputs for manual review.
- Direct posting to Substack and LinkedIn is explicitly future scope.
- The key value outcomes are stronger ideation and higher-quality drafts.
- A primary version-one success case is reaching a publish-ready Substack draft plus LinkedIn post in one session.

## Non-Functional Requirements
- Drafts should feel polished and structurally coherent rather than generic or repetitive.
- The system should preserve enough transparency that the user can manually review before publishing.
- The workflow should remain bounded enough in version one to avoid brittle direct-posting integrations.
- The product should be able to adapt writing style and structure based on differing article narratives.
- The output quality should be consistent enough to reduce the need for heavy manual rewriting.

## Current Codebase Context And Impacted Areas
- The current repository is AtlasEngine, a documentation-first workflow workspace rather than an application codebase.
- No implementation surface exists yet for this initiative: no frontend, backend, API, database schema, or direct platform integration code is present.
- No existing CSS, design-token, Tailwind, or UI system is available for this initiative in the current workspace.
- The initiative currently lives under `ai_docs/ideas/substack-writing/` as durable planning state and discovery artifacts.
- Planning must treat the product as greenfield until a concrete implementation repository and stack are chosen.

## Existing Style System Or Desired Design Direction
- Existing style evidence: none in the current workspace for this initiative.
- Fonts: unknown.
- Colors: unknown.
- Visual tone: should likely support a focused editorial writing experience rather than a generic chat interface, but the specific design direction is not yet defined.
- Open design questions:
	- What interface best supports iterative writing without becoming a cluttered chatbot?
	- How should research, citations, draft output, and channel-specific variants be arranged in the UI?
	- What editorial cues or document states should be emphasized visually?

## Dependencies And Integration Points
- Potential future AI-assisted generation layer for idea exploration and draft generation.
- Potential future research and citation support capabilities.
- Potential future Substack publishing integration.
- Potential future LinkedIn publishing integration.
- Version-one channel adaptation requires output formats aware of Substack article structure and LinkedIn post conventions, even if direct posting is deferred.

## Constraints
- The current repository is only a workflow/planning workspace, not the implementation target.
- Version one must stop at publish-ready output generation and manual review.
- Direct posting is future scope and should not be treated as a first-release requirement.
- The workflow must remain focused on personal productivity rather than multi-user features.
- The product should use adaptive editorial structures based on narrative fit.

## Risks And Assumptions
- Risk: scope creep across ideation, research, citations, drafting, adaptation, and future posting could dilute version-one execution.
- Risk: without strong structure, the product could regress into a generic chatbot that does not materially improve the workflow.
- Risk: channel-specific formatting differences between Substack and LinkedIn may complicate output generation.
- Risk: future direct-posting ambitions could prematurely distort version-one architecture.
- Assumption: replacing the broken Gemini workflow with a tailored writing system will materially improve productivity.
- Assumption: journalism frameworks are a meaningful quality lever for better draft outputs.
- Assumption: one-session completion from idea to publish-ready outputs is a viable and useful product target.

## Success Metrics
- Primary success outcome: the user can move from idea to a publish-ready Substack draft plus LinkedIn companion post in a single session.
- Quality success outcome: generated drafts are strong enough to require only light manual editing before publication.
- Ideation success outcome: the system consistently helps the user find and refine viable article angles faster than the prior Gemini-based workflow.
- Planning note: exact baseline and target numbers are still unknown and should be formalized in phase 2 as measurable product metrics.

## Open Questions
- What quantitative baseline should define improvement in drafting speed and editing effort?
- What measurable threshold defines a sufficiently high-quality draft for the user?
- What research and citation workflow should be built into version one versus deferred?
- What UI shape best supports idea iteration, structured drafting, and channel adaptation?
- Which implementation stack and runtime environment should be chosen for the product?

## Readiness Assessment
- Final confidence score: 95%
- Clear categories: problem statement, target users, scope boundaries, primary use cases, success metrics, core functional requirements, codebase or integration impact
- Partial categories and why they are non-blocking: exact quantitative success baselines remain undefined, but the directional success criteria are strong enough for planning and can be turned into measurable acceptance targets during PRD work
- Missing categories and why they do not prevent product review: none

## Recommended Next-Step Focus For Planning Agents
- Translate the one-session end-to-end writing workflow into a clear PRD with bounded version-one scope.
- Research similar writing, ideation, and AI-assisted authoring tools to identify strong patterns and gaps.
- Define the architecture for a greenfield personal writing product without overcommitting to future direct-posting integrations.
- Create UX and UI artifacts around a focused editorial workflow rather than a generic chat experience.
- Formalize draft-quality and ideation-improvement metrics into measurable acceptance criteria.
- Plan version one around generation, adaptation, and review, while documenting direct posting as a later roadmap item.