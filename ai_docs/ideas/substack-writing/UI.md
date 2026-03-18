# User Interface Specification

## Initiative
- Name: SubstackWriting

## Style Inputs
- STYLE.md reference: STYLE.md
- Existing style sources: None; net new direction derived from discovery and PRD artifacts.

## Screens And Views
- Session workspace
- Draft review view
- Output comparison panel for Substack and LinkedIn derivatives

## Components
- Session header with topic, state, and save/export actions
- Idea and angle panel
- Framework summary card
- Draft editor/review surface
- Research note panel
- Substack output preview
- LinkedIn post preview
- Revision controls

## Key States
- No session started
- Exploring angles
- Angle locked
- Draft generated
- Derivatives generated
- Needs revision
- Final review ready

## ASCII Layouts

```text
+--------------------------------------------------------------------------------+
| Session Header: Topic | Stage | Framework | Export                             |
+-----------------------------------+--------------------------------------------+
| Idea / Angle Panel                | Draft Surface                              |
| - Candidate angles                | - Long-form article draft                  |
| - Selected angle                  | - Editable / reviewable content            |
| - Framework rationale             | - Revision controls                        |
+-----------------------------------+------------------------+-------------------+
| Research Notes / Source Context   | Substack Output        | LinkedIn Output   |
| - Notes                           | - Formatted article    | - Post copy       |
| - Quotes / references             | - Headings / sections  | - Mentions        |
| - Open issues                     | - Review checklist     | - Hashtags        |
+--------------------------------------------------------------------------------+
```

## Interaction Notes
- The draft surface should remain the dominant focal area.
- Supporting context should be visible without pushing the user into a chat transcript model.
- Derivative outputs should clearly inherit from the same canonical article draft.