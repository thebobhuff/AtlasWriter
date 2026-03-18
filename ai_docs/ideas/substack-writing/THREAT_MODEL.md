# Threat Model

## Initiative
- Name: SubstackWriting

## System Overview
- Greenfield personal writing product that takes user ideas and notes, sends structured context to an AI provider, and returns a publish-ready Substack draft plus LinkedIn companion post for manual review.
- Version one does not perform direct posting.

## Assets And Sensitive Data
- Unpublished article drafts.
- Research notes and source excerpts.
- Personal writing preferences and prompt history.
- Provider API keys and future posting credentials.

## Trust Boundaries
- User input boundary for ideas, notes, and source material.
- Untrusted external content boundary for imported links or pasted research.
- AI provider boundary where prompts and content may leave the app.
- Storage boundary for session data, outputs, and preferences.

## Entry Points And Attack Surfaces
- User-entered prompts and source notes.
- Imported external content.
- Prompt construction layer.
- Storage and provider API calls.
- Future posting adapters, explicitly out of scope for version one.

## Threat Scenarios
| ID | Scenario | Impact | Likelihood | Risk | Mitigation |
| --- | --- | --- | --- | --- | --- |
| TM-1 | Imported research content injects malicious prompt instructions into generation flow. | High | Medium | High | Separate trusted system instructions from user/imported content and sanitize prompt composition. |
| TM-2 | Sensitive unpublished content is over-shared with third-party AI providers. | High | Medium | High | Minimize prompt payloads, redact unnecessary content, and expose provider-boundary disclosures. |
| TM-3 | Session context leaks across drafts or topics and surfaces unintended prior content. | Medium | Medium | Medium | Scope session memory explicitly and isolate stored context by session or project. |
| TM-4 | Generated output includes fabricated claims, false citations, or unsafe mentions. | High | Medium | High | Require manual review gates and present claims/citations as reviewable content, not verified facts. |
| TM-5 | Future posting integrations introduce credential misuse or over-broad platform access. | High | Low in v1 | Medium | Keep direct posting out of v1 and isolate future adapters behind separate security review. |

## Abuse Cases
- Use low-quality or adversarial source material to manipulate draft output.
- Generate misleading authority signals through fabricated citations or brand mentions.
- Store sensitive notes longer than intended and expose private editorial thinking.

## Residual Risk
- Approved with planning controls for version one.
- Residual risk remains acceptable if generation stays manual-review-first and direct posting is deferred.

## Open Security Questions
- What data-retention policy should apply to session history and draft storage?
- Which AI providers support the required privacy and retention posture?