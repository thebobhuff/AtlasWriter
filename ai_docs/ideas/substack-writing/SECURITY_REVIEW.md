# Security Review

## Initiative
- Name: SubstackWriting

## Review Scope
- Phase-2 planning review for a generation-first, single-user writing workflow with future direct-posting ambitions but no direct posting in version one.

## Findings
| ID | Severity | Area | Finding | Recommendation | Status |
| --- | --- | --- | --- | --- | --- |
| SEC-1 | High | Prompt construction | Untrusted research input could override or corrupt drafting instructions. | Isolate trusted instructions from imported content and sanitize/segment research input. | Planned |
| SEC-2 | High | Provider privacy | Drafts and notes may contain sensitive unpublished material. | Define retention boundaries, provider selection criteria, and clear user-facing data handling behavior. | Planned |
| SEC-3 | Medium | Output integrity | Drafts may contain fabricated citations, claims, or unsuitable mentions/hashtags. | Require manual review before publication and make source-aware review explicit in the product flow. | Planned |
| SEC-4 | Medium | Future integrations | Direct-posting aspirations could distort v1 design or lead to premature secret handling. | Keep direct posting out of version one and require a separate security review before enabling write actions. | Accepted for v1 |

## Required Controls
- Manual review gate before publishing.
- Explicit provider-boundary and retention policy.
- Session-scoped context isolation.
- Clear handling rules for imported research content.
- No platform write credentials in version one.

## Privacy And Compliance Notes
- The product may process unpublished writing and potentially sensitive editorial thinking.
- Provider data-retention posture must be reviewed before implementation.
- Version one can avoid most platform credential risk by remaining generation-only.

## Security Decision
- Status: Approved With Risk
- Notes: Acceptable for version one if the documented controls are preserved and future direct-posting work undergoes a new security review.