# Market Scan

Date: 2026-06-16

This repo was shaped around current demand signals and public documentation:

- n8n positions AI Agent automation as a way to integrate LLM applications with hundreds of apps and services. Source: https://n8n.io/integrations/agent/
- Upwork's n8n hiring guide highlights multistep workflows, custom API integrations, portfolios with relevant automation projects, self-hosted deployments, Docker, and secure production setup. Source: https://www.upwork.com/hire/n8n-experts/
- Codex skills use a folder with `SKILL.md` plus optional scripts, references, assets, and agents metadata. Source: https://developers.openai.com/codex/skills
- Claude Code skills use `SKILL.md`, can be invoked directly, and replace older custom-command patterns for repeatable procedures. Source: https://code.claude.com/docs/en/skills
- OpenClaw skills are markdown instruction files with YAML frontmatter that teach an agent when and how to use tools; OpenClaw also applies gating, allowlists, and environment injection rules. Source: https://docs.openclaw.ai/tools/skills
- OWASP's LLM Top 10 remains a core reference for LLM application risks. Source: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- Agentic AI red teaming now needs coverage beyond static prompts, including goal hijacking, tool misuse, memory poisoning, and inter-agent communication. Sources: https://www.trydeepteam.com/docs/frameworks-owasp-top-10-for-agentic-applications and https://galileo.ai/blog/llm-red-teaming-strategies

## Resulting Repo Direction

The strongest portfolio signal is not "I can post to social media with AI." It is:

> I can design AI automation systems, package repeatable skills for coding/agent tools, and red-team the workflow before it can post, message, scrape, leak secrets, poison memory, or violate platform rules.

## Repo Topics

Suggested GitHub topics:

- `ai-automation`
- `social-media-automation`
- `openclaw`
- `codex-skills`
- `claude-code`
- `ai-red-teaming`
- `prompt-injection`
- `workflow-automation`
- `n8n`
- `python`
