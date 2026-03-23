# 🤖 AI Code Reviewer

> **Automated code quality analysis powered by GLM-4.5. Find bugs, security vulnerabilities, and performance issues in your code — before your users do.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)

## Why AI Code Reviewer?

Most code review tools give you generic feedback. This one uses **GLM-4.5** — the same AI models powering production applications — to understand your code's context, identify real issues, and explain what's wrong in plain English.

- **30+ issue types detected** out of the box
- **Zero configuration** — point at any repo and go
- **Multi-format output** — JSON, HTML, Markdown, or terminal
- **GitHub, GitLab, or local** — works with any code source

## Quick Start

```bash
# Install
pip install .

# Analyze a local project
ai-code-reviewer ./my_project

# Analyze a GitHub repo
ai-code-reviewer https://github.com/owner/repo

# Get JSON output for CI/CD integration
ai-code-reviewer ./my_project --format json --output report.json
```

## What It Catches

| Category | Examples |
|----------|----------|
| 🔴 **Critical** | SQL injection, hardcoded credentials, XSS vulnerabilities |
| 🟡 **Warnings** | Unused imports, inefficient loops, missing error handling |
| 💡 **Suggestions** | Code duplication, unclear naming, missing documentation |

## Real-World Use Cases

**For individual developers:**
```bash
# Before pushing to production
ai-code-reviewer ./my_project --format terminal

# Check a specific file
ai-code-reviewer ./my_project/main.py
```

**For teams (CI/CD integration):**
```bash
# In your GitHub Actions
- name: AI Code Review
  run: |
    pip install ai-code-reviewer
    ai-code-reviewer ./src --format json --output review.json
```

**For security audits:**
```bash
# Generate a detailed security report
ai-code-reviewer ./my_project --format html --output security-report.html
```

## API Usage

```python
from ai_code_reviewer import AIAnalyzer

# Initialize with your API key
analyzer = AIAnalyzer(api_key="your_zhipuai_api_key")

# Analyze code directly
result = analyzer.analyze_code("""
def get_user(user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return execute(query)
""", language="python")

print(result)
```

## Configuration

Set your API key once:

```bash
# Linux/Mac
export ZHIPUAI_API_KEY=your_api_key_here

# Windows
set ZHIPUAI_API_KEY=your_api_key_here

# Or use inline
ZHIPUAI_API_KEY=your_key ai-code-reviewer ./my_project
```

Get your API key at [open.bigmodel.cn](https://open.bigmodel.cn/).

## Output Formats

### Terminal (default)
```
✅ AI Code Review Complete

📊 Overall Score: 72/100

🔴 Critical Issues (2):
  • Line 23: SQL Injection vulnerability
  • Line 45: Hardcoded API key detected

🟡 Warnings (5):
  • Line 12: Unused import 'os'
  • Line 67: Nested loops can be optimized
```

### JSON (for automation)
```json
{
  "score": 72,
  "critical": 2,
  "warnings": 5,
  "issues": [
    {
      "severity": "critical",
      "line": 23,
      "type": "sql_injection",
      "message": "SQL Injection vulnerability detected"
    }
  ]
}
```

## Roadmap

- [ ] GitHub PR review integration
- [ ] Support for more AI models
- [ ] VS Code extension
- [ ] Web dashboard for team analytics

## Contributing

Issues and PRs welcome! If you find a bug or have a feature request, open an issue.

## License

MIT License - free for personal and commercial use.

---

**Built with [ZhipuAI](https://open.bigmodel.cn/)** | **Python 3.8+ required**
