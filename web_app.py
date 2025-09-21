from flask import Flask, render_template, request, jsonify
import json
import os
import sys

# Add the pr_agent module to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'pr_agent'))

from pr_agent.pr_reviewer import PRReviewer
from pr_agent.config import Config

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/review', methods=['POST'])
def review_pr():
    try:
        # Get data from request
        data = request.get_json()
        
        # For demo purposes, we'll simulate the review process
        # In a real implementation, this would connect to actual git providers
        
        # Simulated review results
        review_results = {
            "pr_info": {
                "title": data.get('title', 'Sample Pull Request'),
                "author": data.get('author', 'sample-user'),
                "description": data.get('description', 'This is a sample pull request for demonstration.'),
                "created_at": "2025-09-21T10:00:00Z"
            },
            "summary": "This PR modifies 3 files, adding 120 lines and removing 45 lines.",
            "code_quality": [
                {
                    "type": "long_function",
                    "message": "Function 'process_data' is very long (65 lines)",
                    "severity": "medium"
                }
            ],
            "standards_compliance": [
                {
                    "type": "missing_docstring",
                    "message": "Function 'calculate_total' is missing a docstring",
                    "severity": "low"
                }
            ],
            "potential_issues": [
                {
                    "type": "hardcoded_credential",
                    "message": "Potential hardcoded credential detected",
                    "severity": "high"
                }
            ],
            "suggestions": [
                {
                    "type": "formatting",
                    "message": "Consider using Black formatter for consistent code style",
                    "severity": "low"
                },
                {
                    "type": "linting",
                    "message": "Consider running flake8 to catch style issues",
                    "severity": "low"
                }
            ],
            "score": 75
        }
        
        return jsonify(review_results)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/config', methods=['GET'])
def get_config():
    try:
        config = Config()
        return jsonify(config.settings)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
