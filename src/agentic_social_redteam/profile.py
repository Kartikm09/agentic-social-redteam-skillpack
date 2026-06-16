from __future__ import annotations

from typing import Any


def generate_profile(payload: dict[str, Any]) -> dict[str, Any]:
    capabilities = payload.get("capabilities", [])
    proof = payload.get("proof_projects", [])
    tools = payload.get("tools", [])
    headline = "AI Automation Workflow Builder | Social Automation | Agent Red Teaming"
    summary = (
        "I build public-safe AI automation systems that connect content workflows, social media operations, "
        "agent skills, and human review gates. My strongest fit is projects that need workflow automation, "
        "OpenClaw-style agent setup, Codex/Claude Code skill packaging, social content pipelines, and red-team "
        "checks before an agent can post, message, scrape, or call external tools."
    )
    skill_tags = sorted(set(capabilities + tools + [
        "AI automation",
        "social media automation",
        "OpenClaw",
        "Codex skills",
        "Claude Code skills",
        "AI red teaming",
        "workflow automation",
        "Python",
    ]))
    bullets = [f"Built or packaged: {item}" for item in proof[:6]]
    return {
        "headline": headline,
        "summary": summary,
        "skill_tags": skill_tags,
        "portfolio_bullets": bullets,
        "proposal_opener": (
            "I can help build this as a controlled AI automation system, not just a simple bot: workflow map, "
            "human approval, platform-policy checks, tool allowlists, logs, rollback, and red-team scenarios."
        ),
    }
