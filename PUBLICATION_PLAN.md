# Wiki of Ohara publication plan

**Requested cadence, recorded 2026-11-28.** Publish ten articles each hour for ten days, followed by ten each day through 2026-12-31. A complete ten-day block contains 240 hourly batches and 2,400 articles. The remaining calendar interval contains approximately 23 daily batches and 230 articles, depending on the exact start time and time zone.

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

The requested volume is more than 2,600 deep articles by year end. Each needs research, original writing, citations, illustrations where useful, and technical review. The cadence therefore depends on sustained editorial and reviewer capacity. When capacity is lower than the requested batch, publish the completed reviewed articles and report the shortfall. Keep a separate draft queue for research in progress.

## Initial article queue

The first volume can expand the existing overview pages into full reference articles. Priority subjects are authentication, authorization, DNS, TCP and TLS, Linux processes, Windows services, cloud identity, backups and restoration, threat modeling, incident evidence, model evaluation, embeddings, retrieval access control, agent tool permissions, model supply chains, and prompt injection testing. Each title should have a narrow scope and at least two useful links to existing wiki articles before assignment.

## Schedule specification for a future scheduler

Use the user's America/Los_Angeles time zone. Record the activation timestamp when the automation is actually created. Run an hourly batch of ten articles until exactly ten days after activation. Run a daily batch of ten at a fixed local hour after that through December 31, 2026. Stop automatically on January 1, 2027. Log each batch with its due time, titles, source and review status, published commit, and any shortfall. Avoid duplicate titles and recheck security bulletins at publication time.

