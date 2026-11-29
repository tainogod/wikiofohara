# Math and statistics for AI and security

> **Last updated:** 2026-11-29 08:23 UTC

You do not need every theorem before building, but a few ideas make claims easier to test.

- **Linear algebra:** vectors represent features or embeddings; matrices transform them. A dot product measures one kind of alignment.
- **Calculus:** derivatives describe how an output changes; gradients guide many optimization methods.
- **Probability:** models uncertainty. Conditional probability asks how a belief changes given evidence.
- **Statistics:** estimates patterns from samples while accounting for variation and bias.
- **Information theory:** entropy measures uncertainty; related ideas help describe compression and prediction.

## A security example

Suppose an alerting system catches 90% of real incidents but also flags 1% of harmless events. If incidents are rare, many alerts may still be false positives. You need the base rate, not just sensitivity, to estimate the chance an alert indicates an incident.

## A model example

An embedding maps text into vectors. Nearby vectors may represent semantically similar passages, but closeness alone does not prove that a passage is true, authorized, or useful for the user's question.

**Practice:** For any reported percentage, ask for the denominator, sampling method, uncertainty, and population it applies to.

[← Index](../README.md) · [Research methods →](research-methods.md)
