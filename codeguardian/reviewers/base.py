"""Base reviewer interface."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any

from ..models.issue import Issue


class BaseReviewer(ABC):
    """Abstract base class for code reviewers."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Reviewer name."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Reviewer description."""
        pass

    @abstractmethod
    def review(self, file_data: Dict[str, Any], all_files: List[Dict[str, Any]]) -> List[Issue]:
        """Review a file and return list of issues."""
        pass

    def review_all(self, scan_result: Dict[str, Any]) -> List[Issue]:
        """Review all files in scan result."""
        all_issues = []
        all_files = scan_result.get("files", [])

        for file_data in all_files:
            try:
                issues = self.review(file_data, all_files)
                all_issues.extend(issues)
            except Exception:
                continue

        return all_issues
