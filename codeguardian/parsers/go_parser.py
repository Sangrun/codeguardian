"""Go code parser."""

import re
from typing import List, Dict, Any

from .base import BaseParser


class GoParser(BaseParser):
    """Parser for Go source files."""

    @property
    def supported_extensions(self) -> List[str]:
        return [".go"]

    def parse(self, content: str, file_path: str) -> Dict[str, Any]:
        result = {
            "language": "go",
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
            elif stripped.startswith("//"):
                result["lines_of_comments"] += 1

        result["imports"] = self.extract_imports(content)

        func_pattern = re.compile(r'^func\s+(?:\([^)]*\)\s+)?(\w+)', re.MULTILINE)
        for match in func_pattern.finditer(content):
            line_num = content[:match.start()].count("\n") + 1
            result["functions"].append({
                "name": match.group(1),
                "line_start": line_num,
            })

        type_pattern = re.compile(r'^type\s+(\w+)\s+(?:struct|interface)', re.MULTILINE)
        for match in type_pattern.finditer(content):
            line_num = content[:match.start()].count("\n") + 1
            result["classes"].append({
                "name": match.group(1),
                "line_start": line_num,
            })

        complexity = self.calculate_complexity(content)
        result.update(complexity)

        return result

    def extract_imports(self, content: str) -> List[str]:
        imports = []

        single_import = re.compile(r'import\s+"([^"]+)"', re.MULTILINE)
        for match in single_import.finditer(content):
            imports.append(match.group(1))

        multi_import = re.compile(r'import\s+\((.*?)\)', re.DOTALL)
        for match in multi_import.finditer(content):
            inner = match.group(1)
            paths = re.findall(r'"([^"]+)"', inner)
            imports.extend(paths)

        return imports

    def calculate_complexity(self, content: str) -> Dict[str, int]:
        cyclomatic = 1
        cognitive = 0

        control_patterns = [
            r'\bif\b', r'\belse\b', r'\bfor\b', r'\brange\b',
            r'\bcase\b', r'\bdefer\b', r'\bgo\b', r'\bselect\b'
        ]

        for pattern in control_patterns:
            matches = re.findall(pattern, content)
            cyclomatic += len(matches)
            cognitive += len(matches)

        return {
            "cyclomatic_complexity": cyclomatic,
            "cognitive_complexity": cognitive,
        }
