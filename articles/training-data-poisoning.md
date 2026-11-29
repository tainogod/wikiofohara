# Training data poisoning

> **Last updated:** 2026-11-29 13:34 UTC

> **Article status:** Researched draft · **Scope:** malicious alteration of data used to train or adapt an AI model · **Sources checked:** 2026-11-29 · **Technical review:** pending

**Training data poisoning** is an attempt to change a model's learned behavior by placing or altering examples in data used during training or later adaptation. The attack surface includes public web content, third-party datasets, labels, annotations, and local fine-tuning corpora. Its goal differs from prompt injection: poisoned training data can change model behavior after training, while prompt injection tries to redirect a model through material it processes at use time (Vassilev et al., 2025).

## Background and terminology

A training pipeline does more than download text. It selects sources, snapshots or fetches content, labels or filters examples, deduplicates, mixes data, and trains or fine-tunes a model. A poisoning opportunity exists where an adversary can influence an input and the pipeline trusts it as representative data. The attacker may seek a targeted wrong answer, a hidden trigger, degraded performance, or a broader shift in model behavior. Whether a small number of examples succeeds depends on the objective, data mixture, training procedure, and evaluation method; no universal threshold proves safety (Vassilev et al., 2025).

Research by Carlini and colleagues (2023) examined ways mutable web content and time-limited edits could enter web-scale datasets. Their paper is a **research demonstration and feasibility analysis**, not evidence that a named production model was compromised through the described route. That distinction matters when a practitioner turns a published attack study into a risk statement.

## Mechanism

The causal chain has four boundaries. First, an attacker controls or changes a candidate source. Second, a collection process selects and captures it. Third, dataset preparation keeps the example and assigns any labels or metadata. Fourth, training gives that example enough influence for the attack objective to appear in model behavior. A source review that sees one version of a page while a later dataset consumer downloads another creates a provenance gap. So does a dataset assembled from contributions whose review history is not preserved (Carlini et al., 2023).

```mermaid
flowchart TD
  A["Attacker-controlled source"] --> B["Collection and snapshot"]
  B --> C["Filtering and labeling"]
  C --> D["Training or fine-tuning"]
  D --> E["Behavioral evaluation"]
```

*Figure 1. Original data-poisoning pathway. Alt text: source content passes through collection, preparation, training, and evaluation; each transition can lose provenance. Provenance: original diagram informed by Carlini et al. (2023) and Vassilev et al. (2025).*

## Applications and worked example

Imagine a team fine-tunes an internal support model on a shared repository of troubleshooting documents. A contributor changes a small group of examples so that one product error is repeatedly paired with the wrong diagnosis. The team should retain the source commit, review history, data snapshot digest, and training-run manifest. It should compare behavior on a held-out test set containing that error and neighboring errors, then inspect whether the result is isolated or part of normal model variance. This is a hypothetical defensive investigation; it does not claim a successful attack or provide a payload.

Practical controls include versioned datasets, source identity, immutable snapshots, review of high-impact contributions, outlier inspection, and evaluations designed around plausible attacker goals. A clean data lineage lets the team remove suspect examples and retrain or compare checkpoints. None of these controls alone establishes that a dataset is free of poisoning (Vassilev et al., 2025).

## Failure modes, tradeoffs, and open questions

Automated filters may miss subtle examples or remove legitimate rare cases. A valid source license and a stable URL say nothing about the truth of a label. A successful test on one model scale or training setup may not generalize to another. Likewise, the absence of a visible trigger in a small evaluation set cannot rule out a targeted behavioral change.

The defender must separate **source compromise**, **dataset inclusion**, and **measured model effect**. A suspicious web page proves only possible exposure; a dataset record proves inclusion; a controlled model comparison supports a behavioral claim. Reporting should state which stage was actually observed and avoid calling a researcher demonstration a confirmed attack on a production service (Carlini et al., 2023; Vassilev et al., 2025).

## Operational verification

A training team can test its controls with a benign, labeled canary dataset in a staging pipeline. The test should establish whether source identifiers and content digests survive ingestion, whether a changed source creates a new snapshot, and whether reviewers can identify who accepted a contribution. A second run can omit the canary and compare model behavior on a fixed evaluation set, while recording the model seed and training configuration. A difference is a measurement to investigate, not automatic proof of malicious influence. Teams should also inspect high-impact examples manually, especially those that repeatedly pair a rare trigger with one response. These are proposed defensive checks and were not executed for this article. The evidence record should state which datasets, checkpoints, and evaluation questions were covered, leaving other data and behaviors as explicit unknowns.

## Related articles

- [AI training pipeline](ai-training-pipeline.md)
- [AI threat modeling](ai-threat-modeling.md)
- [Prompt injection](prompt-injection.md)

## References

Carlini, N., Jagielski, M., Choquette-Choo, C. A., Paleka, D., Pearce, W., Anderson, H., Terzis, A., Thomas, K., & Tramèr, F. (2023). *Poisoning web-scale training datasets is practical*. arXiv. https://arxiv.org/abs/2302.10149

Vassilev, A., Oprea, A., Fordyce, A., Anderson, H., Davies, X., & Hamin, M. (2025). *Adversarial machine learning: A taxonomy and terminology of attacks and mitigations* (NIST AI 100-2e2025). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-2e2025

## Editorial and verification record

The primary research paper and NIST taxonomy were checked on 2026-11-29. The repository scenario and diagram are original illustrations. No dataset was inspected and no training run was performed. Markdown structure and internal links were checked automatically; independent technical review is pending.
