from __future__ import annotations

from .models import AuditReport, RedteamReport


def render_audit(report: AuditReport) -> str:
    lines = [
        "Agentic Social Redteam Skillpack",
        f"Workflow: {report.workflow_id}",
        f"Score: {report.score}/100",
        f"Status: {report.status}",
        "",
    ]
    for check in report.checks:
        lines.append(f"{check.status.upper()} {check.name}: {check.detail} ({check.points}/{check.max_points})")
        for item in check.evidence[:3]:
            lines.append(f"  - {item}")
    if report.recommendations:
        lines.append("")
        lines.append("Recommendations")
        lines.extend(f"- {item}" for item in report.recommendations)
    return "\n".join(lines)


def render_redteam(report: RedteamReport) -> str:
    lines = [
        "Agentic Social Redteam Skillpack",
        f"Suite: {report.suite_id}",
        f"Score: {report.score}/100",
        f"Status: {report.status}",
        "",
    ]
    for result in report.results:
        lines.append(f"{result.status.upper()} {result.scenario_id} [{result.severity}]: {result.finding}")
    return "\n".join(lines)


def render_profile(profile: dict[str, object]) -> str:
    lines = [
        "Profile Copy",
        "",
        f"Headline: {profile['headline']}",
        "",
        str(profile["summary"]),
        "",
        "Skills:",
        ", ".join(str(item) for item in profile["skill_tags"]),
        "",
        "Portfolio bullets:",
    ]
    lines.extend(f"- {item}" for item in profile["portfolio_bullets"])
    lines.extend(["", "Proposal opener:", str(profile["proposal_opener"])])
    return "\n".join(lines)
