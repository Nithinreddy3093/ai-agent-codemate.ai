# PR Review Agent

An AI-powered agent that reviews pull requests across multiple git servers (GitHub, GitLab, Bitbucket).

## Features

- ✅ Multi-provider support (GitHub, GitLab)
- ✅ Code quality analysis
- ✅ Standards compliance checking
- ✅ Potential issue detection
- ✅ Automated suggestions
- ✅ Quality scoring system

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

```bash
# For GitHub
python -m pr_agent.main --provider github \
  --repo-owner OWNER \
  --repo-name REPO \
  --pr-number PR_NUMBER \
  --token YOUR_GITHUB_TOKEN

# For GitLab
python -m pr_agent.main --provider gitlab \
  --repo-path GROUP/PROJECT \
  --pr-id MR_ID \
  --token YOUR_GITLAB_TOKEN
```

### As a Module

```python
from pr_agent.git_providers.github_provider import GithubProvider
from pr_agent.pr_reviewer import PRReviewer

# Initialize provider
provider = GithubProvider("owner", "repo", 123, "your_token")

# Create reviewer
reviewer = PRReviewer(provider)

# Analyze PR
feedback = reviewer.analyze_pr()

# Print results
print(feedback)
```

## Architecture

The PR Review Agent follows a modular architecture:

1. **Git Providers**: Abstract base classes and implementations for different git platforms
2. **PR Reviewer**: Core logic for analyzing code changes and generating feedback
3. **Configuration**: Flexible configuration system for customizing behavior
4. **Main Entry Point**: Command-line interface for easy usage

## Supported Checks

- Code quality analysis (long functions, etc.)
- Standards compliance (docstrings, naming conventions)
- Potential security issues (exec, eval, hardcoded credentials)
- Style suggestions (Black formatter, flake8)

## Extending

To add support for new git providers:

1. Create a new provider class inheriting from `BaseProvider`
2. Implement all abstract methods
3. Update the main entry point to handle the new provider

## License

MIT
