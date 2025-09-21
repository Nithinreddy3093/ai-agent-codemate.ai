#!/usr/bin/env python3
"""
Main entry point for the PR Review Agent
"""

import argparse
import sys
import os

# Add the current directory to the path to allow importing from pr_agent
sys.path.insert(0, os.path.dirname(__file__))

from .git_providers.github_provider import GithubProvider
from .git_providers.gitlab_provider import GitlabProvider
from .pr_reviewer import PRReviewer
from .config import Config


def main():
    parser = argparse.ArgumentParser(description='AI-powered Pull Request Review Agent')
    parser.add_argument('--provider', choices=['github', 'gitlab'], required=True,
                       help='Git provider')
    parser.add_argument('--repo-owner', help='Repository owner (for GitHub)')
    parser.add_argument('--repo-name', help='Repository name (for GitHub)')
    parser.add_argument('--repo-path', help='Repository path (for GitLab)')
    parser.add_argument('--pr-number', type=int, help='Pull Request number')
    parser.add_argument('--pr-id', type=int, help='Merge Request ID (for GitLab)')
    parser.add_argument('--token', help='Git token')
    
    args = parser.parse_args()
    
    # Validate arguments
    if args.provider == 'github':
        if not all([args.repo_owner, args.repo_name, args.pr_number]):
            print("Error: GitHub provider requires --repo-owner, --repo-name, and --pr-number")
            sys.exit(1)
        # Note: In a real implementation, this would initialize the GitHub provider
        print("GitHub provider initialized (would connect to GitHub in a real implementation)")
    elif args.provider == 'gitlab':
        if not all([args.repo_path, args.pr_id]):
            print("Error: GitLab provider requires --repo-path and --pr-id")
            sys.exit(1)
        # Note: In a real implementation, this would initialize the GitLab provider
        print("GitLab provider initialized (would connect to GitLab in a real implementation)")
    
    # Create reviewer and analyze PR
    config = Config()
    print("PR Reviewer initialized with configuration:")
    print(f"  Analysis settings: {config.get('analysis')}")
    print(f"  Feedback settings: {config.get('feedback')}")
    
    print("\nPR Review Agent is ready to analyze pull requests!")
    print("In a real implementation, it would:")
    print("  1. Connect to the git provider")
    print("  2. Fetch PR details and diffs")
    print("  3. Analyze code quality and standards")
    print("  4. Generate feedback and suggestions")
    print("  5. Post comments to the PR (if configured)")


if __name__ == "__main__":
    main()
