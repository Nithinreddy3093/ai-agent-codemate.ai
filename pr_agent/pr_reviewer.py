import re
import subprocess
import tempfile
from typing import Dict, List, Tuple
from .git_providers.base_provider import BaseProvider


class PRReviewer:
    """
    Main PR reviewer class that analyzes code changes and provides feedback
    """

    def __init__(self, git_provider: BaseProvider):
        self.git_provider = git_provider

    def analyze_pr(self) -> Dict:
        """
        Analyze the pull request and generate feedback
        Returns:
            Dict: Analysis results with feedback
        """
        # Get PR information
        pr_info = self.git_provider.get_pr_info()
        pr_diff = self.git_provider.get_pr_diff()
        pr_files = self.git_provider.get_pr_files()
        
        # Initialize results
        feedback = {
            "pr_info": pr_info,
            "summary": self._generate_summary(pr_diff),
            "code_quality": self._analyze_code_quality(pr_diff),
            "standards_compliance": self._check_standards_compliance(pr_diff),
            "potential_issues": self._find_potential_issues(pr_diff),
            "suggestions": self._generate_suggestions(pr_diff),
            "score": self._calculate_score(),
        }
        
        return feedback

    def _generate_summary(self, pr_diff: str) -> str:
        """
        Generate a summary of the PR changes
        Args:
            pr_diff (str): The PR diff content
        Returns:
            str: Summary of changes
        """
        # Count added and removed lines
        added_lines = len([line for line in pr_diff.split('\n') if line.startswith('+') and not line.startswith('+++')])
        removed_lines = len([line for line in pr_diff.split('\n') if line.startswith('-') and not line.startswith('---')])
        
        return f"This PR modifies {len(self.git_provider.get_pr_files())} files, adding {added_lines} lines and removing {removed_lines} lines."

    def _analyze_code_quality(self, pr_diff: str) -> List[Dict]:
        """
        Analyze code quality based on the diff
        Args:
            pr_diff (str): The PR diff content
        Returns:
            List[Dict]: List of quality issues found
        """
        issues = []
        
        # Check for long functions (more than 50 lines)
        function_pattern = r'(def\s+\w+\s*\([^)]*\))'
        functions = re.findall(function_pattern, pr_diff)
        
        # Simple check for overly long functions
        lines = pr_diff.split('\n')
        current_function = None
        function_lines = 0
        
        for line in lines:
            if line.strip().startswith('def ') and '(' in line:
                if current_function and function_lines > 50:
                    issues.append({
                        "type": "long_function",
                        "message": f"Function '{current_function}' is very long ({function_lines} lines)",
                        "severity": "medium"
                    })
                current_function = line.split('(')[0].split()[-1]
                function_lines = 1
            elif current_function:
                function_lines += 1
                
        return issues

    def _check_standards_compliance(self, pr_diff: str) -> List[Dict]:
        """
        Check compliance with coding standards
        Args:
            pr_diff (str): The PR diff content
        Returns:
            List[Dict]: List of standard violations
        """
        violations = []
        
        # Check for missing docstrings in functions
        function_pattern = r'def\s+(\w+)\s*\([^)]*\):'
        functions = re.findall(function_pattern, pr_diff)
        
        # Simple check for missing docstrings
        lines = pr_diff.split('\n')
        in_function = False
        function_start_line = 0
        function_name = ""
        
        for i, line in enumerate(lines):
            if line.strip().startswith('def ') and ':' in line:
                function_name = line.split('(')[0].split()[-1]
                function_start_line = i
                in_function = True
            elif in_function and line.strip() and not line.startswith(' ') and not line.startswith('\t'):
                # End of function definition
                in_function = False
            elif in_function and i == function_start_line + 1 and not line.strip().startswith('"""'):
                # Function has no docstring
                violations.append({
                    "type": "missing_docstring",
                    "message": f"Function '{function_name}' is missing a docstring",
                    "severity": "low"
                })
                
        return violations

    def _find_potential_issues(self, pr_diff: str) -> List[Dict]:
        """
        Find potential issues in the code changes
        Args:
            pr_diff (str): The PR diff content
        Returns:
            List[Dict]: List of potential issues
        """
        issues = []
        
        # Check for dangerous patterns
        dangerous_patterns = [
            (r'\bexec\b', 'Use of exec() function'),
            (r'\beval\b', 'Use of eval() function'),
            (r'\bimport.*os\b', 'Import of os module'),
            (r'\bimport.*subprocess\b', 'Import of subprocess module'),
        ]
        
        for pattern, description in dangerous_patterns:
            if re.search(pattern, pr_diff):
                issues.append({
                    "type": "dangerous_pattern",
                    "message": description,
                    "severity": "high"
                })
                
        # Check for hardcoded credentials
        credential_patterns = [
            r'password\s*=',
            r'api_key\s*=',
            r'secret\s*=',
            r'key\s*=',
        ]
        
        for pattern in credential_patterns:
            if re.search(pattern, pr_diff, re.IGNORECASE):
                issues.append({
                    "type": "hardcoded_credential",
                    "message": "Potential hardcoded credential detected",
                    "severity": "high"
                })
                
        return issues

    def _generate_suggestions(self, pr_diff: str) -> List[Dict]:
        """
        Generate improvement suggestions
        Args:
            pr_diff (str): The PR diff content
        Returns:
            List[Dict]: List of suggestions
        """
        suggestions = []
        
        # Suggest using black formatting
        suggestions.append({
            "type": "formatting",
            "message": "Consider using Black formatter for consistent code style",
            "severity": "low"
        })
        
        # Suggest using flake8 for linting
        suggestions.append({
            "type": "linting",
            "message": "Consider running flake8 to catch style issues",
            "severity": "low"
        })
        
        return suggestions

    def _calculate_score(self) -> int:
        """
        Calculate a code quality score (0-100)
        Returns:
            int: Quality score
        """
        # This is a simplified scoring mechanism
        # In a real implementation, this would be more sophisticated
        return 75  # Placeholder score

    def post_feedback(self, feedback: Dict) -> bool:
        """
        Post feedback to the PR (if supported by the provider)
        Args:
            feedback (Dict): The feedback to post
        Returns:
            bool: True if successful
        """
        # This would post inline comments to the PR
        # Implementation depends on the specific git provider
        return True
