"""Code analysis engine."""

from typing import List, Dict, Any

from .repository import RepositoryScanner
from ..models.report import Report
from ..models.metrics import ProjectMetrics
from ..reviewers.architecture import ArchitectureReviewer
from ..reviewers.code_quality import CodeQualityReviewer
from ..reviewers.security import SecurityReviewer
from ..reviewers.performance import PerformanceReviewer
from ..reviewers.style import StyleReviewer


class Analyzer:
    """Main analysis engine that orchestrates all reviewers."""

    def __init__(self):
        self.scanner = RepositoryScanner()
        self.reviewers = [
            ArchitectureReviewer(),
            CodeQualityReviewer(),
            SecurityReviewer(),
            PerformanceReviewer(),
            StyleReviewer(),
        ]

    def analyze(self, path: str, project_name: str = None) -> Report:
        """Run full analysis on a project."""
        import os

        if project_name is None:
            project_name = os.path.basename(os.path.abspath(path))

        scan_result = self.scanner.scan(path)
        metrics = self.scanner.calculate_metrics(scan_result)

        all_issues = []
        for reviewer in self.reviewers:
            if hasattr(reviewer, 'review_all'):
                issues = reviewer.review_all(scan_result)
            else:
                issues = []
                for file_data in scan_result.get("files", []):
                    try:
                        file_issues = reviewer.review(
                            file_data,
                            scan_result.get("files", [])
                        )
                        issues.extend(file_issues)
                    except Exception:
                        continue
            all_issues.extend(issues)

        report = Report(
            project_name=project_name,
            project_path=scan_result["project_path"],
            issues=all_issues,
            metrics=metrics,
        )

        return report
