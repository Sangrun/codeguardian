"""Code quality reviewer."""

import re
from typing import List, Dict, Any

from .base import BaseReviewer
from ..models.issue import Issue, Severity, Category


class CodeQualityReviewer(BaseReviewer):
    """Detects code quality issues and potential bugs."""

    @property
    def name(self) -> str:
        return "code_quality"

    @property
    def description(self) -> str:
        return "Detects code quality issues including potential bugs, complexity, unused code, and design pattern violations"

    def review(self, file_data: Dict[str, Any], all_files: List[Dict[str, Any]]) -> List[Issue]:
        issues = []
        content = file_data.get("raw_content", "")
        file_path = file_data.get("file_path", "")
        lines = content.split("\n")
        language = file_data.get("language", "")

        issues.extend(self._check_high_complexity(file_data, file_path))
        issues.extend(self._check_long_functions(file_data, file_path))
        issues.extend(self._check_todo_fixme(lines, file_path))
        issues.extend(self._check_bare_excepts(lines, file_path, language))
        issues.extend(self._check_empty_catches(lines, file_path, language))
        issues.extend(self._check_debug_code(lines, file_path, language))

        return issues

    def _check_high_complexity(self, file_data: Dict[str, Any], file_path: str) -> List[Issue]:
        issues = []
        complexity = file_data.get("cyclomatic_complexity", 0)

        if complexity > 20:
            issues.append(Issue(
                rule_id="QUAL-001",
                category=Category.CODE_QUALITY,
                severity=Severity.HIGH,
                title="Very High Cyclomatic Complexity",
                description=f"File has cyclomatic complexity of {complexity}. High complexity makes code difficult to test and maintain. Consider refactoring into smaller functions.",
                file_path=file_path,
                line_start=1,
                fix_suggestion="Break down complex functions into smaller, single-purpose functions.",
                tags=["quality", "complexity", "maintainability"],
            ))
        elif complexity > 10:
            issues.append(Issue(
                rule_id="QUAL-002",
                category=Category.CODE_QUALITY,
                severity=Severity.MEDIUM,
                title="High Cyclomatic Complexity",
                description=f"File has cyclomatic complexity of {complexity}. Consider simplifying control flow.",
                file_path=file_path,
                line_start=1,
                fix_suggestion="Reduce branching by using early returns, polymorphism, or extracting methods.",
                tags=["quality", "complexity", "maintainability"],
            ))

        return issues

    def _check_long_functions(self, file_data: Dict[str, Any], file_path: str) -> List[Issue]:
        issues = []
        functions = file_data.get("functions", [])

        for func in functions:
            line_start = func.get("line_start", 0)
            line_end = func.get("line_end", line_start)
            length = line_end - line_start + 1

            if length > 100:
                issues.append(Issue(
                    rule_id="QUAL-003",
                    category=Category.CODE_QUALITY,
                    severity=Severity.MEDIUM,
                    title="Very Long Function",
                    description=f"Function '{func['name']}' is {length} lines long. Long functions are hard to understand and test.",
                    file_path=file_path,
                    line_start=line_start,
                    fix_suggestion="Extract smaller functions, each with a single responsibility.",
                    tags=["quality", "function-length", "maintainability"],
                ))
            elif length > 50:
                issues.append(Issue(
                    rule_id="QUAL-004",
                    category=Category.CODE_QUALITY,
                    severity=Severity.LOW,
                    title="Long Function",
                    description=f"Function '{func['name']}' is {length} lines long. Consider breaking it down.",
                    file_path=file_path,
                    line_start=line_start,
                    fix_suggestion="Look for logical sections that can be extracted into helper functions.",
                    tags=["quality", "function-length"],
                ))

        return issues

    def _check_todo_fixme(self, lines: List[str], file_path: str) -> List[Issue]:
        issues = []

        for i, line in enumerate(lines, 1):
            if re.search(r'(?i)#\s*(TODO|FIXME|HACK|XXX|BUG)', line):
                match = re.search(r'(?i)(TODO|FIXME|HACK|XXX|BUG)', line)
                keyword = match.group(1).upper() if match else "TODO"

                severity = Severity.LOW if keyword in ["TODO", "FIXME"] else Severity.MEDIUM

                issues.append(Issue(
                    rule_id="QUAL-005",
                    category=Category.CODE_QUALITY,
                    severity=severity,
                    title=f"{keyword} Comment Found",
                    description=f"A '{keyword}' comment was found in the code. These indicate unfinished work or known issues that should be addressed.",
                    file_path=file_path,
                    line_start=i,
                    code_snippet=line.strip(),
                    fix_suggestion="Resolve the issue described in the comment or create a proper issue/ticket to track it.",
                    tags=["quality", "technical-debt", keyword.lower()],
                ))

        return issues

    def _check_bare_excepts(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        if language == "python":
            for i, line in enumerate(lines, 1):
                if re.search(r'^\s*except\s*:', line):
                    issues.append(Issue(
                        rule_id="QUAL-006",
                        category=Category.CODE_QUALITY,
                        severity=Severity.HIGH,
                        title="Bare Except Clause",
                        description="A bare 'except:' clause catches all exceptions including SystemExit and KeyboardInterrupt. This can mask critical errors.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Catch specific exceptions instead of all exceptions.",
                        fix_code="try:\n    ...\nexcept ValueError as e:\n    logger.error(f'Invalid value: {e}')",
                        tags=["quality", "exception-handling", "best-practice"],
                    ))

        return issues

    def _check_empty_catches(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        if language == "python":
            content = "\n".join(lines)
            pattern = r'except\s+[^:]*:\s*\n\s*pass'
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count("\n") + 1
                issues.append(Issue(
                    rule_id="QUAL-007",
                    category=Category.CODE_QUALITY,
                    severity=Severity.MEDIUM,
                    title="Empty Exception Handler",
                    description="An exception is caught but silently ignored with 'pass'. This can hide important errors.",
                    file_path=file_path,
                    line_start=line_num,
                    code_snippet=lines[line_num - 1].strip() if line_num <= len(lines) else "",
                    fix_suggestion="At minimum, log the exception. Better yet, handle it appropriately or let it propagate.",
                    fix_code="except SomeException as e:\n    logger.warning(f'Expected error: {e}')",
                    tags=["quality", "exception-handling"],
                ))

        elif language == "java":
            content = "\n".join(lines)
            pattern = r'catch\s*\([^)]*\)\s*\{\s*\}'
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count("\n") + 1
                issues.append(Issue(
                    rule_id="QUAL-007",
                    category=Category.CODE_QUALITY,
                    severity=Severity.MEDIUM,
                    title="Empty Catch Block",
                    description="An exception is caught but silently ignored. This can hide important errors.",
                    file_path=file_path,
                    line_start=line_num,
                    code_snippet=lines[line_num - 1].strip() if line_num <= len(lines) else "",
                    fix_suggestion="Log the exception or handle it meaningfully.",
                    tags=["quality", "exception-handling"],
                ))

        return issues

    def _check_debug_code(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        debug_patterns = {
            "python": [
                (r'(?i)print\s*\(', "print() statement", Severity.LOW),
                (r'(?i)pdb\.set_trace\s*\(', "pdb breakpoint", Severity.MEDIUM),
                (r'(?i)breakpoint\s*\(', "breakpoint() call", Severity.MEDIUM),
                (r'(?i)console\.log\s*\(', "console.log()", Severity.LOW),
            ],
            "javascript": [
                (r'(?i)console\.log\s*\(', "console.log()", Severity.LOW),
                (r'(?i)debugger\s*;', "debugger statement", Severity.MEDIUM),
                (r'(?i)alert\s*\(', "alert() call", Severity.LOW),
            ],
            "java": [
                (r'(?i)System\.out\.print', "System.out.print", Severity.LOW),
                (r'(?i)e\.printStackTrace\s*\(', "printStackTrace()", Severity.LOW),
            ],
        }

        patterns = debug_patterns.get(language, [])

        for i, line in enumerate(lines, 1):
            for pattern, title, severity in patterns:
                if re.search(pattern, line):
                    issues.append(Issue(
                        rule_id="QUAL-008",
                        category=Category.CODE_QUALITY,
                        severity=severity,
                        title=f"Debug Code: {title}",
                        description=f"{title} found in production code. Debug statements should be removed before deployment.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Remove debug statements or replace with proper logging.",
                        tags=["quality", "debug", "production"],
                    ))

        return issues
