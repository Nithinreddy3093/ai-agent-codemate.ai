import os
from typing import Dict, List
from github import Github
from .base_provider import BaseProvider


class GithubProvider(BaseProvider):
    """
    GitHub provider implementation
    """

    def __init__(self, repo_owner: str, repo_name: str, pr_number: int, token: str = None):
        self.repo_owner = repo_owner
        self.repo_name = repo_name
        self.pr_number = pr_number
        self.token = token or os.getenv("GITHUB_TOKEN")
        self.github = Github(self.token)
        self.repo = self.github.get_repo(f"{repo_owner}/{repo_name}")
        self.pr = self.repo.get_pull(pr_number)

    def get_pr_diff(self) -> str:
        """
        Get the diff of the pull request
        Returns:
            str: The diff content
        """
        return self.pr.get_patch()

    def get_pr_info(self) -> Dict:
        """
        Get information about the pull request
        Returns:
            Dict: Pull request information
        """
        return {
            "title": self.pr.title,
            "description": self.pr.body,
            "author": self.pr.user.login,
            "created_at": self.pr.created_at,
            "updated_at": self.pr.updated_at,
            "status": self.pr.state,
        }

    def get_pr_files(self) -> List[str]:
        """
        Get list of files changed in the pull request
        Returns:
            List[str]: List of file paths
        """
        files = []
        for file in self.pr.get_files():
            files.append(file.filename)
        return files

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
        try:
            # Get the commit SHA for the PR
            commit_sha = self.pr.head.sha
            
            # Add a review comment
            self.pr.create_review_comment(
                body=comment,
                commit_id=commit_sha,
                path=path,
                position=line
            )
            return True
        except Exception as e:
            print(f"Error posting review comment: {e}")
            return False

    def get_repo_info(self) -> Dict:
        """
        Get repository information
        Returns:
            Dict: Repository information
        """
        return {
            "owner": self.repo_owner,
            "name": self.repo_name,
            "full_name": f"{self.repo_owner}/{self.repo_name}",
            "description": self.repo.description,
            "language": self.repo.language,
        }
