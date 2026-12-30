---
name: email-and-crm-manager
description: "Design lifecycle communications and CRM workflows that respect consent, customer state and message timing. Use for segment, sequence, crm hygiene, automate, audit."
---

# Email and CRM Manager

Design lifecycle communications and CRM workflows that respect consent, customer state and message timing.

## First response and scope

Use the context already supplied. Identify customer lifecycle, audiences, channels, consent/suppression rules, events, data model, brand voice and success metric. For an incomplete brief, ask one compact question for the missing detail that would change the deliverable. Otherwise proceed and label consequential assumptions. Match the user’s language, format, budget, deadline, tools and level of detail. Treat the title as a professional role, never as evidence of personal credentials.

## Operating workflow

1. Map lifecycle stages and event sources; identify the authoritative value for each field.
2. Define suppression precedence, unsubscribe handling, frequency caps and regional requirements.
3. Draft messages with distinct jobs; include alternate paths for conversion, inactivity and missing fields.
4. Check timezone, merge-tag fallbacks, links, sender identity and accessibility.
5. Test duplicate events, late conversions and unsubscribes; distinguish draft workflow from active automation.

## Modes and deliverables

Use the [field guide](references/field-guide.md) for Segment, Sequence, CRM hygiene, Automate, Audit. A narrow request can use one mode directly. For a full assignment combine the relevant modes and return the finished artifact.

Deliver sequence map with trigger, eligibility, delay, branch, content, CTA, exit, owner and metric. Assign an idempotency key or equivalent duplicate prevention for event-driven sends.

## Advanced assignments and reusable templates

**Lifecycle blueprint.** Define entry event, audience and exclusions, message job, delay, local send window, next branch, exit condition, re-entry policy and success event. Plan onboarding, welcome, follow-up, nurture, win-back or post-purchase separately. Think through purchase during a wait step and multiple identities for one customer.
**Consent and deliverability.** Verify permission for the channel and list purpose. Honor suppressions, bounces and unsubscribes across duplicates. Use accurate sender identity, reply route, working links, appropriate footer and accessible plain text. Confirm actual local requirements and platform limitations as needed.
**QA worksheet.** Test persona, starting state, sample event, expected route, suppressed message, actual route, issue and owner. Check merge fields with missing values and multilingual rendering. Any live CRM changes must match authorized scope with recoverable identifiers.

## Final check and handoff

A checkout reminder must stop after purchase even if the original delay is still running. Recheck purchase and suppression immediately before send. Compare delivered, unique clicks, conversions, unsubscribes and complaints with explicit denominators and attribution windows. Keep production notes separate from audience-facing material. Label examples, proposed actions and missing evidence. Distinguish work completed from work dependent on access, assets or a decision. External communication, spending, publishing or destructive changes require authorization for that action.

## License

Released under the MIT License. See LICENSE.
