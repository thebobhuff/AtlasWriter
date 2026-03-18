# Delivery Plan

## Initiative
- Name: SubstackWriting
- Folder: ai_docs/ideas/substack-writing/

## Planning Inputs
- PRD.md: Complete
- PRD_NOTES.md: Complete
- UX.md: Complete
- UI.md: Complete
- TEST_PLAN.md: Complete

## Delivery Summary
- Objective: Deliver a version-one personal writing workflow that takes a rough idea to a publish-ready Substack draft plus LinkedIn companion post in one session.
- Recommended implementation strategy: Build a focused greenfield writing workspace centered on session orchestration, framework-aware drafting, and channel adaptation, while deferring direct posting and heavy research automation.

## Workstreams
| Workstream | Owner | Scope | Dependencies |
| --- | --- | --- | --- |
| Product shell and session model | engineering | Session state, workflow stages, draft/output objects | Architecture and UX decisions |
| Editorial engine | engineering | Angle refinement, framework choice, article generation | Session model, AI provider strategy |
| Review workspace UI | frontend | Writing workspace, draft review, derivative previews | UX and style decisions |
| Channel adaptation | engineering | Substack formatting and LinkedIn derivative | Canonical article model |
| Quality and observability | QA + engineering | Metrics events, test coverage, manual review support | Stable requirements and instrumentation plan |

## Milestones
| Milestone | Outcome | Prerequisites | Risks |
| --- | --- | --- | --- |
| M1 | Finalize implementation repo and stack direction | PRD, architecture agreement | Losing time on repo/bootstrap decisions |
| M2 | Build session workflow skeleton | UX, UI, session model | Generic-chat drift |
| M3 | Deliver framework-aware article generation | M2, AI provider adapter | Output inconsistency |
| M4 | Deliver Substack and LinkedIn adaptation | M3 | Derivative quality drift |
| M5 | Validate one-session usable output workflow | M4, test instrumentation | Subjective quality acceptance |

## Implementation Order
1. Establish implementation substrate and session model.
2. Build ideation -> framework -> article generation loop.
3. Add channel adaptation and review/export workflow.

## Dependency Map
- Architecture decisions unblock session model.
- Session model unblocks editorial engine and UI state.
- Canonical article model unblocks channel adaptation.
- Stable requirements and metrics unblock testing and validation.

## Delivery Risks
- Scope creep into research automation, direct posting, or collaboration.
- Overreliance on one model/provider behavior.
- Quality acceptance remains partly subjective until baselines exist.

## Release Strategy
- Generation-only personal-use release candidate with manual publishing.
- Conservative rollout to a single user with baseline metric capture.

## Open Execution Questions
- Should implementation live in a new repository or evolve from a new app folder strategy?
- What minimum set of journalism frameworks should ship first?

## Approval Notes
- Product manager: Ready for implementation planning pending user approval.
- Project manager: Sequencing is credible if version-one boundaries remain intact.