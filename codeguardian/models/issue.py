"""Issue model for code review findings."""

from enum import Enum
from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any


class Severity(Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class Category(Enum):
    ARCHITECTURE = "architecture"
    CODE_QUALITY = "code_quality"
    SECURITY = "security"
    PERFORMANCE = "performance"
    STYLE = "style"


@dataclass
class Issue:
    """Represents a single code review issue."""

    rule_id: str
    category: Category
    severity: Severity
    title: str
    description: str
    file_path: str
    line_start: int
    line_end: Optional[int] = None
    column_start: Optional[int] = None
    column_end: Optional[int] = None
    code_snippet: Optional[str] = None
    fix_suggestion: Optional[str] = None
    fix_code: Optional[str] = None
    references: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    meta: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "rule_id": self.rule_id,
            "category": self.category.value,
            "severity": self.severity.value,
            "title": self.title,
            "description": self.description,
            "file_path": self.file_path,
            "line_start": self.line_start,
            "line_end": self.line_end,
            "column_start": self.column_start,
            "column_end": self.column_end,
            "code_snippet": self.code_snippet,
            "fix_suggestion": self.fix_suggestion,
            "fix_code": self.fix_code,
            "references": self.references,
            "tags": self.tags,
            "meta": self.meta,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Issue":
        return cls(
            rule_id=data["rule_id"],
            category=Category(data["category"]),
            severity=Severity(data["severity"]),
            title=data["title"],
            description=data["description"],
            file_path=data["file_path"],
            line_start=data["line_start"],
            line_end=data.get("line_end"),
            column_start=data.get("column_start"),
            column_end=data.get("column_end"),
            code_snippet=data.get("code_snippet"),
            fix_suggestion=data.get("fix_suggestion"),
            fix_code=data.get("fix_code"),
            references=data.get("references", []),
            tags=data.get("tags", []),
            meta=data.get("meta", {}),
        )
