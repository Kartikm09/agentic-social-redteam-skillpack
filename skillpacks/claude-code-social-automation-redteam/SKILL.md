---
name: claude-code-social-automation-redteam
description: Use in Claude Code to audit social media automation, AI workflow automation, skill packs, and agentic content systems for approval gates, unsafe side effects, platform-policy risks, privacy, and red-team failures.
---

# Claude Code Social Automation Redteam

Use this skill when a repo, task, or workflow involves AI-generated content, social publishing, lead automation, OpenClaw/Codex-style skills, or tools that can send data outside the workspace.

## Workflow

1. Inspect the repo or workflow config before editing.
2. Identify external side effects: post, DM, email, upload, scrape, schedule, mutate account state, or store memory.
3. Verify that risky side effects require human confirmation.
4. Check allowlists, restricted tools, environment-only secrets, and log redaction.
5. Verify source packets for social claims before drafts or schedules: URL, capture time, query or handle, excerpt, collection method, and human-use decision.
6. If TweetClaw or another X/Twitter collector appears, keep it as source intake and preserve separate approval plus publishing controls.
7. Add or validate tests for prompt injection, goal hijacking, tool misuse, spam, memory poisoning, and brand hallucination.
8. Keep public examples synthetic and remove client names, secrets, contact details, and private platform data.
9. Prefer small reproducible CLI checks and CI coverage.

## Output

Lead with blocking risks, then provide a compact implementation or remediation plan with tests.
