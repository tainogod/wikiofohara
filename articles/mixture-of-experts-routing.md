# How Mixture of Experts Routing Changes Model Capacity and Inference

*Sparse expert selection expands parameter capacity while making token assignment, load balance, communication, and deployment behavior central engineering concerns.*

**By Wiki of Ohara Editorial · Published December 8, 2026, 12:16 a.m. PST**

![A token passes through router scores to chosen expert computation and a merged layer output](../media/diagrams/mixture-of-experts-routing-feature.svg)

*Figure 1. Conditional activation changes work per token without erasing stored expert weights. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual synthesis of GShard and Switch Transformer.*

A mixture of experts, or MoE, replaces some dense transformer sublayers with multiple expert networks and a router that assigns tokens to them. The appeal is conditional computation: a model can contain more parameters than it activates for one token. That statement is architectural, not a guarantee that a deployed service becomes cheaper or faster. Router behavior, memory placement, communication, and batching determine the practical result (Lepikhin et al., 2020; Fedus et al., 2022).

An expert is usually a learned feed-forward component, not an independently reasoning agent with a human domain specialty. The router produces scores and selects experts according to a rule such as top one, top two, or expert choice. Different rules change how much computation each token receives and how crowded each expert becomes. The word “expert” describes a component in a trained network; it does not prove interpretable specialization.

This article traces the history from GShard through Switch Transformer and expert-choice routing, then explains token capacity, training stability, and serving constraints. Its examples are conceptual calculations drawn from the cited papers, not measurements of a model deployment. Primary papers were checked on December 8, 2026. No weights, accelerator cluster, or latency benchmark were tested for this entry.

## Trace the Shift from Dense Layers to Sparse Experts

In a dense transformer feed-forward block, every token passes through the same parameters. An MoE block instead offers several parameter sets and activates only a selected subset for each token. The rest of the transformer can remain dense. This permits parameter capacity to grow without multiplying every token’s feed-forward operations by the full expert count, although embedding, attention, and routing costs remain (Lepikhin et al., 2020).

GShard demonstrated sparsely activated experts in a multilingual translation setting and emphasized the systems work needed to distribute them. It used routing and auxiliary mechanisms to avoid assigning nearly all tokens to a few experts. Switch Transformer simplified the routing path to one expert per token and examined scale, training stability, and transfer. These are distinct research systems, not interchangeable product versions (Fedus et al., 2022).

Expert Choice Routing later reversed the assignment viewpoint: experts choose tokens up to a fixed capacity instead of tokens always choosing a fixed number of experts. As a result, a token can receive a variable number of experts while each expert has a bounded batch. The paper reports gains in its own experimental setup; its comparisons should not be generalized to every architecture, workload, or accelerator without replication (Zhou et al., 2022).

## Follow a Token Through Router and Capacity Limits

A router computes a score over available experts for each token. Under top-one routing, it sends a token to the highest-scoring expert. Top-two sends it to two, increasing expert computation and potential communication while offering another path for specialization. The selected outputs are returned and combined according to the layer design. The choice is made per routed token and layer, so a prompt is not assigned permanently to one expert.

Capacity limits prevent one expert from receiving an unbounded number of tokens in a batch. If many tokens target the same expert, an implementation must handle overflow through dropping, padding, rerouting, or another documented policy. Such a policy affects model quality and reproducibility, not just hardware utilization. A fictional batch of one hundred tokens and ten equally sized experts averages ten tokens per expert, but a real router need not produce that balance.

Load-balancing losses and router regularization encourage traffic distribution during training. They introduce an optimization tradeoff because the main task objective may prefer a skewed assignment. Expert-choice routing makes the expert capacity explicit while allowing token fan-out to vary. Engineers comparing implementations should inspect the actual overflow policy, auxiliary losses, and logging; a label such as “MoE” does not specify them (Lepikhin et al., 2020; Zhou et al., 2022).

![Top one top two and expert choice assign tokens differently while capacity bounds expert batches](../media/diagrams/mixture-of-experts-routing-mechanism.svg)

*Figure 2. Expert capacity and overflow policy shape training and serving behavior. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual comparison based on Fedus et al. and Zhou et al..*

## Separate Parameter Count from Work per Token

MoE parameter count includes all experts even though only selected ones are active for a token. Active parameter count is therefore a different quantity from total stored weights. A model card reporting only total parameters can mislead comparisons of compute, memory footprint, and throughput. Likewise, equal active parameters do not imply equal output quality because training data, expert design, attention, and optimization differ.

Sparse computation can reduce feed-forward work relative to activating every expert, but it does not remove memory or networking costs. Weights for all experts may need to reside across devices, and token dispatch can involve all-to-all communication. Small batches can leave experts underused; large batches can create contention or overflow. Latency is shaped by the slowest participating stage, not merely the arithmetic count for a selected token.

At inference, a service may need to hold many expert weights even when each request touches only a few. Caching, quantization, expert placement, and batching policies can alter the cost profile. Their effects must be measured on the intended hardware and traffic distribution. The research papers establish mechanisms and experimental findings, while this article makes no claim about a particular commercial model’s unpublished routing design.

## Identify Reliability and Security Boundaries

Routing behavior can vary by token and context. A failure in one expert shard or a degraded interconnect can affect requests unevenly, making incident diagnosis harder than a single dense layer failure. Operators need per-expert traffic, overflow, dispatch latency, and error metrics where the serving stack exposes them. Those metrics are operational observations; they do not reveal a semantic “specialty” without further analysis.

An MoE model is still subject to prompt injection, data leakage, and model supply-chain risks. Sparse routing is not itself a security boundary between tenants or users. If a serving system mixes customer traffic in batches, isolation must come from its data handling, access controls, and tested runtime properties. Do not infer safety from the fact that separate experts exist inside one model.

Published research primarily evaluates training and benchmark behavior, not a universal failure envelope for production systems. Router collapse, uneven load, and overflow are important design concerns, yet their frequency depends on implementation and workload. A deployment review should ask for measured worst-case latency, capacity policy, model provenance, and rollback plan. This article did not independently test any of those properties.

![MoE evaluation connects representative workload quality tail latency and expert load observations](../media/diagrams/mixture-of-experts-routing-decision.svg)

*Figure 3. Total parameter count alone cannot establish deployment value. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original evaluation workflow informed by cited primary papers.*

## Compare Designs with a Reproducible Evaluation

Begin with a workload that reflects actual input lengths, languages, and concurrency. Record total weights, active experts per token, batch policy, accelerator memory, dispatch traffic, and token overflow. Then compare quality, first-token latency, steady-state throughput, and tail latency under the same conditions. A single headline parameter number is insufficient for an engineering choice.

For a research comparison, specify whether routing is token-choice top one, token-choice top two, expert choice, or another rule. Note expert capacity and any auxiliary balancing losses. Reproduce the paper’s metric only if its dataset, preprocessing, model scale, and hardware conditions are available. Otherwise present the result as the authors’ report and distinguish it from local measurement.

When evaluating a model offered through an API, router details may be undisclosed. In that case, benchmark observable quality and service behavior without claiming hidden architecture. The source review here checked the GShard, Switch Transformer, and Expert Choice papers for the mechanisms described. No model weights, inference endpoint, or cluster instrumentation were examined; independent technical review remains pending.

## What's Next?

Treat MoE as a routing and systems design, not a shortcut from a large parameter count to superior performance. Identify the selection rule, expert capacity, overflow handling, and memory placement before interpreting a model specification. A paper result is a starting point for a workload-specific test, not a production service-level promise.

A useful next exercise is a controlled comparison between a dense baseline and an MoE implementation with matched quality goals. Record both compute and operational costs, including tail latency and expert imbalance. If routing is opaque, state that limit plainly and evaluate the system through observable outcomes.

## Related Articles

- [Transformer architecture](transformer-architecture.md) — distinct related scope.

- [Model inference serving](inference-performance.md) — distinct related scope.

- [AI model evaluation](model-evaluation-practice.md) — distinct related scope.

## Sources and References

Lepikhin, D., Lee, H., Xu, Y., Chen, D., Firat, O., Huang, Y., Krikun, M., Shazeer, N., & Chen, Z. (2020). *GShard: Scaling giant models with conditional computation and automatic sharding*. arXiv. https://arxiv.org/abs/2006.16668

Fedus, W., Zoph, B., & Shazeer, N. (2022). *Switch transformers: Scaling to trillion parameter models with simple and efficient sparsity*. Journal of Machine Learning Research, 23(120), 1–39. https://jmlr.org/papers/v23/21-0998.html

Zhou, Y., Lei, T., Liu, H., Du, N., Huang, Y., Zhao, V., Dai, A. M., Chen, Z., Le, Q. V., & Laudon, J. (2022). *Mixture-of-experts with expert choice routing*. Advances in Neural Information Processing Systems, 35. https://arxiv.org/abs/2202.09368

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
