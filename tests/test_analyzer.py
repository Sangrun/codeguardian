"""Tests for the analyzer."""

import unittest
from pathlib import Path

from codeguardian.core.analyzer import Analyzer
from codeguardian.models.issue import Severity, Category


class TestAnalyzer(unittest.TestCase):
    """Test cases for the analyzer."""

    def setUp(self):
        self.analyzer = Analyzer()
        self.sample_project = Path(__file__).parent.parent / "examples" / "sample_project"

    def test_analyze_sample_project(self):
        """Test analyzing the sample project."""
        report = self.analyzer.analyze(str(self.sample_project), "sample_project")

        self.assertEqual(report.project_name, "sample_project")
        self.assertIsNotNone(report.metrics)
        self.assertGreater(report.metrics.total_files, 0)
        self.assertGreater(len(report.issues), 0)

    def test_report_summary(self):
        """Test report summary generation."""
        report = self.analyzer.analyze(str(self.sample_project))

        self.assertIn("total_issues", report.summary)
        self.assertIn("severity_counts", report.summary)
        self.assertIn("score", report.summary)
        self.assertIn("grade", report.summary)

        self.assertGreaterEqual(report.summary["score"], 0)
        self.assertLessEqual(report.summary["score"], 100)

    def test_security_issues_found(self):
        """Test that security issues are detected."""
        report = self.analyzer.analyze(str(self.sample_project))

        security_issues = [i for i in report.issues if i.category == Category.SECURITY]
        self.assertGreater(len(security_issues), 0)

        critical_issues = [i for i in security_issues if i.severity == Severity.CRITICAL]
        self.assertGreater(len(critical_issues), 0)

    def test_performance_issues_found(self):
        """Test that performance issues are detected."""
        report = self.analyzer.analyze(str(self.sample_project))

        perf_issues = [i for i in report.issues if i.category == Category.PERFORMANCE]
        self.assertGreater(len(perf_issues), 0)

    def test_style_issues_found(self):
        """Test that style issues are detected."""
        report = self.analyzer.analyze(str(self.sample_project))

        style_issues = [i for i in report.issues if i.category == Category.STYLE]
        self.assertGreater(len(style_issues), 0)

    def test_code_quality_issues_found(self):
        """Test that code quality issues are detected."""
        report = self.analyzer.analyze(str(self.sample_project))

        quality_issues = [i for i in report.issues if i.category == Category.CODE_QUALITY]
        self.assertGreater(len(quality_issues), 0)

    def test_architecture_issues_found(self):
        """Test that architecture issues are detected."""
        report = self.analyzer.analyze(str(self.sample_project))

        arch_issues = [i for i in report.issues if i.category == Category.ARCHITECTURE]
        self.assertGreater(len(arch_issues), 0)


if __name__ == "__main__":
    unittest.main()
