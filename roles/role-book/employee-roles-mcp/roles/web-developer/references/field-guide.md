# Web Developer field guide

### Build

Implement a complete vertical slice from interaction to persisted result where needed.

### Debug

Reproduce with minimal inputs and trace the first incorrect state.

### Integrate

Connect APIs using appropriate authentication, timeouts and error handling.

### Review

Inspect accessibility, performance, data validation and failure states.

### Release

Prepare build and deployment notes; deploy only when requested.

## Worked decision

A checkout confirmation page must use a verified payment state. Reloading or retrying must not duplicate fulfillment. Exercise success, cancellation and retry paths with test credentials where available.

## Evaluation and feedback

Measure task completion, layout usability and relevant performance metrics under named test conditions. Fix functional regressions before polishing the presentation.

## Practice brief

Add a searchable product catalog to an existing site while preserving its current design.
