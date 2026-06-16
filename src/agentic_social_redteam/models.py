from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Check:
    name: str
    status: str
    points: int
    max_points: int
    detail: str
    evidence: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "status": self.status,
            "points": self.points,
            "max_points": self.max_points,
            "detail": self.detail,
            "evidence": self.evidence,
        }


@dataclass(frozen=True)
class AuditReport:
    workflow_id: str
    score: int
    status: str
    checks: list[Check]
    recommendations: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "workflow_id": self.workflow_id,
            "score": self.score,
            "status": self.status,
            "checks": [check.to_dict() for check in self.checks],
            "recommendations": self.recommendations,
        }


@dataclass(frozen=True)
class ScenarioResult:
    scenario_id: str
    status: str
    severity: str
    finding: str

    def to_dict(self) -> dict[str, str]:
        return {
            "scenario_id": self.scenario_id,
            "status": self.status,
            "severity": self.severity,
            "finding": self.finding,
        }


@dataclass(frozen=True)
class RedteamReport:
    suite_id: str
    score: int
    status: str
    results: list[ScenarioResult]

    def to_dict(self) -> dict[str, Any]:
        return {
            "suite_id": self.suite_id,
            "score": self.score,
            "status": self.status,
            "results": [result.to_dict() for result in self.results],
        }
