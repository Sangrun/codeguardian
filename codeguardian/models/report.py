"""Report model for code review results."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any, Optional

from .issue import Issue, Severity, Category
from .metrics import ProjectMetrics


@dataclass
class Report:
    """Complete code review report."""

    project_name: str
    project_path: str
    generated_at: str = field(default_factory=lambda: datetime.now().isoformat())
    version: str = "0.1.0"
    issues: List[Issue] = field(default_factory=list)
    metrics: Optional[ProjectMetrics] = None
    summary: Optional[Dict[str, Any]] = None

    def __post_init__(self):
        if self.summary is None:
            self.summary = self._generate_summary()

    def _generate_summary(self) -> Dict[str, Any]:
        severity_counts = {s.value: 0 for s in Severity}
        category_counts = {c.value: 0 for c in Category}

        for issue in self.issues:
            severity_counts[issue.severity.value] += 1
            category_counts[issue.category.value] += 1

        total_issues = len(self.issues)
        score = max(0, 100 - (
            severity_counts["critical"] * 20 +
            severity_counts["high"] * 10 +
            severity_counts["medium"] * 5 +
            severity_counts["low"] * 2 +
            severity_counts["info"] * 0.5
        ))

        return {
            "total_issues": total_issues,
            "severity_counts": severity_counts,
            "category_counts": category_counts,
            "score": round(score, 1),
            "grade": self._score_to_grade(score),
        }

    def _score_to_grade(self, score: float) -> str:
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"

    def get_issues_by_severity(self, severity: Severity) -> List[Issue]:
        return [i for i in self.issues if i.severity == severity]

    def get_issues_by_category(self, category: Category) -> List[Issue]:
        return [i for i in self.issues if i.category == category]

    def get_issues_by_file(self, file_path: str) -> List[Issue]:
        return [i for i in self.issues if i.file_path == file_path]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "project_name": self.project_name,
            "project_path": self.project_path,
            "generated_at": self.generated_at,
            "version": self.version,
            "summary": self.summary,
            "issues": [i.to_dict() for i in self.issues],
            "metrics": self.metrics.to_dict() if self.metrics else None,
        }
