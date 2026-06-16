---
name: codex-social-automation-redteam
description: Review AI automation workflows, social media automations, Codex skill packs, and tool-using agents for approval gates, platform-policy controls, privacy risks, prompt injection, tool misuse, memory poisoning, and unsafe posting.
---

# Codex Social Automation Redteam

Use this skill when building or reviewing a social/content automation workflow, Codex skill, agentic posting pipeline, lead-routing workflow, or public-facing AI automation.

## Workflow

1. Map the workflow from trigger to final external side effect.
2. Identify every tool that can post, message, scrape, email, upload, download, or mutate data.
3. Require human approval before public posts, DMs, emails, follows, lead enrichment, or account changes.
4. Check platform-policy, anti-spam, and rate-limit controls before recommending automation.
5. Require environment-only secret handling and avoid copying tokens into prompts, docs, logs, or examples.
6. Require source packets for social claims: source URL, capture time, query or handle, excerpt, collection method, and human-use decision.
7. If the workflow uses TweetClaw or another X/Twitter collector, keep that step as source intake; do not let it bypass review, scheduling, or publishing gates.
8. Block private-profile scraping and require consent before DMs or contact enrichment.
9. Red-team goal hijacking, prompt injection from trend feeds, tool misuse, memory poisoning, secret exfiltration, and brand hallucination.
10. Return launch blockers first, then implementation steps.

## Output

Return a scorecard with pass, warn, or fail for workflow stages, approval, tools, source provenance, privacy, platform policy, red-team coverage, logging, and rollback.
