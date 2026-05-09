"""Metrics model for code analysis."""

from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class FileMetrics:
    """Metrics for a single file."""

    file_path: str
    language: str
    lines_of_code: int = 0
    lines_of_comments: int = 0
    blank_lines: int = 0
    functions: int = 0
    classes: int = 0
    average_function_length: float = 0.0
    max_function_length: int = 0
    cyclomatic_complexity: int = 0
    max_cyclomatic_complexity: int = 0
    cognitive_complexity: int = 0
    import_count: int = 0
    dependency_count: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "file_path": self.file_path,
            "language": self.language,
            "lines_of_code": self.lines_of_code,
            "lines_of_comments": self.lines_of_comments,
            "blank_lines": self.blank_lines,
            "functions": self.functions,
            "classes": self.classes,
            "average_function_length": self.average_function_length,
            "max_function_length": self.max_function_length,
            "cyclomatic_complexity": self.cyclomatic_complexity,
            "max_cyclomatic_complexity": self.max_cyclomatic_complexity,
            "cognitive_complexity": self.cognitive_complexity,
            "import_count": self.import_count,
            "dependency_count": self.dependency_count,
        }


@dataclass
class ProjectMetrics:
    """Aggregated metrics for the entire project."""

    total_files: int = 0
    total_lines_of_code: int = 0
    total_lines_of_comments: int = 0
    total_functions: int = 0
    total_classes: int = 0
    languages: Dict[str, int] = field(default_factory=dict)
    file_metrics: Dict[str, FileMetrics] = field(default_factory=dict)
    average_cyclomatic_complexity: float = 0.0
    max_cyclomatic_complexity: int = 0
    comment_ratio: float = 0.0
    duplicate_lines: int = 0
    duplicate_ratio: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_files": self.total_files,
            "total_lines_of_code": self.total_lines_of_code,
            "total_lines_of_comments": self.total_lines_of_comments,
            "total_functions": self.total_functions,
            "total_classes": self.total_classes,
            "languages": self.languages,
            "file_metrics": {
                k: v.to_dict() for k, v in self.file_metrics.items()
            },
            "average_cyclomatic_complexity": self.average_cyclomatic_complexity,
            "max_cyclomatic_complexity": self.max_cyclomatic_complexity,
            "comment_ratio": self.comment_ratio,
            "duplicate_lines": self.duplicate_lines,
            "duplicate_ratio": self.duplicate_ratio,
        }
