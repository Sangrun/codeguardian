"""Security vulnerability reviewer."""

import re
from typing import List, Dict, Any

from .base import BaseReviewer
from ..models.issue import Issue, Severity, Category


class SecurityReviewer(BaseReviewer):
    """Detects security vulnerabilities in code."""

    @property
    def name(self) -> str:
        return "security"

    @property
    def description(self) -> str:
        return "Detects security vulnerabilities including hardcoded secrets, SQL injection, XSS, and unsafe function calls"

    def review(self, file_data: Dict[str, Any], all_files: List[Dict[str, Any]]) -> List[Issue]:
        issues = []
        content = file_data.get("raw_content", "")
        file_path = file_data.get("file_path", "")
        lines = content.split("\n")
        language = file_data.get("language", "")

        issues.extend(self._check_hardcoded_secrets(lines, file_path))
        issues.extend(self._check_sql_injection(lines, file_path, language))
        issues.extend(self._check_xss(lines, file_path, language))
        issues.extend(self._check_unsafe_functions(lines, file_path, language))
        issues.extend(self._check_weak_crypto(lines, file_path))

        return issues

    def _check_hardcoded_secrets(self, lines: List[str], file_path: str) -> List[Issue]:
        issues = []

        secret_patterns = [
            (r'(?i)(api[_-]?key|apikey)\s*[:=]\s*["\'][a-zA-Z0-9_\-]{16,}["\']', "Hardcoded API Key", Severity.CRITICAL),
            (r'(?i)(password|passwd|pwd)\s*[:=]\s*["\'][^"\']{4,}["\']', "Hardcoded Password", Severity.CRITICAL),
            (r'(?i)(secret|token|auth)\s*[:=]\s*["\'][a-zA-Z0-9_\-]{16,}["\']', "Hardcoded Secret/Token", Severity.CRITICAL),
            (r'(?i)aws_access_key_id\s*[:=]\s*["\']?[A-Z0-9]{20}["\']?', "Hardcoded AWS Access Key", Severity.CRITICAL),
            (r'(?i)aws_secret_access_key\s*[:=]\s*["\']?[a-zA-Z0-9/+=]{40}["\']?', "Hardcoded AWS Secret Key", Severity.CRITICAL),
            (r'sk-[a-zA-Z0-9]{20,}', "Hardcoded OpenAI API Key", Severity.CRITICAL),
            (r'ghp_[a-zA-Z0-9]{36}', "Hardcoded GitHub Token", Severity.CRITICAL),
            (r'glpat-[a-zA-Z0-9\-]{20}', "Hardcoded GitLab Token", Severity.CRITICAL),
        ]

        for i, line in enumerate(lines, 1):
            for pattern, title, severity in secret_patterns:
                if re.search(pattern, line):
                    issues.append(Issue(
                        rule_id="SEC-001",
                        category=Category.SECURITY,
                        severity=severity,
                        title=title,
                        description=f"Detected {title.lower()} in source code. Secrets should never be committed to version control. Use environment variables or a secure vault.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Move the secret to an environment variable or use a secret management service.",
                        fix_code="# Use environment variables\nimport os\nAPI_KEY = os.getenv('API_KEY')",
                        tags=["security", "secret", "credentials"],
                    ))

        return issues

    def _check_sql_injection(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        sql_patterns = [
            r'(?i)(execute|query|cursor\.execute)\s*\(\s*["\'].*%s',
            r'(?i)(execute|query|cursor\.execute)\s*\(\s*["\'].*\+',
            r'(?i)(execute|query|cursor\.execute)\s*\(\s*f["\']',
            r'(?i)SELECT\s+.*\+.*FROM',
            r'(?i)SELECT\s+.*\{.*\}.*FROM',
        ]

        for i, line in enumerate(lines, 1):
            for pattern in sql_patterns:
                if re.search(pattern, line):
                    issues.append(Issue(
                        rule_id="SEC-002",
                        category=Category.SECURITY,
                        severity=Severity.HIGH,
                        title="Potential SQL Injection",
                        description="String concatenation or formatting detected in SQL query. This can lead to SQL injection attacks.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Use parameterized queries/prepared statements instead of string concatenation.",
                        fix_code="# Safe: Use parameterized queries\ncursor.execute('SELECT * FROM users WHERE id = %s', (user_id,))",
                        tags=["security", "sql-injection", "injection"],
                    ))
                    break

        return issues

    def _check_xss(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        xss_patterns = [
            (r'(?i)innerHTML\s*=\s*', "Unsafe innerHTML assignment"),
            (r'(?i)document\.write\s*\(', "Unsafe document.write"),
            (r'(?i)\.html\s*\(\s*[^)]*\+', "Unsafe jQuery html() with concatenation"),
            (r'(?i)render_template_string\s*\(', "Unsafe template rendering (Flask)"),
            (r'(?i)mark_safe\s*\(', "Django mark_safe without escaping"),
        ]

        for i, line in enumerate(lines, 1):
            for pattern, title in xss_patterns:
                if re.search(pattern, line):
                    issues.append(Issue(
                        rule_id="SEC-003",
                        category=Category.SECURITY,
                        severity=Severity.HIGH,
                        title="Potential XSS Vulnerability",
                        description=f"{title} detected. User input may be rendered without proper escaping.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion="Always escape user input before rendering in HTML context.",
                        fix_code="# Safe: Use textContent instead of innerHTML\nelement.textContent = userInput",
                        tags=["security", "xss", "injection"],
                    ))
                    break

        return issues

    def _check_unsafe_functions(self, lines: List[str], file_path: str, language: str) -> List[Issue]:
        issues = []

        unsafe_functions = {
            "python": [
                ("eval(", "eval()", "Arbitrary code execution"),
                ("exec(", "exec()", "Arbitrary code execution"),
                ("__import__(", "__import__()", "Dynamic import"),
                ("subprocess.call", "subprocess.call()", "Shell command injection"),
                ("os.system", "os.system()", "Shell command injection"),
                ("pickle.loads", "pickle.loads()", "Insecure deserialization"),
                ("yaml.load", "yaml.load()", "Insecure YAML loading"),
            ],
            "javascript": [
                ("eval(", "eval()", "Arbitrary code execution"),
                ("Function(", "Function()", "Arbitrary code execution"),
                ("setTimeout(", "setTimeout() with string", "Arbitrary code execution"),
                ("setInterval(", "setInterval() with string", "Arbitrary code execution"),
            ],
            "java": [
                ("Runtime.getRuntime().exec", "Runtime.exec()", "Shell command injection"),
            ],
        }

        funcs = unsafe_functions.get(language, unsafe_functions.get("python", []))

        for i, line in enumerate(lines, 1):
            for func_sig, func_name, risk in funcs:
                if func_sig in line:
                    issues.append(Issue(
                        rule_id="SEC-004",
                        category=Category.SECURITY,
                        severity=Severity.HIGH,
                        title=f"Unsafe Function Call: {func_name}",
                        description=f"{func_name} can lead to {risk.lower()}. Avoid using it with untrusted input.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion=f"Replace {func_name} with a safer alternative or validate all inputs.",
                        tags=["security", "unsafe-function", "rce"],
                    ))

        return issues

    def _check_weak_crypto(self, lines: List[str], file_path: str) -> List[Issue]:
        issues = []

        weak_crypto_patterns = [
            (r'(?i)md5\s*\(', "MD5", "MD5 is cryptographically broken"),
            (r'(?i)sha1\s*\(', "SHA1", "SHA1 is no longer considered secure"),
            (r'(?i)DES\b', "DES", "DES has a small key size and is insecure"),
            (r'(?i)ECB\b', "ECB", "ECB mode leaks information about plaintext"),
            (r'(?i)random\.random\s*\(', "random.random", "Not cryptographically secure"),
        ]

        for i, line in enumerate(lines, 1):
            for pattern, algo, reason in weak_crypto_patterns:
                if re.search(pattern, line):
                    issues.append(Issue(
                        rule_id="SEC-005",
                        category=Category.SECURITY,
                        severity=Severity.MEDIUM,
                        title=f"Weak Cryptography: {algo}",
                        description=f"{algo} is used. {reason}. Use modern alternatives like SHA-256, AES-GCM, or secrets module.",
                        file_path=file_path,
                        line_start=i,
                        code_snippet=line.strip(),
                        fix_suggestion=f"Replace {algo} with a secure alternative.",
                        tags=["security", "cryptography", "weak-algorithm"],
                    ))

        return issues
