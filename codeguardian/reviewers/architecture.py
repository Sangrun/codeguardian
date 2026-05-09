"""Architecture analysis reviewer."""

from typing import List, Dict, Any, Set
from collections import defaultdict

from .base import BaseReviewer
from ..models.issue import Issue, Severity, Category


class ArchitectureReviewer(BaseReviewer):
    """Analyzes code architecture and detects structural issues."""

    @property
    def name(self) -> str:
        return "architecture"

    @property
    def description(self) -> str:
        return "Analyzes project architecture including circular dependencies, god classes, and module coupling"

    def review(self, file_data: Dict[str, Any], all_files: List[Dict[str, Any]]) -> List[Issue]:
        issues = []
        file_path = file_data.get("file_path", "")

        issues.extend(self._check_god_class(file_data, file_path))
        issues.extend(self._check_file_size(file_data, file_path))

        return issues

    def review_all(self, scan_result: Dict[str, Any]) -> List[Issue]:
        all_issues = []
        all_files = scan_result.get("files", [])

        all_issues.extend(self._check_circular_dependencies(scan_result))
        all_issues.extend(self._check_orphan_files(all_files))

        for file_data in all_files:
            try:
                issues = self.review(file_data, all_files)
                all_issues.extend(issues)
            except Exception:
                continue

        return all_issues

    def _check_circular_dependencies(self, scan_result: Dict[str, Any]) -> List[Issue]:
        issues = []
        imports = scan_result.get("imports", {})

        dependency_graph = defaultdict(set)
        for file_path, file_imports in imports.items():
            for imp in file_imports:
                for other_file, other_imports in imports.items():
                    if other_file == file_path:
                        continue
                    other_module = other_file.replace("/", ".").replace("\\", ".")
                    other_name = other_file.split("/")[-1].split("\\")[-1].replace(".py", "").replace(".js", "").replace(".java", "").replace(".go", "")

                    if imp == other_name or imp.startswith(other_module):
                        dependency_graph[file_path].add(other_file)

        def find_cycles(graph: Dict[str, Set[str]], start: str, visited: Set[str], path: List[str]) -> List[List[str]]:
            cycles = []
            if start in path:
                cycle_start = path.index(start)
                cycles.append(path[cycle_start:] + [start])
                return cycles

            if start in visited:
                return []

            visited.add(start)
            path.append(start)

            for neighbor in graph.get(start, set()):
                cycles.extend(find_cycles(graph, neighbor, visited, path))

            path.pop()
            return cycles

        found_cycles = set()
        for file_path in dependency_graph:
            cycles = find_cycles(dependency_graph, file_path, set(), [])
            for cycle in cycles:
                cycle_key = tuple(sorted(cycle[:-1]))
                if cycle_key not in found_cycles and len(cycle) > 2:
                    found_cycles.add(cycle_key)
                    issues.append(Issue(
                        rule_id="ARCH-001",
                        category=Category.ARCHITECTURE,
                        severity=Severity.HIGH,
                        title="Circular Dependency Detected",
                        description=f"Circular dependency detected between files: {' -> '.join(cycle)}. Circular dependencies make code harder to understand, test, and maintain.",
                        file_path=cycle[0],
                        line_start=1,
                        fix_suggestion="Break the cycle by extracting shared code into a separate module or using dependency inversion.",
                        tags=["architecture", "circular-dependency", "coupling"],
                        meta={"cycle": cycle},
                    ))

        return issues

    def _check_god_class(self, file_data: Dict[str, Any], file_path: str) -> List[Issue]:
        issues = []
        functions = file_data.get("functions", [])
        classes = file_data.get("classes", [])
        lines_of_code = file_data.get("lines_of_code", 0)

        if len(functions) > 20 and len(classes) <= 1:
            issues.append(Issue(
                rule_id="ARCH-002",
                category=Category.ARCHITECTURE,
                severity=Severity.MEDIUM,
                title="God Module/File",
                description=f"File contains {len(functions)} functions but only {len(classes)} class. This suggests the file has too many responsibilities (God Object anti-pattern).",
                file_path=file_path,
                line_start=1,
                fix_suggestion="Split the file into multiple modules, each with a single responsibility.",
                tags=["architecture", "god-object", "single-responsibility"],
            ))

        for cls in classes:
            class_funcs = [f for f in functions if f.get("line_start", 0) > cls.get("line_start", 0)]
            if len(class_funcs) > 15:
                issues.append(Issue(
                    rule_id="ARCH-003",
                    category=Category.ARCHITECTURE,
                    severity=Severity.MEDIUM,
                    title="God Class",
                    description=f"Class '{cls['name']}' appears to have too many methods ({len(class_funcs)}+). Consider splitting into smaller, focused classes.",
                    file_path=file_path,
                    line_start=cls["line_start"],
                    fix_suggestion="Apply the Single Responsibility Principle. Extract related methods into separate classes.",
                    tags=["architecture", "god-class", "single-responsibility"],
                ))

        return issues

    def _check_file_size(self, file_data: Dict[str, Any], file_path: str) -> List[Issue]:
        issues = []
        lines_of_code = file_data.get("lines_of_code", 0)

        if lines_of_code > 1000:
            issues.append(Issue(
                rule_id="ARCH-004",
                category=Category.ARCHITECTURE,
                severity=Severity.MEDIUM,
                title="Very Large File",
                description=f"File has {lines_of_code} lines. Large files are difficult to navigate, understand, and maintain.",
                file_path=file_path,
                line_start=1,
                fix_suggestion="Split the file into smaller, cohesive modules.",
                tags=["architecture", "file-size", "maintainability"],
            ))
        elif lines_of_code > 500:
            issues.append(Issue(
                rule_id="ARCH-005",
                category=Category.ARCHITECTURE,
                severity=Severity.LOW,
                title="Large File",
                description=f"File has {lines_of_code} lines. Consider breaking it into smaller files.",
                file_path=file_path,
                line_start=1,
                fix_suggestion="Extract related functionality into separate files.",
                tags=["architecture", "file-size"],
            ))

        return issues

    def _check_orphan_files(self, all_files: List[Dict[str, Any]]) -> List[Issue]:
        issues = []

        all_imports = set()
        for file_data in all_files:
            for imp in file_data.get("imports", []):
                all_imports.add(imp)

        for file_data in all_files:
            file_path = file_data.get("file_path", "")
            file_name = file_path.split("/")[-1].split("\\")[-1]
            module_name = file_name.replace(".py", "").replace(".js", "").replace(".java", "").replace(".go", "")

            is_imported = any(imp == module_name or imp.endswith("." + module_name) for imp in all_imports)
            is_entry_point = file_name in ["main.py", "app.py", "index.js", "server.js", "main.java"]

            if not is_imported and not is_entry_point and len(all_files) > 5:
                issues.append(Issue(
                    rule_id="ARCH-006",
                    category=Category.ARCHITECTURE,
                    severity=Severity.INFO,
                    title="Potentially Unused File",
                    description=f"File '{file_path}' does not appear to be imported by any other file in the project.",
                    file_path=file_path,
                    line_start=1,
                    fix_suggestion="Verify if the file is needed. If not, remove it to reduce maintenance burden.",
                    tags=["architecture", "dead-code", "cleanup"],
                ))

        return issues
