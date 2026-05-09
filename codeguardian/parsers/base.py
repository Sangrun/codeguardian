"""Base parser interface."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional


class BaseParser(ABC):
    """Abstract base class for language-specific parsers."""

    @property
    @abstractmethod
    def supported_extensions(self) -> List[str]:
        """Return list of supported file extensions."""
        pass

    @abstractmethod
    def parse(self, content: str, file_path: str) -> Dict[str, Any]:
        """Parse file content and return structured information."""
        pass

    @abstractmethod
    def extract_imports(self, content: str) -> List[str]:
        """Extract import statements from content."""
        pass

    @abstractmethod
    def calculate_complexity(self, content: str) -> Dict[str, int]:
        """Calculate cyclomatic and cognitive complexity."""
        pass
