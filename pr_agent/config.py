import yaml
import os
from typing import Dict, Any


class Config:
    """
    Configuration class for the PR Review Agent
    """

    def __init__(self, config_path: str = None):
        self.config_path = config_path or os.path.join(os.path.dirname(__file__), 'config.yaml')
        self.settings = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """
        Load configuration from YAML file
        Returns:
            Dict[str, Any]: Configuration settings
        """
        default_config = {
            "git_providers": {
                "github": {
                    "token_env_var": "GITHUB_TOKEN"
                },
                "gitlab": {
                    "token_env_var": "GITLAB_TOKEN"
                }
            },
            "analysis": {
                "max_file_size": 1000000,  # 1MB
                "check_docstrings": True,
                "check_long_functions": True,
                "check_dangerous_patterns": True,
                "check_credentials": True
            },
            "feedback": {
                "include_suggestions": True,
                "include_issues": True,
                "include_quality_score": True
            }
        }

        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r') as f:
                    user_config = yaml.safe_load(f)
                    # Merge with default config
                    return self._merge_dicts(default_config, user_config)
            except Exception as e:
                print(f"Error loading config file: {e}")
                return default_config
        else:
            return default_config

    def _merge_dicts(self, default: Dict, override: Dict) -> Dict:
        """
        Recursively merge two dictionaries
        Args:
            default (Dict): Default configuration
            override (Dict): User configuration
        Returns:
            Dict: Merged configuration
        """
        result = default.copy()
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_dicts(result[key], value)
            else:
                result[key] = value
        return result

    def get(self, key: str, default=None):
        """
        Get a configuration value
        Args:
            key (str): Configuration key (dot-separated)
            default: Default value if key not found
        Returns:
            Any: Configuration value
        """
        keys = key.split('.')
        value = self.settings
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value
