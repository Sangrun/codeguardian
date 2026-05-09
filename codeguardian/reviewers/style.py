"""Code style and convention reviewer."""

import re
from typing import List, Dict, Any

from .base import BaseReviewer
from ..models.issue import Issue, Severity, Category


class StyleReviewer(BaseReviewer):
    """Checks code style and naming conventions."""

    @property
    def name(self) -> str:
        return "style"

    @property
    def description(self) -> str:
        return "Checks code style, naming conventions, line length, and documentation coverage"

    def review(self, file_data: Dict[str, Any], all_files: List[Dict[str, Any]]) -> List[Issue]:
        issues = []
        content = file_data.get("raw_content", "")
        file_path = file_data.get("file_path", "")
        lines = content.split("\n")
        language = file_data.get("language", "")

        issues.extend(self._check_line_length(lines, file_path))
        issues.extend(self._check_naming_conventions(lines, file_path, language))
        issues.extend(self._check_trailing_whitespace(lines, file_path))
        issues.extend(self._check_docstrings(lines, file_path, language, file_data))
        issues.extend(self._check_import_style(lines, file_path, language))

        return issues

    def _check_line_length(self, lines: List[str], file_path: str) -> List[Issue]:
        issues = []
        MAX_LENGTH = 120

        for i, line in enumerate(lines, 1):
            if len(line) > MAX_LENGTH:
                issues.append(Issue(
                    rule_id="STYLE-001",
                    category=Category.STYLE,
                    severity=Severity.LOW,
                    title="Line Too Long",
                    description=f"Line exceeds {MAX_LENGTH} characters ({len(line)} chars). Long lines reduce readability.",
                    file_path=file_path,
                    line_start=i,
                    code_snippet=line[:100] + "..." if len(line) > 100 else line.strip(),
                    fix_suggestion="Break the line into multiple lines or use intermediate variables.",
                    tags=["style", "readability"],
                ))

        return issues

    def _check_naming_conventions(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        if language == "python":
            for i, line in enumerate(lines, 1):
                class_match = re.search(r'^class\s+([a-z][a-zA-Z0-9_]*)', line)
                if class_match:
                    issues.append(Issue(
                        rule_id="STYLE-002",
                        category=Category.STYLE,
                        severity=Severity.LOW,
                        title="Class Name Not PascalCase",
                        description=f"Class '{class_match.group(1)}' should use PascalCase (start with uppercase).",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Rename the class to start with an uppercase letter.",
                        tags=["style", "naming", "pep8"],
                    ))

                func_match = re.search(r'^\s*def\s+([A-Z][a-zA-Z0-9_]*)\s*\(', line)
                if func_match:
                    issues.append(Issue(
                        rule_id="STYLE-003",
                        category=Category.STYLE,
                        severity=Severity.LOW,
                        title="Function Name Not snake_case",
                        description=f"Function '{func_match.group(1)}' should use snake_case (lowercase with underscores).",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Rename the function to use lowercase with underscores.",
                        tags=["style", "naming", "pep8"],
                    ))

                const_match = re.search(r'^([a-z][a-zA-Z0-9_]*)\s*=\s*[A-Z0-9]', line)
                if const_match and line.strip().startswith(const_match.group(1)):
                    issues.append(Issue(
                        rule_id="STYLE-004",
                        category=Category.STYLE,
                        severity=Severity.INFO,
                        title="Constant Not UPPER_CASE",
                        description=f"Constant '{const_match.group(1)}' should use UPPER_CASE naming.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Rename the constant to use all uppercase letters.",
                        tags=["style", "naming", "pep8"],
                    ))

        elif language == "javascript":
            for i, line in enumerate(lines, 1):
                const_match = re.search(r'(?:const|let|var)\s+([A-Z][a-zA-Z0-9_]*)\s*=', line)
                if const_match and not re.search(r'(?:const|let|var)\s+([A-Z_][A-Z0-9_]*)\s*=', line):
                    issues.append(Issue(
                        rule_id="STYLE-005",
                        category=Category.STYLE,
                        severity=Severity.INFO,
                        title="Variable Name Not camelCase",
                        description=f"Variable '{const_match.group(1)}' should use camelCase.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Rename the variable to use camelCase.",
                        tags=["style", "naming"],
                    ))

        return issues

    def _check_trailing_whitespace(self, lines: List[str], file_path: str) -> List[Issue]:
        issues = []

        for i, line in enumerate(lines, 1):
            if line.endswith(" ") or line.endswith("\t"):
                issues.append(Issue(
                    rule_id="STYLE-006",
                    category=Category.STYLE,
                    severity=Severity.INFO,
                    title="Trailing Whitespace",
                    description="Line contains trailing whitespace characters.",
                    file_path=file_path,
                    line_start=i,
                    code_snippet=line.strip() or "(empty line)",
                    fix_suggestion="Remove trailing whitespace from the end of the line.",
                    tags=["style", "whitespace"],
                ))

        return issues

    def _check_docstrings(self, lines: List[str], file_path: str, language: str, file_data: Dict[str, Any]) -> List[Issue]:
        issues = []

        if language == "python":
            functions = file_data.get("functions", [])
            classes = file_data.get("classes", [])

            for func in functions:
                if func["name"].startswith("_"):
                    continue

                line_idx = func["line_start"] - 1
                if line_idx + 1 >= len(lines):
                    continue

                next_line = lines[line_idx + 1].strip()
                if not (next_line.startswith('"""') or next_line.startswith("'''")):
                    issues.append(Issue(
                        rule_id="STYLE-007",
                        category=Category.STYLE,
                        severity=Severity.LOW,
                        title="Missing Function Docstring",
                        description=f"Function '{func['name']}' is missing a docstring.",
                        file_path=file_path,
                        line_start=func["line_start"],
                        code_snippet=lines[line_idx].strip(),
                        fix_suggestion="Add a docstring describing the function's purpose, parameters, and return value.",
                        fix_code='def my_function():\n    """Brief description.\n    \n    Returns:\n        Description of return value.\n    """',
                        tags=["style", "documentation", "docstring"],
                    ))

            for cls in classes:
                line_idx = cls["line_start"] - 1
                if line_idx + 1 >= len(lines):
                    continue

                next_line = lines[line_idx + 1].strip()
                if not (next_line.startswith('"""') or next_line.startswith("'''")):
                    issues.append(Issue(
                        rule_id="STYLE-008",
                        category=Category.STYLE,
                        severity=Severity.LOW,
                        title="Missing Class Docstring",
                        description=f"Class '{cls['name']}' is missing a docstring.",
                        file_path=file_path,
                        line_start=cls["line_start"],
                        code_snippet=lines[line_idx].strip(),
                        fix_suggestion="Add a docstring describing the class's purpose.",
                        tags=["style", "documentation", "docstring"],
                    ))

        return issues

    def _check_import_style(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        if language == "python":
            wildcard_imports = []
            for i, line in enumerate(lines, 1):
                if re.search(r'^from\s+\S+\s+import\s+\*', line):
                    wildcard_imports.append((i, line.strip()))

            for line_num, line_content in wildcard_imports:
                issues.append(Issue(
                    rule_id="STYLE-009",
                    category=Category.STYLE,
                    severity=Severity.MEDIUM,
                    title="Wildcard Import",
                    description="Wildcard imports (from module import *) make it unclear which names are in the namespace and can lead to naming conflicts.",
                    file_path=file_path,
                    line_start=line_num,
                    code_snippet=line_content,
                    fix_suggestion="Import only the specific names you need.",
                    fix_code="from module import specific_function, AnotherClass",
                    tags=["style", "imports", "best-practice"],
                ))

        return issues
