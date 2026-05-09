"""Repository scanner and parser."""

import os
from pathlib import Path
from typing import List, Dict, Any, Optional

from ..parsers.base import BaseParser
from ..parsers.python_parser import PythonParser
from ..parsers.javascript_parser import JavaScriptParser
from ..parsers.java_parser import JavaParser
from ..parsers.go_parser import GoParser
from ..models.metrics import FileMetrics, ProjectMetrics


class RepositoryScanner:
    """Scans a code repository and extracts structured information."""

    IGNORE_DIRS = {
        ".git", ".svn", ".hg", "node_modules", "venv", ".venv",
        "env", "__pycache__", ".pytest_cache", "dist", "build",
        ".idea", ".vscode", "target", "bin", "obj", ".gradle",
        "vendor", "coverage", "htmlcov", ".tox", ".eggs",
    }

    IGNORE_FILES = {
        ".gitignore", ".gitattributes", ".DS_Store",
        "package-lock.json", "yarn.lock", "Pipfile.lock",
        ".env", ".env.local", ".env.production",
    }

    def __init__(self):
        self.parsers: Dict[str, BaseParser] = {}
        self._register_parsers()

    def _register_parsers(self):
        for parser_class in [PythonParser, JavaScriptParser, JavaParser, GoParser]:
            parser = parser_class()
            for ext in parser.supported_extensions:
                self.parsers[ext] = parser

    def scan(self, path: str) -> Dict[str, Any]:
        """Scan repository and return parsed data."""
        repo_path = Path(path).resolve()
        files_data = []
        all_imports = {}

        for file_path in self._walk_files(repo_path):
            rel_path = str(file_path.relative_to(repo_path))
            content = file_path.read_text(encoding="utf-8", errors="ignore")
            ext = file_path.suffix.lower()

            if ext in self.parsers:
                parser = self.parsers[ext]
                parsed = parser.parse(content, rel_path)
                parsed["raw_content"] = content
                files_data.append(parsed)
                all_imports[rel_path] = parsed.get("imports", [])

        return {
            "project_path": str(repo_path),
            "files": files_data,
            "imports": all_imports,
        }

    def _walk_files(self, repo_path: Path) -> List[Path]:
        """Walk repository and yield code files."""
        files = []
        for root, dirs, filenames in os.walk(repo_path):
            dirs[:] = [d for d in dirs if d not in self.IGNORE_DIRS]

            for filename in filenames:
                if filename in self.IGNORE_FILES:
                    continue

                file_path = Path(root) / filename
                if file_path.suffix.lower() in self.parsers:
                    files.append(file_path)

        return sorted(files)

    def calculate_metrics(self, scan_result: Dict[str, Any]) -> ProjectMetrics:
        """Calculate project-wide metrics from scan result."""
        metrics = ProjectMetrics()
        total_complexity = 0
        complexity_count = 0

        for file_data in scan_result.get("files", []):
            file_path = file_data["file_path"]
            language = file_data.get("language", "unknown")

            fm = FileMetrics(
                file_path=file_path,
                language=language,
                lines_of_code=file_data.get("lines_of_code", 0),
                lines_of_comments=file_data.get("lines_of_comments", 0),
                blank_lines=file_data.get("blank_lines", 0),
                functions=len(file_data.get("functions", [])),
                classes=len(file_data.get("classes", [])),
                cyclomatic_complexity=file_data.get("cyclomatic_complexity", 0),
                cognitive_complexity=file_data.get("cognitive_complexity", 0),
                import_count=len(file_data.get("imports", [])),
            )

            metrics.file_metrics[file_path] = fm
            metrics.total_files += 1
            metrics.total_lines_of_code += fm.lines_of_code
            metrics.total_lines_of_comments += fm.lines_of_comments
            metrics.total_functions += fm.functions
            metrics.total_classes += fm.classes
            metrics.languages[language] = metrics.languages.get(language, 0) + 1

            if fm.cyclomatic_complexity > 0:
                total_complexity += fm.cyclomatic_complexity
                complexity_count += 1

            if fm.cyclomatic_complexity > metrics.max_cyclomatic_complexity:
                metrics.max_cyclomatic_complexity = fm.cyclomatic_complexity

        if complexity_count > 0:
            metrics.average_cyclomatic_complexity = round(
                total_complexity / complexity_count, 2
            )

        if metrics.total_lines_of_code > 0:
            metrics.comment_ratio = round(
                metrics.total_lines_of_comments / metrics.total_lines_of_code * 100, 2
            )

        return metrics
