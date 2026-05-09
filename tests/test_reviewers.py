"""Tests for individual reviewers."""

import unittest

from codeguardian.reviewers.security import SecurityReviewer
from codeguardian.reviewers.performance import PerformanceReviewer
from codeguardian.reviewers.style import StyleReviewer
from codeguardian.reviewers.code_quality import CodeQualityReviewer
from codeguardian.models.issue import Severity, Category


class TestSecurityReviewer(unittest.TestCase):
    """Test security reviewer."""

    def setUp(self):
        self.reviewer = SecurityReviewer()

    def test_hardcoded_api_key(self):
        """Test detection of hardcoded API keys."""
        file_data = {
            "raw_content": 'API_KEY = "sk-abcdefghijklmnopqrstuvwxyz123456"',
            "file_path": "test.py",
            "language": "python",
        }

        issues = self.reviewer.review(file_data, [file_data])
        self.assertTrue(any("API Key" in i.title for i in issues))

    def test_sql_injection(self):
        """Test detection of SQL injection."""
        file_data = {
            "raw_content": 'query = "SELECT * FROM users WHERE id = " + user_id',
            "file_path": "test.py",
            "language": "python",
        }

        issues = self.reviewer.review(file_data, [file_data])
        self.assertTrue(any("SQL Injection" in i.title for i in issues))

    def test_eval_usage(self):
        """Test detection of eval()."""
        file_data = {
            "raw_content": "eval(user_input)",
            "file_path": "test.py",
            "language": "python",
        }

        issues = self.reviewer.review(file_data, [file_data])
        self.assertTrue(any("eval()" in i.title for i in issues))


class TestPerformanceReviewer(unittest.TestCase):
    """Test performance reviewer."""

    def setUp(self):
        self.reviewer = PerformanceReviewer()

    def test_nested_loops(self):
        """Test detection of nested loops."""
        file_data = {
            "raw_content": """for i in range(10):
    for j in range(10):
        for k in range(10):
            print(i, j, k)
""",
            "file_path": "test.py",
            "language": "python",
        }

        issues = self.reviewer.review(file_data, [file_data])
        self.assertTrue(any("Nested" in i.title for i in issues))


class TestStyleReviewer(unittest.TestCase):
    """Test style reviewer."""

    def setUp(self):
        self.reviewer = StyleReviewer()

    def test_long_line(self):
        """Test detection of long lines."""
        file_data = {
            "raw_content": "x = \"" + "a" * 150 + "\"",
            "file_path": "test.py",
            "language": "python",
        }

        issues = self.reviewer.review(file_data, [file_data])
        self.assertTrue(any("Line Too Long" in i.title for i in issues))


class TestCodeQualityReviewer(unittest.TestCase):
    """Test code quality reviewer."""

    def setUp(self):
        self.reviewer = CodeQualityReviewer()

    def test_todo_comment(self):
        """Test detection of TODO comments."""
        file_data = {
            "raw_content": "# TODO: Fix this later",
            "file_path": "test.py",
            "language": "python",
        }

        issues = self.reviewer.review(file_data, [file_data])
        self.assertTrue(any("TODO" in i.title for i in issues))

    def test_bare_except(self):
        """Test detection of bare except."""
        file_data = {
            "raw_content": """try:
    something()
except:
    pass
""",
            "file_path": "test.py",
            "language": "python",
        }

        issues = self.reviewer.review(file_data, [file_data])
        self.assertTrue(any("Bare Except" in i.title for i in issues))


if __name__ == "__main__":
    unittest.main()
