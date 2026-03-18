# Test Plan

## Initiative
- Name: SubstackWriting

## Scope
- Validate the version-one workflow from rough idea through publish-ready Substack draft and LinkedIn companion post.

## Requirements Coverage
- Cover ideation, angle locking, framework selection, long-form drafting, channel adaptation, in-session revision, and manual review states.

## Functional Scenarios
- Start from a rough topic and reach a viable locked angle.
- Select a framework appropriate to the angle and narrative.
- Generate a coherent article draft using the selected structure.
- Produce a Substack-friendly formatted output.
- Produce a LinkedIn post that matches the article's core message and includes mentions and hashtags.
- Refine angle, draft, or derivative outputs within the same session.

## Edge Cases
- Ambiguous or overly broad starting idea.
- Weak or sparse supporting notes.
- Multiple frameworks appear plausible for the same topic.
- Strong long-form draft but weak LinkedIn compression.
- Topic is better suited to short-form commentary than long-form treatment.
- Repeated sessions on similar topics risk repetitive outputs.

## Regression Risks
- Product drifts toward generic chat instead of workflow-first interaction.
- Framework selection becomes opaque or inconsistent.
- LinkedIn derivative loses fidelity to the original article.
- In-session revision breaks continuity between idea, framework, and outputs.

## Manual Validation
- Review whether outputs are usable with light edits.
- Confirm framework fit feels appropriate to the topic.
- Confirm the LinkedIn post preserves the article angle.
- Verify the user can complete the flow without restarting or restating context repeatedly.

## Automated Validation Opportunities
- Session-state transitions.
- Artifact generation pipeline integrity.
- Output linkage from article to LinkedIn derivative.
- Basic formatting validation for Substack and LinkedIn export shapes.

## Non-Functional Validation
- Security: provider-boundary handling, session isolation, manual review gates.
- Performance: acceptable latency across ideation, drafting, and adaptation stages.
- Accessibility: long-form readability, review controls, and state indicators.
- Observability: timestamps and events for angle lock, framework selection, draft generation, and session completion.

## Open Test Risks
- Quality remains partly subjective and needs clearer measurable baselines during implementation.
- Research-note scope may shift and affect what is testable in version one.