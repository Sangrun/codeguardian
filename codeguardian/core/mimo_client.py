"""MiMo API client with mock fallback."""

import os
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional


class BaseMimoClient(ABC):
    """Abstract base for MiMo API clients."""

    @abstractmethod
    def analyze_code(self, code: str, context: str = "") -> Dict[str, Any]:
        """Send code to MiMo for analysis."""
        pass

    @abstractmethod
    def generate_fix(self, issue_description: str, code_snippet: str) -> str:
        """Generate a fix for an issue."""
        pass


class MockMimoClient(BaseMimoClient):
    """Mock client that returns simulated AI analysis."""

    def __init__(self):
        self.call_count = 0

    def analyze_code(self, code: str, context: str = "") -> Dict[str, Any]:
        self.call_count += 1
        return {
            "analysis": "Mock analysis: Code appears to have standard patterns.",
            "suggestions": [
                "Consider adding more type hints",
                "Add input validation for public functions",
            ],
            "complexity_score": 5.0,
            "security_concerns": [],
        }

    def generate_fix(self, issue_description: str, code_snippet: str) -> str:
        self.call_count += 1
        return f"# Fixed code for: {issue_description}\n{code_snippet}"


class RealMimoClient(BaseMimoClient):
    """Real MiMo API client (requires API key)."""

    def __init__(self, api_key: Optional[str] = None, base_url: str = "https://platform.xiaomimimo.com"):
        self.api_key = api_key or os.getenv("MIMO_API_KEY")
        self.base_url = base_url

        if not self.api_key:
            raise ValueError("MiMo API key is required. Set MIMO_API_KEY environment variable.")

        try:
            import requests
            self.session = requests.Session()
            self.session.headers.update({
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            })
        except ImportError:
            raise ImportError("requests library is required for RealMimoClient")

    def analyze_code(self, code: str, context: str = "") -> Dict[str, Any]:
        prompt = self._build_analysis_prompt(code, context)

        payload = {
            "model": "mimo-v2.5-pro",
            "messages": [
                {"role": "system", "content": "You are an expert code reviewer. Analyze the provided code and identify issues."},
                {"role": "user", "content": prompt},
            ],
            "max_tokens": 4000,
        }

        try:
            response = self.session.post(
                f"{self.base_url}/v1/chat/completions",
                json=payload,
                timeout=120,
            )
            response.raise_for_status()
            result = response.json()
            return {
                "analysis": result["choices"][0]["message"]["content"],
                "raw_response": result,
            }
        except Exception as e:
            return {
                "error": str(e),
                "analysis": "Failed to get analysis from MiMo API.",
            }

    def generate_fix(self, issue_description: str, code_snippet: str) -> str:
        prompt = f"""Fix the following code issue:

Issue: {issue_description}

Code:
```
{code_snippet}
```

Provide the fixed code only."""

        payload = {
            "model": "mimo-v2.5-pro",
            "messages": [
                {"role": "user", "content": prompt},
            ],
            "max_tokens": 2000,
        }

        try:
            response = self.session.post(
                f"{self.base_url}/v1/chat/completions",
                json=payload,
                timeout=120,
            )
            response.raise_for_status()
            result = response.json()
            return result["choices"][0]["message"]["content"]
        except Exception as e:
            return f"# Error generating fix: {e}\n{code_snippet}"

    def _build_analysis_prompt(self, code: str, context: str = "") -> str:
        prompt = f"""Analyze the following code for issues. Focus on:
1. Security vulnerabilities
2. Performance issues
3. Code quality and maintainability
4. Architecture concerns
5. Style and convention violations

{context}

Code:
```
{code}
```

Provide your analysis in a structured format."""
        return prompt


def get_mimo_client() -> BaseMimoClient:
    """Factory function to get appropriate MiMo client."""
    api_key = os.getenv("MIMO_API_KEY")
    if api_key:
        return RealMimoClient(api_key)
    return MockMimoClient()
