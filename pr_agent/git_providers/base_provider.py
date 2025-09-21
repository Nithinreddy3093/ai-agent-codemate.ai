from abc import ABC, abstractmethod
from typing import Dict, List, Optional


class BaseProvider(ABC):
    """
    Abstract base class for git providers (GitHub, GitLab, Bitbucket, etc.)
    """

    @abstractmethod
    def get_pr_diff(self) -> str:
        """
        Get the diff of the pull request
        Returns:
            str: The diff content
        """
        pass

    @abstractmethod
    def get_pr_info(self) -> Dict:
        """
        Get information about the pull request
        Returns:
            Dict: Pull request information
        """
        pass

    @abstractmethod
    def get_pr_files(self) -> List[str]:
        """
        Get list of files changed in the pull request
        Returns:
            List[str]: List of file paths
        """
        pass

    @abstractmethod
    def post_review_comment(self, comment: str, path: str, line: int) -> bool:
        """
        Post a review comment on a specific line of a file
        Args:
            comment (str): The comment to post
            path (str): Path to the file
            line (int): Line number to comment on
        Returns:
            bool: True if successful
        """
        pass

    @abstractmethod
    def get_repo_info(self) -> Dict:
        """
        Get repository information
        Returns:
            Dict: Repository information
        """
        pass
