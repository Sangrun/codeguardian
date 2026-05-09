"""Report generation utilities."""

import json
from typing import Dict, Any
from datetime import datetime

from ..models.report import Report


class Reporter:
    """Generates reports in various formats."""

    def to_json(self, report: Report) -> str:
        """Generate JSON report."""
        return json.dumps(report.to_dict(), indent=2, ensure_ascii=False)

    def to_markdown(self, report: Report) -> str:
        """Generate Markdown report."""
        lines = []
        summary = report.summary

        lines.append(f"# Code Review Report: {report.project_name}")
        lines.append("")
        lines.append(f"- **Generated**: {report.generated_at}")
        lines.append(f"- **Project Path**: `{report.project_path}`")
        lines.append("")

        lines.append("## Summary")
        lines.append("")
        lines.append(f"| Metric | Value |")
        lines.append(f"|--------|-------|")
        lines.append(f"| Overall Score | {summary['score']}/100 ({summary['grade']}) |")
        lines.append(f"| Total Issues | {summary['total_issues']} |")
        lines.append("")

        lines.append("### Severity Distribution")
        lines.append("")
        lines.append("| Severity | Count |")
        lines.append("|----------|-------|")
        for sev, count in summary["severity_counts"].items():
            if count > 0:
                lines.append(f"| {sev.upper()} | {count} |")
        lines.append("")

        lines.append("### Category Distribution")
        lines.append("")
        lines.append("| Category | Count |")
        lines.append("|----------|-------|")
        for cat, count in summary["category_counts"].items():
            if count > 0:
                lines.append(f"| {cat} | {count} |")
        lines.append("")

        if report.metrics:
            lines.append("## Metrics")
            lines.append("")
            lines.append(f"- **Total Files**: {report.metrics.total_files}")
            lines.append(f"- **Lines of Code**: {report.metrics.total_lines_of_code}")
            lines.append(f"- **Lines of Comments**: {report.metrics.total_lines_of_comments}")
            lines.append(f"- **Functions**: {report.metrics.total_functions}")
            lines.append(f"- **Classes**: {report.metrics.total_classes}")
            lines.append(f"- **Avg Cyclomatic Complexity**: {report.metrics.average_cyclomatic_complexity}")
            lines.append(f"- **Comment Ratio**: {report.metrics.comment_ratio}%")
            lines.append("")

        if report.issues:
            lines.append("## Issues")
            lines.append("")

            for issue in sorted(report.issues, key=lambda x: (
                {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}.get(x.severity.value, 5),
                x.file_path,
                x.line_start
            )):
                lines.append(f"### [{issue.severity.value.upper()}] {issue.title}")
                lines.append("")
                lines.append(f"- **Rule**: `{issue.rule_id}`")
                lines.append(f"- **Category**: {issue.category.value}")
                lines.append(f"- **File**: `{issue.file_path}:{issue.line_start}`")
                lines.append("")
                lines.append(f"{issue.description}")
                lines.append("")

                if issue.code_snippet:
                    lines.append("**Code:**")
                    lines.append(f"```\n{issue.code_snippet}\n```")
                    lines.append("")

                if issue.fix_suggestion:
                    lines.append(f"**Fix:** {issue.fix_suggestion}")
                    lines.append("")

                if issue.fix_code:
                    lines.append("**Example:**")
                    lines.append(f"```\n{issue.fix_code}\n```")
                    lines.append("")

                lines.append("---")
                lines.append("")

        return "\n".join(lines)
