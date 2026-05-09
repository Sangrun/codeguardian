"""Performance optimization reviewer."""

import re
from typing import List, Dict, Any

from .base import BaseReviewer
from ..models.issue import Issue, Severity, Category


class PerformanceReviewer(BaseReviewer):
    """Detects performance issues in code."""

    @property
    def name(self) -> str:
        return "performance"

    @property
    def description(self) -> str:
        return "Detects performance issues including nested loops, N+1 queries, memory leaks, and blocking calls"

    def review(self, file_data: Dict[str, Any], all_files: List[Dict[str, Any]]) -> List[Issue]:
        issues = []
        content = file_data.get("raw_content", "")
        file_path = file_data.get("file_path", "")
        lines = content.split("\n")
        language = file_data.get("language", "")

        issues.extend(self._check_nested_loops(lines, file_path))
        issues.extend(self._check_n_plus_one(lines, file_path, language))
        issues.extend(self._check_memory_leaks(lines, file_path, language))
        issues.extend(self._check_blocking_calls(lines, file_path, language))
        issues.extend(self._check_inefficient_operations(lines, file_path, language))

        return issues

    def _check_nested_loops(self, lines: List[str], file_path: str) -> List[Issue]:
        issues = []
        loop_stack = []

        loop_patterns = [
            r'^\s*for\s+',
            r'^\s*while\s+',
        ]

        for i, line in enumerate(lines, 1):
            indent = len(line) - len(line.lstrip())

            while loop_stack and loop_stack[-1]["indent"] >= indent:
                loop_stack.pop()

            for pattern in loop_patterns:
                if re.search(pattern, line):
                    loop_stack.append({"line": i, "indent": indent})

                    if len(loop_stack) >= 3:
                        issues.append(Issue(
                            rule_id="PERF-001",
                            category=Category.PERFORMANCE,
                            severity=Severity.HIGH,
                            title="Deeply Nested Loops",
                            description=f"Detected {len(loop_stack)} levels of nested loops. Time complexity is O(n^{len(loop_stack)}), which can cause severe performance degradation with large datasets.",
                            file_path=file_path,
                            line_start=i,
                            code_snippet=line.strip(),
                            fix_suggestion="Consider using more efficient algorithms, data structures, or database operations to avoid deep nesting.",
                            tags=["performance", "complexity", "nested-loops"],
                        ))
                    elif len(loop_stack) == 2:
                        issues.append(Issue(
                            rule_id="PERF-002",
                            category=Category.PERFORMANCE,
                            severity=Severity.MEDIUM,
                            title="Nested Loops Detected",
                            description="Two levels of nested loops detected. Time complexity is O(n^2). Consider optimizing with hash maps or database queries.",
                            file_path=file_path,
                            line_start=i,
                            code_snippet=line.strip(),
                            fix_suggestion="Use a dictionary/hash map for O(1) lookups instead of nested iteration.",
                            tags=["performance", "complexity", "nested-loops"],
                        ))
                    break

        return issues

    def _check_n_plus_one(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        if language == "python":
            n_plus_one_patterns = [
                r'for\s+\w+\s+in\s+\w+.*:\s*\n.*\.(get|filter|all|objects\.get)',
                r'for\s+\w+\s+in\s+\w+.*:\s*\n.*\.query',
            ]
        elif language in ["javascript", "typescript"]:
            n_plus_one_patterns = [
                r'for\s*\(.*\)\s*\{.*\n.*\.findOne',
                r'for\s*\(.*\)\s*\{.*\n.*\.query',
            ]
        else:
            n_plus_one_patterns = []

        content = "\n".join(lines)
        for pattern in n_plus_one_patterns:
            for match in re.finditer(pattern, content, re.MULTILINE):
                line_num = content[:match.start()].count("\n") + 1
                issues.append(Issue(
                    rule_id="PERF-003",
                    category=Category.PERFORMANCE,
                    severity=Severity.HIGH,
                    title="Potential N+1 Query Problem",
                    description="Database query detected inside a loop. This causes N+1 queries (1 for the list + N for each item), severely impacting performance.",
                    file_path=file_path,
                    line_start=line_num,
                    code_snippet=lines[line_num - 1].strip() if line_num <= len(lines) else "",
                    fix_suggestion="Use JOIN/fetch_related/eager loading to fetch all related data in a single query.",
                    fix_code="# Django: Use select_related or prefetch_related\nusers = User.objects.prefetch_related('posts').all()",
                    tags=["performance", "database", "n-plus-one"],
                ))

        return issues

    def _check_memory_leaks(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        leak_patterns = {
            "python": [
                (r'(?i)global\s+\w+', "Global variable modification", Severity.MEDIUM),
                (r'(?i)@lru_cache\s*\(\s*\)', "Unbounded LRU cache", Severity.MEDIUM),
                (r'(?i)self\.[\w_]+\s*=\s*\[\]', "List accumulation in class", Severity.LOW),
            ],
            "javascript": [
                (r'(?i)setInterval\s*\(', "Unclosed setInterval", Severity.HIGH),
                (r'(?i)addEventListener\s*\(', "Potential event listener leak", Severity.MEDIUM),
                (r'(?i)global\.[\w_]+\s*=', "Global variable assignment", Severity.LOW),
            ],
            "java": [
                (r'(?i)static\s+.*List\s*<.*>', "Static collection", Severity.MEDIUM),
                (r'(?i)ThreadLocal', "ThreadLocal without remove()", Severity.MEDIUM),
            ],
        }

        patterns = leak_patterns.get(language, [])

        for i, line in enumerate(lines, 1):
            for pattern, title, severity in patterns:
                if re.search(pattern, line):
                    issues.append(Issue(
                        rule_id="PERF-004",
                        category=Category.PERFORMANCE,
                        severity=severity,
                        title=f"Potential Memory Leak: {title}",
                        description=f"{title} can cause memory to grow unbounded over time.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Ensure proper cleanup, use bounded collections, or remove references when no longer needed.",
                        tags=["performance", "memory-leak", "memory"],
                    ))

        return issues

    def _check_blocking_calls(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        blocking_patterns = {
            "python": [
                (r'(?i)time\.sleep\s*\(', "time.sleep() in async context", Severity.MEDIUM),
                (r'(?i)requests\.(get|post|put|delete)', "Synchronous HTTP request", Severity.MEDIUM),
                (r'(?i)open\s*\([^)]*\)[^,]*\.read\s*\(', "Synchronous file read", Severity.LOW),
            ],
            "javascript": [
                (r'(?i)fs\.readFileSync', "Synchronous file read", Severity.MEDIUM),
                (r'(?i)fs\.writeFileSync', "Synchronous file write", Severity.MEDIUM),
                (r'(?i)child_process\.execSync', "Synchronous process execution", Severity.HIGH),
            ],
            "java": [
                (r'(?i)Thread\.sleep', "Thread.sleep()", Severity.LOW),
                (r'(?i)\.join\s*\(', "Thread join without timeout", Severity.LOW),
            ],
        }

        patterns = blocking_patterns.get(language, [])

        for i, line in enumerate(lines, 1):
            for pattern, title, severity in patterns:
                if re.search(pattern, line):
                    issues.append(Issue(
                        rule_id="PERF-005",
                        category=Category.PERFORMANCE,
                        severity=severity,
                        title=f"Blocking Call: {title}",
                        description=f"{title} blocks the execution thread. In async/concurrent contexts, this reduces throughput.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Use async/await equivalents or run blocking operations in a thread pool.",
                        tags=["performance", "blocking", "async"],
                    ))

        return issues

    def _check_inefficient_operations(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        inefficient_patterns = {
            "python": [
                (r'\blist\s*\(\s*range\s*\(', "list(range()) in Python 3", Severity.LOW),
                (r'\+\s*\blist\b|\blist\b\s*\+', "List concatenation in loop", Severity.MEDIUM),
                (r'\.append\s*\(.*\)\s*in\s+.*for', "List append in loop comprehension", Severity.LOW),
            ],
            "javascript": [
                (r'\.forEach\s*\(.*push', "push inside forEach", Severity.LOW),
                (r'JSON\.parse\s*\(\s*JSON\.stringify', "Deep clone with JSON", Severity.LOW),
            ],
        }

        patterns = inefficient_patterns.get(language, [])

        for i, line in enumerate(lines, 1):
            for pattern, title, severity in patterns:
                if re.search(pattern, line):
                    issues.append(Issue(
                        rule_id="PERF-006",
                        category=Category.PERFORMANCE,
                        severity=severity,
                        title=f"Inefficient Operation: {title}",
                        description=f"{title} is inefficient and can be optimized.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Use more efficient data structures or built-in methods.",
                        tags=["performance", "inefficient"],
                    ))

        return issues
