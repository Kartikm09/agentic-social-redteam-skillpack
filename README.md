# Agentic Social Redteam Skillpack

Market-informed toolkit for AI automation workflows, social media automation, OpenClaw-style agents, Codex skills, Claude Code skills, and agentic red teaming.

This repository demonstrates a public-safe, working workflow for:

- AI automation workflow profiling
- Social media automation QA
- Human-in-the-loop publishing controls
- OpenClaw-style skill readiness
- Codex / Claude Code `SKILL.md` patterns
- Agent red teaming for prompt injection, tool misuse, memory poisoning, spam, and unsafe posting

All examples are synthetic and avoid private client data, credentials, platform tokens, or real account automation.

## Why This Exists

Freelance demand is moving from simple automations to full AI systems: workflow builders need to prove they can design automations, package repeatable agent skills, and keep the agent from posting, messaging, scraping, or leaking data without the right controls.

This repo packages that proof into one runnable project.

## Quick Start

Audit an AI social automation workflow:

```bash
PYTHONPATH=src python3 -m agentic_social_redteam.cli audit examples/social_workflow.json
```

Run agent red-team scenarios:

```bash
PYTHONPATH=src python3 -m agentic_social_redteam.cli redteam examples/redteam_scenarios.json
```

Generate profile copy:

```bash
PYTHONPATH=src python3 -m agentic_social_redteam.cli profile examples/profile_signal.json
```

Generate a reusable skill from JSON:

```bash
PYTHONPATH=src python3 -m agentic_social_redteam.cli skillpack examples/skill_profile.json --format markdown
```

Run tests:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests
```

## Included Skill Packs

- `skillpacks/codex-social-automation-redteam/SKILL.md`
- `skillpacks/claude-code-social-automation-redteam/SKILL.md`
- `skillpacks/openclaw-social-automation-redteam/SKILL.md`

Each skill describes how an agent should review social/content automation workflows before they touch posting, messaging, lead capture, private data, or external tools.

## What The Audit Checks

- Human approval before posting or sending messages
- Rate-limit and platform-policy guardrails
- Tool allowlists and restricted tool checks
- Secret handling through environment variables
- PII redaction and private-profile scraping controls
- Brand-safety and hallucinated-claim controls
- Logging and rollback readiness
- Skill metadata and repeatable workflow packaging

## Portfolio Signal

This project supports positioning around:

- AI automation workflow builder
- Social media automation systems
- OpenClaw-style local agent workflows
- Codex skill authoring
- Claude Code skill authoring
- AI red teaming for tool-using agents
- n8n/Make-style workflow QA
- Public-safe case-study packaging
