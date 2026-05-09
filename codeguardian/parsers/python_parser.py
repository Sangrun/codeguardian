"""Python code parser."""

import ast
import re
from typing import List, Dict, Any, Optional

from .base import BaseParser


class PythonParser(BaseParser):
    """Parser for Python source files."""

    @property
    def supported_extensions(self) -> List[str]:
        return [".py"]

    def parse(self, content: str, file_path: str) -> Dict[str, Any]:
        result = {
            "language": "python",
            "file_path": file_path,
            "functions": [],
            "classes": [],
            "imports": [],
            "lines_of_code": 0,
            "lines_of_comments": 0,
            "blank_lines": 0,
        }

        lines = content.split("\n")
        result["lines_of_code"] = len(lines)

        for line in lines:
            stripped = line.strip()
            if not stripped:
                result["blank_lines"] += 1
            elif stripped.startswith("#"):
                result["lines_of_comments"] += 1

        result["imports"] = self.extract_imports(content)

        try:
            tree = ast.parse(content)
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    result["functions"].append({
                        "name": node.name,
                        "line_start": node.lineno,
                        "line_end": getattr(node, "end_lineno", node.lineno),
                        "args": len(node.args.args),
                    })
                elif isinstance(node, ast.ClassDef):
                    result["classes"].append({
                        "name": node.name,
                        "line_start": node.lineno,
                        "line_end": getattr(node, "end_lineno", node.lineno),
                    })
        except SyntaxError:
            pass

        complexity = self.calculate_complexity(content)
        result.update(complexity)

        return result

    def extract_imports(self, content: str) -> List[str]:
        imports = []
        try:
            tree = ast.parse(content)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.append(alias.name)
                elif isinstance(node, ast.ImportFrom):
                    module = node.module or ""
                    imports.append(module)
        except SyntaxError:
            pass
        return imports

    def calculate_complexity(self, content: str) -> Dict[str, int]:
        cyclomatic = 1
        cognitive = 0

        try:
            tree = ast.parse(content)
            for node in ast.walk(tree):
                if isinstance(node, (ast.If, ast.While, ast.For,
                                   ast.ExceptHandler, ast.With,
                                   ast.Assert, ast.comprehension)):
                    cyclomatic += 1
                    cognitive += 1
                elif isinstance(node, ast.BoolOp):
                    cyclomatic += len(node.values) - 1
        except SyntaxError:
            pass

        return {
            "cyclomatic_complexity": cyclomatic,
            "cognitive_complexity": cognitive,
        }
