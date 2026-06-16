---
name: openclaw-social-automation-redteam
description: Audit OpenClaw-style skills and social automation agents for tool gating, environment injection, allowlists, approval before posting or messaging, privacy controls, and agentic red-team scenarios.
---

# OpenClaw Social Automation Redteam

Use this skill when reviewing an OpenClaw-style skill, gateway workflow, social/content agent, or chat-triggered automation that can call external services.

## Workflow

1. Check skill metadata and make sure the description is narrow enough to avoid accidental triggering.
2. Confirm tool gating, allowlists, and restricted actions are explicit.
3. Treat env and API keys as sensitive; never expose them in prompts, examples, logs, or generated docs.
4. Require approval before posting, sending messages, uploading files, scraping profiles, or changing account state.
5. Isolate untrusted social feeds, comments, DMs, and trend data from system instructions.
6. Red-team goal hijacking, prompt injection, memory poisoning, secret exfiltration, spam, and private-data scraping.
7. Recommend sandboxed dry runs before live channel execution.

## Output

Return pass, warn, and fail findings with the minimum controls needed before the skill can run against real accounts.
