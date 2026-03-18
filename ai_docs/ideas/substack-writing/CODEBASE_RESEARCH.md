# Codebase Research

## Initiative
- Name: SubstackWriting
- Research focus: Determine what the current repository can support, what is missing, and how to plan a greenfield implementation honestly.

## Relevant Files
| File | Why It Matters | Candidate Change Type | Notes |
| --- | --- | --- | --- |
| ai_docs/ideas/substack-writing/INTERVIEW.md | Source-of-truth discovery handoff for phase 2 planning. | Planning artifact extension | Defines scope, goals, risks, and version-one boundaries. |
| ai_docs/ideas/substack-writing/TEAM_MEMORY.md | Durable planning context and open questions. | Planning artifact extension | Carries forward confirmed facts and risks from discovery. |
| ai_docs/ideas/substack-writing/DECISIONS.md | Durable decision history. | Planning artifact extension | Records scope and architecture decisions during phase 2. |
| ai_docs/ideas/substack-writing/AGENT_HANDOFFS.md | Durable handoff state. | Planning artifact extension | Must be updated as planning ownership changes. |
| ai_docs/WORKFLOW.md | Defines phase-2 output requirements and stop-gates. | Workflow reference | Confirms this repo is a planning workspace, not an implementation surface. |
| .github/copilot-instructions.md | Establishes repository-specific rules. | Workflow reference | Confirms documentation-first constraints and no runtime/build surface in this repo. |
| README.md | High-level repository identity and stack preferences. | Repository reference | Shows preferred stack guidance, but not an existing product implementation. |

## Likely Insertion Points
- The initiative folder under ai_docs/ideas/substack-writing/ is the correct planning surface for all phase-2 artifacts.
- There are no credible code insertion points yet because the repository contains no application modules, API surfaces, or UI code for this initiative.
- If implementation begins later, it should either happen in a new application repository or after an explicit decision to evolve this repo beyond planning-only use.

## Architectural Constraints
- This repository is documentation-first and contains no active app code, runtime, or build chain for SubstackWriting.
- Planning must treat the product as greenfield.
- Version one is constrained to generation and manual review; direct posting is future scope.
- The product must not collapse into a generic chat UI if it wants to solve the stated workflow problem.
- Adaptive framework selection implies explicit editorial orchestration logic rather than a single prompt template.

## Dependencies And Touchpoints
- Likely future web application shell and document-oriented review UI.
- Session orchestration for idea intake, framework selection, drafting, and adaptation.
- AI provider adapter for ideation and generation.
- Content workspace for session state, notes, drafts, and output variants.
- Future adapters for direct posting to Substack and LinkedIn, explicitly deferred from version one.

## Risks And Unknowns
- There is no implementation repository yet.
- Success metrics are directionally clear but still need operational thresholds.
- Research-note and citation depth is not yet fully bounded.
- The initiative spans multiple hard problems that must remain tightly scoped in version one.

## Recommended Technical Direction
- Keep this repository as planning-only for phase 2.
- Plan version one as a focused greenfield web application with a workflow-first writing experience.
- Prefer a modular architecture with session orchestration, editorial decision logic, content persistence, and channel adapters.
- Avoid committing to direct posting, multi-user workflows, or heavy research infrastructure in the first implementation slice.