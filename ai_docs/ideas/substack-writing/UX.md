# User Experience Specification

## Initiative
- Name: SubstackWriting

## Experience Principles
- Preserve writer momentum from idea to draft.
- Keep editorial structure visible without overwhelming the user.
- Make generation and revision feel like part of one continuous workflow.
- Present outputs as documents to review, not just messages to scroll.

## Primary Journeys
- Rough idea to locked angle.
- Angle to framework-aware draft.
- Draft to Substack-ready article and LinkedIn post.
- Revision and review before publication.

## Key Interaction Flows
- The user begins a session with a topic or thesis and receives structured ideation prompts.
- The user compares and selects an angle.
- The system explains the chosen framework and generates the core article draft.
- The user reviews and refines the draft.
- The system derives the Substack-ready version and LinkedIn post.
- The user exits with final publish-ready outputs.

## States And Transitions
- Empty session -> Idea exploration
- Idea exploration -> Angle selected
- Angle selected -> Framework selected
- Framework selected -> Draft generation
- Draft generation -> Review and refinement
- Review and refinement -> Channel adaptation
- Channel adaptation -> Final review complete

## Error And Recovery Experience
- If ideation outputs feel weak, the user can iterate on angle selection without restarting.
- If the selected framework feels wrong, the user can reselect structure before or after draft generation.
- If the LinkedIn derivative feels too generic, the user can regenerate it from the canonical article draft.
- If the session is interrupted, future implementation should preserve enough context to resume.

## Mermaid Diagrams

```mermaid
flowchart TD
    A[Start Session] --> B[Enter Rough Idea or Topic]
    B --> C[Explore Candidate Angles]
    C --> D[Lock Final Angle]
    D --> E[Select Journalism Framework]
    E --> F[Generate Long-Form Draft]
    F --> G[Review and Refine Draft]
    G --> H[Generate Substack-Ready Format]
    G --> I[Generate LinkedIn Companion Post]
    H --> J[Final Review]
    I --> J
    J --> K[Export or Copy Outputs]
    C --> C1[Iterate Angle]
    E --> E1[Change Framework]
    G --> G1[Revise Draft]
```