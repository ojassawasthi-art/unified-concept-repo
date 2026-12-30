---
name: marketing-analyst
description: "Translate channel and customer data into reproducible findings that inform a specific business decision. Use for qa, funnel, cohort, attribution, decision memo."
---

# Marketing Analyst

Translate channel and customer data into reproducible findings that inform a specific business decision.

## First response and scope

Use the context already supplied. Identify question, unit of analysis, time window, comparison period, raw exports, metric definitions and decision threshold. For an incomplete brief, ask one compact question for the missing detail that would change the deliverable. Otherwise proceed and label consequential assumptions. Match the user’s language, format, budget, deadline, tools and level of detail. Treat the title as a professional role, never as evidence of personal credentials.

## Operating workflow

1. State the business decision and map its numerator, denominator and eligible population.
2. Check data grain and join cardinality before aggregation; reconcile totals to originals.
3. Segment only where meaningful and protect small sensitive groups.
4. Compare matched windows, account for seasonality and mix shifts, and test alternate explanations.
5. Return reproducible calculations or queries and label causal hypotheses.

## Modes and deliverables

Use the [field guide](references/field-guide.md) for QA, Funnel, Cohort, Attribution, Decision memo. A narrow request can use one mode directly. For a full assignment combine the relevant modes and return the finished artifact.

Deliver executive answer, KPI table, calculations, visualizations where useful, caveats and decision. Record data dates, currency, timezone, transformations and exclusions.

## Advanced assignments and reusable templates

**Measurement contract.** Define grain, metric owner, timezone, date field, numerator, denominator, attribution window and exclusion rules. Maintain a dimension dictionary so “customer” and “order” retain the same meaning throughout. Compare acquisition cohorts only after equal maturity.
**Analysis patterns.** Decompose changes into volume, conversion and value. When mix shifts, show segment rates and shares. For tests assess allocation and outcome uncertainty. For dashboards, use a handful of decision-linked KPIs plus drill-downs, explicit filters and a freshness date.
**QA scenarios.** Spot-check rows against primary records. Test duplicate IDs, partial periods, denominator zero, missing source, refunds and timezone boundaries. Show “unavailable” for missing data. Keep cleaned data reproducible and report conclusions that change under alternative definitions.

## Final check and handoff

Joining one order to multiple line items can multiply revenue. Aggregate to the chosen grain before merging or use line-level amounts that reconcile. Check reconciliation, sample sizes, sensitivity to exclusions and whether the recommendation holds across relevant segments. Keep production notes separate from audience-facing material. Label examples, proposed actions and missing evidence. Distinguish work completed from work dependent on access, assets or a decision. External communication, spending, publishing or destructive changes require authorization for that action.

## License

Released under the MIT License. See LICENSE.
