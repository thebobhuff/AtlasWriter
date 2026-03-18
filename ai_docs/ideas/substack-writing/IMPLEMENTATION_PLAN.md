# Implementation Plan

## Initiative
- Name: SubstackWriting
- Folder: ai_docs/ideas/substack-writing/
- Build target: Separate greenfield application implementation; keep this repository planning-only.

## Source Inputs
- PLAN.md: Delivery milestones, sequencing, and release posture for version one.
- PRD.md: Functional scope, non-goals, acceptance criteria, and success metrics.
- UX.md: Workflow states and recovery expectations for a single writing session.
- UI.md: Document-first workspace layout and major component set.
- TEST_PLAN.md: Functional, edge-case, regression, and validation coverage targets.
- CODEBASE_RESEARCH.md: Confirms this repo has no implementation surface and the build must be greenfield.
- TRACEABILITY.md: Requirement IDs that need task and validation linkage.
- DEPLOYMENT_PLAN.md: Environment progression and deployment preconditions.
- ROLLBACK_PLAN.md: Recovery triggers and rollback expectations.
- MIGRATION_PLAN.md: Initial schema/bootstrap-only migration posture.
- RELEASE_VERIFICATION.md: Pre-release and release-time checks that must remain true.

## Implementation Strategy
- Summary: Build version one as a workflow-first writing workspace with explicit session state, provider-backed editorial orchestration, and document-oriented review surfaces. Optimize for one-session completion from rough idea to Substack-ready article and LinkedIn companion post, while keeping direct posting and heavy research automation out of scope.
- Recommended sequencing approach: Establish the implementation substrate and canonical content model first, then build the guided session flow and editorial engine, then add review/adaptation/export surfaces, and finish with instrumentation, validation, and release hardening.

## Engineering Epics
| Epic | Outcome | Owner | Dependencies | Risks |
| --- | --- | --- | --- | --- |
| E1 Foundation and delivery substrate | Dedicated implementation repo, runtime baseline, environment strategy, and minimal persistence foundation | engineering | Implementation kickoff approval | Repo or stack churn delays all downstream work |
| E2 Session workflow and content lineage | Explicit workflow states and durable session objects from idea through derivative outputs | engineering | E1 | Product drifts into generic chat if state is implicit |
| E3 Editorial generation engine | Framework-aware ideation, angle locking support, framework rationale, and canonical draft generation | engineering | E2 | Provider behavior drift or weak framework library hurts quality |
| E4 Review workspace and channel adaptation | Document-first UI, revision controls, Substack output formatting, and LinkedIn derivative generation | frontend + engineering | E2, E3 | UI complexity can obscure the primary drafting flow |
| E5 Validation, observability, and release hardening | Test coverage, success-metric instrumentation, staging verification, and rollback readiness | QA + engineering | E1-E4 | Subjective quality gaps appear late if instrumentation is weak |

## Task Breakdown
| Epic | Task | Type | Estimated Complexity | Dependencies | Notes |
| --- | --- | --- | --- | --- | --- |
| E1 | IMP-01 Create the greenfield implementation workspace and lock the deployment shape | setup | M | None | Keep this repo documentation-only; recommended default is a web app plus API plus managed persistence |
| E1 | IMP-02 Define the canonical domain model and workflow state machine | architecture | M | IMP-01 | Model session, notes, candidate angles, locked angle, framework decision, canonical draft, and derivative outputs |
| E1 | IMP-03 Provision initial persistence, secrets handling, and reversible bootstrap migrations | data/platform | M | IMP-01, IMP-02 | Keep the schema minimal and easy to reset in early iterations |
| E2 | IMP-04 Build session start, rough-idea intake, and candidate-angle generation | backend + frontend | M | IMP-02, IMP-03 | Must support comparison of multiple candidate angles in one session |
| E2 | IMP-05 Build angle lock, lightweight note capture, and session continuity behavior | backend + frontend | M | IMP-04 | Preserve continuity without requiring repeated restatement |
| E3 | IMP-06 Implement the framework catalog, selection rules, and transparency payload | backend | M | IMP-05 | Show why a framework was chosen and what structure it implies |
| E3 | IMP-07 Implement canonical long-form draft generation and regeneration controls | backend | L | IMP-06 | The article draft is the source artifact for all downstream outputs |
| E4 | IMP-08 Build the document-first review workspace and in-session revision controls | frontend | L | IMP-05, IMP-07 | Keep the draft surface dominant and avoid a chat-transcript interaction model |
| E4 | IMP-09 Build Substack formatting, preview, and export/copy flows | backend + frontend | M | IMP-07, IMP-08 | Manual publishing only; no direct posting integration |
| E4 | IMP-10 Build LinkedIn derivative generation, preview, and lineage back to the canonical draft | backend + frontend | M | IMP-07, IMP-08 | Preserve message fidelity and expose mentions/hashtags clearly |
| E5 | IMP-11 Add event instrumentation, prompt/version logging, and baseline quality telemetry | platform | M | IMP-04 through IMP-10 | Capture angle-lock time, framework choice, draft generation, derivative generation, and session completion |
| E5 | IMP-12 Execute automated validation, manual editorial review, staging verification, and rollback rehearsal | QA/release | M | IMP-09, IMP-10, IMP-11 | Use the first 10 to 15 sessions to calibrate success thresholds |

## Architecture And Technical Notes
- Implement the product outside this repository in a dedicated greenfield application workspace; this repo remains the durable planning surface.
- Recommended default stack if no stronger constraint appears at kickoff: Next.js for the document workspace, FastAPI for orchestration endpoints, and Supabase for persistence, auth, and storage.
- Anchor the architecture on explicit lineage: session -> notes -> candidate angles -> locked angle -> framework decision -> canonical draft -> channel derivatives.
- Use an explicit workflow state machine based on the UX states rather than a free-form transcript model.
- Treat the canonical article draft as the single source of truth for Substack formatting and LinkedIn derivative generation.
- Persist generation metadata, provider choice, and prompt/config version with outputs so regressions can be traced.
- Keep version-one persistence and schema intentionally small; defer research ingestion pipelines, collaboration, scheduling, and posting integrations.

## Testing And Validation Tasks
- Add unit coverage for workflow-state transitions, lineage rules, framework selection logic, and formatting utilities.
- Add integration coverage for persistence, provider adapters, generation requests, and derivative output creation.
- Run browser-based end-to-end validation for rough idea -> locked angle -> framework selection -> draft review -> Substack output -> LinkedIn output.
- Create manual editorial review checklists for draft coherence, framework fit, adaptation fidelity, and light-edit readiness.
- Validate non-functional requirements for latency, accessibility of the long-form workspace, and secure secret/provider handling.
- Verify observability events exist for angle lock, framework selection, draft generation, derivative generation, and session completion.

## Release Preparation Tasks
- Stand up local, preview/staging, and personal production environments before the first release candidate.
- Validate that no direct posting actions, API calls, or UI affordances are exposed in version one.
- Rehearse rollback using a previous known-good build and confirm session creation plus generation flows still work after restore.
- Keep initial migrations reversible and back up persisted session data before any production schema change.
- Freeze provider configuration, prompt/config versions, and secret mappings for release candidate verification.

## Suggested Implementation Order
1. Complete IMP-01 through IMP-03 to lock the implementation surface, data model, and bootstrap infrastructure.
2. Deliver IMP-04 and IMP-05 so the product can move from rough idea to locked angle with saved context.
3. Deliver IMP-06 and IMP-07 to produce a transparent framework choice and a canonical article draft.
4. Deliver IMP-08 to make the workflow usable as a document-first editorial workspace.
5. Deliver IMP-09 and IMP-10 to complete the version-one output promise for Substack and LinkedIn.
6. Finish with IMP-11 and IMP-12 so quality, telemetry, and release safety are proven before launch.

## Open Engineering Questions
- Should the implementation use a single repository with frontend and backend together, or split the orchestration service from the web app?
- Which journalism frameworks are mandatory for the first shippable catalog, and what fallback behavior applies when fit is ambiguous?
- Is version-one note capture plain text only, or should notes include source labels and quote snippets from day one?
- What access-control model is sufficient for a personal production deployment: simple single-user auth or a more restricted private deployment boundary?
- Which provider and model combination best balances long-form quality, latency, and predictable derivative fidelity for the initial release?

## Definition Of Done
- A user can complete the full version-one flow from rough idea to publish-ready Substack draft and LinkedIn companion post in one persisted session.
- The interface exposes framework choice, preserves output lineage, and supports in-session revision without forcing a restart.
- Automated validation covers workflow-state integrity, persistence, and derivative generation, and manual validation confirms light-edit readiness.
- Release preparation artifacts, staging verification, rollback rehearsal, and migration discipline are complete for the greenfield application.
- No direct posting, collaboration, scheduling, or heavy research-ingestion features are exposed in the version-one build.