"""Configuration management."""

import os
from pathlib import Path
from typing import Dict, Any, Optional


DEFAULT_CONFIG = {
    "max_line_length": 120,
    "max_file_lines": 500,
    "max_function_lines": 50,
    "max_cyclomatic_complexity": 10,
    "max_functions_per_file": 20,
    "severity_threshold": "low",
    "output_format": "html",
    "include_fixes": True,
    "mimo_api_key": None,
    "mimo_base_url": "https://platform.xiaomimimo.com",
    "use_mimo": False,
}


class Config:
    """Configuration manager."""

    def __init__(self, config_path: Optional[str] = None):
        self._config = DEFAULT_CONFIG.copy()
        self._load_from_env()
        if config_path:
            self._load_from_file(config_path)

    def _load_from_env(self):
        """Load configuration from environment variables."""
        env_mappings = {
            "CODEGUARDIAN_MAX_LINE_LENGTH": ("max_line_length", int),
            "CODEGUARDIAN_MAX_FILE_LINES": ("max_file_lines", int),
            "CODEGUARDIAN_MAX_FUNCTION_LINES": ("max_function_lines", int),
            "CODEGUARDIAN_MAX_COMPLEXITY": ("max_cyclomatic_complexity", int),
            "CODEGUARDIAN_SEVERITY": ("severity_threshold", str),
            "CODEGUARDIAN_OUTPUT_FORMAT": ("output_format", str),
            "MIMO_API_KEY": ("mimo_api_key", str),
            "MIMO_BASE_URL": ("mimo_base_url", str),
        }

        for env_var, (key, type_func) in env_mappings.items():
            value = os.getenv(env_var)
            if value is not None:
                try:
                    self._config[key] = type_func(value)
                except (ValueError, TypeError):
                    pass

    def _load_from_file(self, path: str):
        """Load configuration from YAML file."""
        try:
            import yaml
            with open(path, "r", encoding="utf-8") as f:
                file_config = yaml.safe_load(f)
                if file_config:
                    self._config.update(file_config)
        except ImportError:
            pass
        except Exception:
            pass

    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value."""
        return self._config.get(key, default)

    def set(self, key: str, value: Any):
        """Set configuration value."""
        self._config[key] = value

    def to_dict(self) -> Dict[str, Any]:
        """Return configuration as dictionary."""
        return self._config.copy()
