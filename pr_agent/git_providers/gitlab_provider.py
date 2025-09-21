import os
from typing import Dict, List
from gitlab import Gitlab
from .base_provider import BaseProvider


class GitlabProvider(BaseProvider):
    """
    GitLab provider implementation
    """

    def __init__(self, repo_path: str, pr_id: int, token: str = None):
        self.repo_path = repo_path
        self.pr_id = pr_id
        self.token = token or os.getenv("GITLAB_TOKEN")
        self.gl = Gitlab('https://gitlab.com', private_token=self.token)
        self.project = self.gl.projects.get(repo_path)
        self.merge_request = self.project.mergerequests.get(pr_id)

    def get_pr_diff(self) -> str:
        """
        Get the diff of the pull request
        Returns:
            str: The diff content
        """
        return self.merge_request.diff()

    def get_pr_info(self) -> Dict:
        """
        Get information about the pull request
        Returns:
            Dict: Pull request information
        """
        return {
            "title": self.merge_request.title,
            "description": self.merge_request.description,
            "author": self.merge_request.author['username'],
            "created_at": self.merge_request.created_at,
            "updated_at": self.merge_request.updated_at,
            "status": self.merge_request.state,
        }

    def get_pr_files(self) -> List[str]:
        """
        Get list of files changed in the pull request
        Returns:
            List[str]: List of file paths
        """
        files = []
        for file in self.merge_request.diffs():
            files.append(file['new_path'])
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
            # Add a note to the merge request
            self.merge_request.notes.create({
                'body': comment,
                'position': {
                    'base_sha': self.merge_request.diff_head_sha,
                    'start_sha': self.merge_request.diff_head_sha,
                    'head_sha': self.merge_request.diff_head_sha,
                    'old_path': path,
                    'new_path': path,
                    'line_range': {
                        'start': {'line': line},
                        'end': {'line': line}
                    }
                }
            })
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
            "owner": self.project.namespace['name'],
            "name": self.project.name,
            "full_name": self.project.path_with_namespace,
            "description": self.project.description,
            "language": self.project.languages().keys()[0] if self.project.languages() else None,
        }
