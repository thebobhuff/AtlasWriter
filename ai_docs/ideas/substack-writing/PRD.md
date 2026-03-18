# Product Requirements Document

## Title

SubstackWriting Version 1

## Executive Summary

SubstackWriting Version 1 is a personal, workflow-first writing product designed to replace a broken Gemini-based ideation and drafting process. Its core purpose is to help a single writer move from a rough idea to a publish-ready Substack draft and a LinkedIn companion post within one working session, while preserving manual review and avoiding direct posting in version one.

The product competes on workflow fit rather than raw model capability. Its differentiators are adaptive journalism framework selection, structured editorial progression, source-aware note handling, strong long-form draft generation, and channel-specific adaptation for Substack and LinkedIn.

## Problem Statement

The user's current writing workflow breaks down at the highest-friction stage: taking a rough idea and turning it into a coherent, high-quality article draft. Generic AI chat tools do not provide enough workflow structure, editorial continuity, or narrative discipline to consistently produce publish-ready outputs.

The product must solve this by creating a workflow-specific writing system that helps the user refine an angle, organize source notes, choose the right journalism framework, generate a polished draft, and create channel-ready outputs without forcing the user to manage the workflow manually.

## Goals
- Enable one-session completion from rough idea to publish-ready Substack draft plus LinkedIn companion post.
- Improve ideation quality and reduce time to a locked article angle.
- Generate drafts that require only light manual editing.
- Select an appropriate journalism framework based on topic and narrative.
- Produce channel-specific outputs without separate manual rewriting.
- Preserve a focused editorial workflow instead of a generic chat interaction.

## Non-Goals
- Direct posting to Substack in version one.
- Direct posting to LinkedIn in version one.
- Multi-user collaboration, sharing, or approvals.
- Editorial calendar management or scheduling.
- Heavy web research ingestion, complex retrieval, or knowledge-base infrastructure.
- Broad social automation beyond a LinkedIn companion post.
- A fixed single-template article system.

## Target Users And Stakeholders
- Primary user: a single author using the product for their own writing workflow.
- Primary stakeholder: the same user acting as author, editor, and publisher.
- Phase-2 planning stakeholders: product, UX, UI, engineering, testing, security, and release-planning roles.

## User Journeys
- J-1 Rough idea to locked angle: the user starts with a topic, thesis, or incomplete thought and iterates into a stronger article angle.
- J-2 Angle to structured draft: the system selects a fitting journalism framework and generates a coherent article draft from the chosen direction.
- J-3 Draft to channel outputs: the system creates a Substack-friendly article format and a LinkedIn companion post aligned to the same core argument.
- J-4 Review and refinement: the user can refine the angle, draft, or LinkedIn post within the same session before exporting or copying outputs.

## Functional Requirements
- FR-1 Session start: the system must allow the user to begin from a rough idea, topic, thesis, or prompt.
- FR-2 Guided ideation: the system must support generating and comparing multiple candidate angles before drafting.
- FR-3 Angle lock: the system must allow the user to select a final angle that becomes the drafting anchor.
- FR-4 Research-note capture: the system must allow the user to capture or attach lightweight notes and source context for the current session.
- FR-5 Framework selection: the system must evaluate the selected angle and choose a journalism or editorial framework that fits the topic and narrative.
- FR-6 Framework transparency: the system must show the selected framework and high-level structure to the user.
- FR-7 Long-form drafting: the system must generate a polished article draft aligned to the selected framework, notes, and angle.
- FR-8 Substack adaptation: the system must produce a Substack-friendly article output suitable for manual review and copy/paste publication preparation.
- FR-9 LinkedIn adaptation: the system must produce a LinkedIn companion post with relevant mentions and hashtags derived from the article.
- FR-10 In-session revision: the system must support regenerating or refining the angle, framework choice, draft, and LinkedIn output within the same session.
- FR-11 Session continuity: the system must preserve context throughout ideation, drafting, and adaptation so the user does not have to restate information repeatedly.
- FR-12 Manual review gate: the system must present outputs for manual review and editing instead of attempting direct publication.
- FR-13 Output lineage: the system must maintain clear linkage between the chosen angle, selected framework, article draft, and LinkedIn derivative.

## Non-Functional Requirements
- NFR-1 Workflow-first UX: the product must feel like an editorial workspace, not a generic chat tool.
- NFR-2 Output quality: drafts must be structurally coherent, non-generic, and close enough to publish-ready to reduce heavy rewriting.
- NFR-3 Session efficiency: the primary workflow should complete in one focused session.
- NFR-4 Transparency: the user must be able to inspect key editorial decisions, especially framework selection and channel adaptation.
- NFR-5 Extensibility: the architecture should support future direct posting without forcing those integrations into version one.
- NFR-6 Bounded implementation complexity: version one should avoid heavy ingestion pipelines, large retrieval systems, or multi-user infrastructure.
- NFR-7 Adaptation fidelity: LinkedIn output must preserve the article's core angle and message.
- NFR-8 Reviewability: the system must make it easy to edit and approve generated outputs before publication.

## Codebase Context And Impacted Areas
- The current repository is planning-only and contains no implementation surface for this product.
- The product should be treated as greenfield.
- The future implementation will likely require: a web application shell, workflow orchestration logic, editorial decision logic, content persistence, a review UI, and an AI provider adapter.
- No current frontend, backend, database schema, or design system constrains this initiative.

## Dependencies And Integration Points
- AI provider API for ideation, drafting, and adaptation.
- Internal editorial framework library or ruleset.
- Session-state persistence for ideas, notes, framework choice, drafts, and output variants.
- Substack formatting conventions for long-form output.
- LinkedIn formatting conventions for derivative post generation.
- Future-only integration points: direct Substack posting, direct LinkedIn posting, richer research automation.

## Risks And Assumptions
- Assumption: a workflow-specific product will materially outperform the current broken Gemini workflow for this user.
- Assumption: adaptive journalism frameworks meaningfully improve article quality and structure.
- Assumption: manual review is acceptable in version one if outputs are strong enough.
- Risk: the product could degrade into a generic chatbot if workflow steps and document states are not explicit.
- Risk: supporting ideation, notes, drafting, and channel adaptation in one release could cause scope creep.
- Risk: unclear research-note scope could expand into a much larger citation/retrieval project.
- Risk: LinkedIn adaptation may lose the article's original angle if the derivative step is too shallow.
- Risk: future direct-posting ambitions could distort version-one architecture prematurely.

## Success Metrics
- M-1 North-star: one-session usable output rate, defined as the percentage of sessions that end with both a usable Substack draft and a usable LinkedIn companion post.
- M-2 Time to locked angle: median time from session start to angle confirmation. Initial planning target: 15 minutes or less after baseline capture.
- M-3 Light-edit acceptance rate: percentage of article drafts rated by the user as requiring light edits only. Initial planning target: 60% or greater after baseline capture.
- M-4 Rewrite burden: median manual editing time after generation before the draft is considered publish-ready. Initial planning target: 20 minutes or less after baseline capture.
- M-5 Framework fit score: percentage of sessions where the user rates the selected framework 4/5 or better for the topic and narrative. Initial planning target: 75% or greater.
- M-6 Channel adaptation completeness: percentage of sessions where the LinkedIn companion post is accepted as usable with light edits. Initial planning target: 80% or greater.
- Planning note: the first 10 to 15 sessions should establish baseline measurements before hard thresholds are finalized.

## Acceptance Criteria
- AC-1 The user can start with a rough idea and reach a confirmed article angle within the same session.
- AC-2 The system visibly selects and applies a journalism framework that fits the article narrative.
- AC-3 The generated article draft is coherent, organized, and clearly aligned to the chosen angle and framework.
- AC-4 The system produces a Substack-ready article format suitable for manual review and copy/paste.
- AC-5 The system produces a LinkedIn companion post aligned to the article and containing relevant mentions and hashtags.
- AC-6 The user can refine the angle, article draft, or LinkedIn post without restarting the session.
- AC-7 The version-one workflow delivers value without direct platform posting.
- AC-8 The interface supports a document-first editorial workflow rather than an unconstrained conversational feed.
- AC-9 The system preserves a clear relationship between source inputs, editorial structure, and generated outputs.

## Open Questions
- What exact threshold should define a "usable" output for the north-star metric?
- Which journalism frameworks must ship in version one and how should the system choose among them?
- What specific research-note and citation behaviors are required in version one versus deferred?
- What implementation repository and stack should be chosen for build-out?
- What exact UI shape best supports idea iteration, structured drafting, and channel adaptation without feeling like chat?