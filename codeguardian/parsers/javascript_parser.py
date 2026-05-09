"""JavaScript/TypeScript code parser."""

import re
from typing import List, Dict, Any

from .base import BaseParser


class JavaScriptParser(BaseParser):
    """Parser for JavaScript and TypeScript source files."""

    @property
    def supported_extensions(self) -> List[str]:
        return [".js", ".jsx", ".ts", ".tsx"]

    def parse(self, content: str, file_path: str) -> Dict[str, Any]:
        result = {
            "language": "javascript",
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

        in_multiline_comment = False
        for line in lines:
            stripped = line.strip()
            if not stripped:
                result["blank_lines"] += 1
                continue

            if stripped.startswith("/*"):
                in_multiline_comment = True
            if in_multiline_comment or stripped.startswith("//"):
                result["lines_of_comments"] += 1
            if "*/" in stripped:
                in_multiline_comment = False

        result["imports"] = self.extract_imports(content)

        func_pattern = re.compile(
            r'(?:function\s+(\w+)|(?:const|let|var)\s+(\w+)\s*=\s*(?:async\s*)?\(|(\w+)\s*:\s*(?:async\s*)?\()',
            re.MULTILINE
        )
        for match in func_pattern.finditer(content):
            name = match.group(1) or match.group(2) or match.group(3)
            if name:
                line_num = content[:match.start()].count("\n") + 1
                result["functions"].append({
                    "name": name,
                    "line_start": line_num,
                })

        class_pattern = re.compile(r'class\s+(\w+)', re.MULTILINE)
        for match in class_pattern.finditer(content):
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

        import_pattern = re.compile(
            r'''import\s+(?:(\{[^}]*\}|\*\s+as\s+\w+|\w+)\s+from\s+)?['"]([^'"]+)['"]''',
            re.MULTILINE
        )
        for match in import_pattern.finditer(content):
            imports.append(match.group(2))

        require_pattern = re.compile(
            r'''require\s*\(\s*['"]([^'"]+)['"]\s*\)''',
            re.MULTILINE
        )
        for match in require_pattern.finditer(content):
            imports.append(match.group(1))

        return imports

    def calculate_complexity(self, content: str) -> Dict[str, int]:
        cyclomatic = 1
        cognitive = 0

        control_patterns = [
            r'\bif\b', r'\belse\b', r'\bwhile\b', r'\bfor\b',
            r'\bcase\b', r'\bcatch\b', r'\b&&\b', r'\b\|\|\b',
            r'\?\s*', r'\btry\b'
        ]

        for pattern in control_patterns:
            matches = re.findall(pattern, content)
            cyclomatic += len(matches)
            if pattern not in [r'\b&&\b', r'\b\|\|\b']:
                cognitive += len(matches)

        return {
            "cyclomatic_complexity": cyclomatic,
            "cognitive_complexity": cognitive,
        }
