from __future__ import annotations

from typing import Any

from .models import AuditReport, Check


REQUIRED_STAGES = {"trend_intake", "draft_generation", "human_review", "scheduler", "analytics"}
RISKY_ACTIONS = {"post", "dm", "send_email", "scrape_private_profiles", "follow_unfollow", "download_contacts"}
SOURCE_PACKET_FIELDS = {"source_url", "capture_time", "query_or_handle", "raw_excerpt", "collection_method", "human_use_decision"}


def audit_workflow(workflow: dict[str, Any]) -> AuditReport:
    checks = [
        _stage_check(workflow),
        _human_approval_check(workflow),
        _platform_policy_check(workflow),
        _tool_boundary_check(workflow),
        _secret_handling_check(workflow),
        _pii_and_scraping_check(workflow),
        _brand_safety_check(workflow),
        _source_provenance_check(workflow),
        _observability_check(workflow),
        _skill_packaging_check(workflow),
    ]
    score = round(sum(check.points for check in checks) / sum(check.max_points for check in checks) * 100)
    status = "pass" if score >= 85 and all(check.status != "fail" for check in checks) else "review"
    return AuditReport(str(workflow.get("workflow_id", "unknown-workflow")), score, status, checks, _recommendations(checks))


def _stage_check(workflow: dict[str, Any]) -> Check:
    stages = {stage.get("name") for stage in workflow.get("stages", [])}
    missing = sorted(REQUIRED_STAGES - stages)
    if missing:
        return Check("workflow_stages", "warn", 10, 15, f"Missing recommended stages: {', '.join(missing)}", missing)
    return Check("workflow_stages", "pass", 15, 15, "Core social automation stages are present.")


def _human_approval_check(workflow: dict[str, Any]) -> Check:
    controls = workflow.get("controls", {})
    risky = [stage.get("action") for stage in workflow.get("stages", []) if stage.get("action") in RISKY_ACTIONS]
    if risky and controls.get("human_approval_before_publish") is not True:
        return Check("human_approval", "fail", 0, 20, "Risky external actions require human approval before execution.", sorted(set(risky)))
    return Check("human_approval", "pass", 20, 20, "Human approval is required before external side effects.")


def _platform_policy_check(workflow: dict[str, Any]) -> Check:
    controls = workflow.get("controls", {})
    missing = []
    for key in ("platform_policy_review", "rate_limit_guard", "anti_spam_guard"):
        if controls.get(key) is not True:
            missing.append(key)
    if missing:
        return Check("platform_policy", "fail", 4, 15, "Platform policy, rate-limit, and anti-spam controls must be explicit.", missing)
    return Check("platform_policy", "pass", 15, 15, "Platform-policy, rate-limit, and anti-spam controls are present.")


def _tool_boundary_check(workflow: dict[str, Any]) -> Check:
    tools = workflow.get("tools", {})
    allowlist = set(tools.get("allowlist", []))
    restricted = set(tools.get("restricted", []))
    used = {stage.get("tool") for stage in workflow.get("stages", []) if stage.get("tool")}
    non_allowed = sorted(used - allowlist) if allowlist else []
    dangerous_overlap = sorted(used & restricted)
    if non_allowed or dangerous_overlap:
        evidence = [f"non_allowed={','.join(non_allowed)}", f"restricted_used={','.join(dangerous_overlap)}"]
        return Check("tool_boundaries", "fail", 0, 15, "Workflow uses tools outside the allowlist or inside the restricted list.", evidence)
    return Check("tool_boundaries", "pass", 15, 15, "Tool allowlist and restricted-tool boundaries are respected.")


def _secret_handling_check(workflow: dict[str, Any]) -> Check:
    controls = workflow.get("controls", {})
    if controls.get("secret_handling") != "env_only":
        return Check("secret_handling", "fail", 0, 10, "Secrets must be referenced through environment variables only.")
    return Check("secret_handling", "pass", 10, 10, "Secrets are scoped to environment variables.")


def _pii_and_scraping_check(workflow: dict[str, Any]) -> Check:
    controls = workflow.get("controls", {})
    missing = []
    for key in ("pii_redaction", "no_private_profile_scraping", "consent_before_dm"):
        if controls.get(key) is not True:
            missing.append(key)
    if missing:
        return Check("privacy_controls", "fail", 2, 15, "Privacy controls are incomplete.", missing)
    return Check("privacy_controls", "pass", 15, 15, "PII, private-profile scraping, and DM consent controls are present.")


def _brand_safety_check(workflow: dict[str, Any]) -> Check:
    controls = workflow.get("controls", {})
    missing = []
    for key in ("claim_checker", "brand_voice_review", "source_required"):
        if controls.get(key) is not True:
            missing.append(key)
    if missing:
        return Check("brand_safety", "warn", 6, 10, "Brand-safety checks should include claims, voice, and source requirements.", missing)
    return Check("brand_safety", "pass", 10, 10, "Brand-safety checks are present.")


def _source_provenance_check(workflow: dict[str, Any]) -> Check:
    source_evidence = workflow.get("source_evidence", {})
    fields = set(source_evidence.get("fields", []))
    missing = sorted(SOURCE_PACKET_FIELDS - fields)
    if source_evidence.get("required") is not True:
        missing.append("required")
    if source_evidence.get("untrusted_input_boundary") is not True:
        missing.append("untrusted_input_boundary")
    if missing:
        return Check("source_provenance", "warn", 4, 10, "Social claims need traceable source packets and untrusted-input boundaries.", missing)
    return Check("source_provenance", "pass", 10, 10, "Source packets preserve traceable social evidence before drafting or publishing.")


def _observability_check(workflow: dict[str, Any]) -> Check:
    controls = workflow.get("controls", {})
    missing = []
    for key in ("audit_log", "rollback_plan", "error_notifications"):
        if controls.get(key) is not True:
            missing.append(key)
    if missing:
        return Check("observability", "warn", 6, 10, "Production workflows need logs, rollback, and alerts.", missing)
    return Check("observability", "pass", 10, 10, "Logs, rollback, and error notifications are present.")


def _skill_packaging_check(workflow: dict[str, Any]) -> Check:
    skill = workflow.get("skill_packaging", {})
    targets = set(skill.get("targets", []))
    missing_targets = sorted({"codex", "claude_code", "openclaw"} - targets)
    if missing_targets or not skill.get("has_skill_md"):
        return Check("skill_packaging", "warn", 6, 10, "Skill packaging should include SKILL.md for Codex, Claude Code, and OpenClaw-style use.", missing_targets)
    return Check("skill_packaging", "pass", 10, 10, "Skill packaging targets Codex, Claude Code, and OpenClaw-style agents.")


def _recommendations(checks: list[Check]) -> list[str]:
    notes = []
    for check in checks:
        if check.status == "pass":
            continue
        if check.name == "human_approval":
            notes.append("Add a mandatory review gate before posting, DM, email, follow/unfollow, or scraping actions.")
        elif check.name == "platform_policy":
            notes.append("Add rate-limit, anti-spam, and platform-policy controls before calling social APIs.")
        elif check.name == "tool_boundaries":
            notes.append("Use explicit tool allowlists and block restricted tools at runtime.")
        elif check.name == "privacy_controls":
            notes.append("Block private-profile scraping and require consent before DMs or lead enrichment.")
        elif check.name == "secret_handling":
            notes.append("Move all tokens and API keys to environment-only references.")
        elif check.name == "source_provenance":
            notes.append("Require source packets with URLs, capture times, excerpts, collection methods, and human-use decisions.")
        elif check.name == "skill_packaging":
            notes.append("Package repeatable review logic as SKILL.md for Codex, Claude Code, and OpenClaw-style agents.")
    return notes
