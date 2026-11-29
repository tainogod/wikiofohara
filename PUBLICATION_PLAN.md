# Wiki of Ohara publication plan

> **Last updated:** 2026-11-29 08:34 UTC

**Requested cadence, updated 2026-11-28.** Publish five articles each hour for ten days. Include at least 15 articles each day on agents, agentic AI, personal agents, MCP, AI training, context engineering, prompt engineering, AI threats and vulnerabilities, and documented real-world attacks. A complete ten-day block contains 240 hourly batches and 1,200 articles. The earlier request specified ten articles per day after that block. The newer requirement of 15 articles per day takes precedence through 2026-12-31. The number of later daily batches depends on the activation date.

**Current execution state.** This file records the request and article requirements. It does not schedule a task or attest that future articles have been written, checked, or published.

## Audience and voice

Write for practitioners who use GitHub and work with software, infrastructure, IT security, and AI in real environments. Use direct explanations, concrete scenarios, commands when appropriate, and specific actions a reader can verify. Use Sean Oriyano's public writing as a voice reference while independently validating every technical claim. Do not copy sentences from source material.

## Common article structure

1. Title, subject, scope, last source check, and review status.
2. Precise definition and why the subject matters in practice.
3. Architecture, mechanism, or workflow explained step by step.
4. Original diagram, chart, or screenshot where it improves understanding. Include alt text and provenance.
5. Reproducible example, with exact environment and expected result when commands are provided.
6. Security considerations, failure modes, limitations, and relevant alternatives.
7. Related wiki articles, with links checked at publication time.
8. APA 7 in-text citations and a matching reference list based on checked primary sources.
9. Editorial record with commands run, source editions, remaining uncertainties, and reviewer.

Tool entries also require cost and licensing, supported platforms, installation, basic usage, options, support resources, version history, and vendor security bulletin links. Use [the tool template](templates/software-tool.md) and [the editorial standard](EDITORIAL.md).

## Publication gate

Before an article is published as reviewed, verify its source-to-claim mapping, originality, commands and calculations, figure rights, links, and APA references. Record the reviewer and date. If an item is pending, label the article as a researched draft. Never fill a quota by presenting an unchecked draft as validated.

The ten-day hourly phase alone requests 1,200 articles. Each needs research, original writing, citations, illustrations where useful, and technical review. Record missed batches and publish complete articles as soon as they pass the gate.

## Initial article queue

The first volume can expand the existing overview pages into full reference articles. Priority subjects are authentication, authorization, DNS, TCP and TLS, Linux processes, Windows services, cloud identity, backups and restoration, threat modeling, incident evidence, model evaluation, embeddings, retrieval access control, agent tool permissions, model supply chains, and prompt injection testing. Each title should have a narrow scope and at least two useful links to existing wiki articles before assignment.

## Schedule specification for a future scheduler

Use the user's America/Los_Angeles time zone. Record the activation timestamp when the automation is actually created. Run an hourly batch of five articles until exactly ten days after activation. Ensure at least 15 of each day's articles cover the named AI subjects. Then run a daily batch of 15 through December 31, 2026. Stop automatically on January 1, 2027. Log each batch with its due time, titles, source and review status, published commit, and any shortfall. Avoid duplicate titles and recheck security bulletins at publication time.

Use [the after action report template](templates/after-action-report.md) for real incidents. Distinguish confirmed exploitation from a disclosed proof of concept, and distinguish documented impact from plausible impact.
