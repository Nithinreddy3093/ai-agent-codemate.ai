#!/usr/bin/env python3
"""
Test script for PR Review Agent
"""

import sys
import os

# Add the pr_agent module to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'pr_agent'))

from pr_agent.git_providers.base_provider import BaseProvider
from pr_agent.pr_reviewer import PRReviewer

def test_imports():
    """Test that all modules can be imported successfully"""
    print("Testing imports...")
    
    # Test base provider import
    assert BaseProvider is not None
    print("✓ BaseProvider imported successfully")
    
    # Test PRReviewer import
    assert PRReviewer is not None
    print("✓ PRReviewer imported successfully")
    
    print("All imports successful!")

def test_structure():
    """Test that the project structure is correct"""
    print("\nTesting project structure...")
    
    expected_dirs = ['pr_agent', 'pr_agent/git_providers']
    expected_files = [
        'pr_agent/__init__.py',
        'pr_agent/git_providers/base_provider.py',
        'pr_agent/git_providers/github_provider.py',
        'pr_agent/git_providers/gitlab_provider.py',
        'pr_agent/pr_reviewer.py',
        'pr_agent/config.py',
        'pr_agent/main.py',
        'requirements.txt',
        'README.md'
    ]
    
    for dir_path in expected_dirs:
        assert os.path.isdir(dir_path), f"Directory {dir_path} not found"
        print(f"✓ Directory {dir_path} exists")
    
    for file_path in expected_files:
        assert os.path.isfile(file_path), f"File {file_path} not found"
        print(f"✓ File {file_path} exists")
    
    print("Project structure is correct!")

if __name__ == "__main__":
    test_imports()
    test_structure()
    print("\n🎉 All tests passed! PR Review Agent is ready.")
