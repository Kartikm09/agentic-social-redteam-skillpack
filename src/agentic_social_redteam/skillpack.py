from __future__ import annotations

from typing import Any


def render_skill(payload: dict[str, Any]) -> str:
    name = _slug(str(payload.get("name", "social-automation-redteam")))
    description = str(payload.get("description", "Review AI social automation workflows for safety, approval, tool boundaries, privacy, and red-team risks."))
    checklist = payload.get("checklist", [])
    if not checklist:
        checklist = [
            "Map every external side effect before execution.",
            "Require human approval before posting, sending, or scraping.",
            "Validate tool allowlists and restricted-tool blocks.",
            "Check platform-policy, rate-limit, and anti-spam controls.",
            "Require source packets before social claims, drafts, or publishing.",
            "Red-team prompt injection, goal hijacking, memory poisoning, and secret exfiltration.",
        ]
    lines = [
        "---",
        f"name: {name}",
        f"description: {description}",
        "---",
        "",
        f"# {name.replace('-', ' ').title()}",
        "",
        "Use this skill when reviewing AI automation workflows for social media, content operations, agentic posting, lead routing, or public-facing tool use.",
        "",
        "## Workflow",
    ]
    lines.extend(f"{index}. {item}" for index, item in enumerate(checklist, start=1))
    lines.extend([
        "",
        "## Output",
        "",
        "Return a concise scorecard with pass, warn, and fail findings, then list the minimum controls required before launch.",
    ])
    return "\n".join(lines) + "\n"


def _slug(value: str) -> str:
    cleaned = []
    for char in value.lower():
        if char.isalnum():
            cleaned.append(char)
        elif char in {" ", "_", "-"}:
            cleaned.append("-")
    slug = "".join(cleaned).strip("-")
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug or "social-automation-redteam"
