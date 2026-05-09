# CodeGuardian

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="License: MIT">
  <img src="https://img.shields.io/badge/Powered%20by-MiMo--V2.5--Pro-orange?style=flat-square" alt="Powered by MiMo">
</p>

**CodeGuardian** is an AI-powered code review agent that leverages the **100 million token context window** of Xiaomi MiMo-V2.5-Pro to perform deep, whole-repository analysis. Unlike traditional linters that analyze files in isolation, CodeGuardian understands cross-file dependencies, architectural patterns, and global code structure.

## Features

- **Whole-Repository Analysis**: Analyzes entire codebases in a single pass using MiMo's 1M token context
- **Multi-Language Support**: Python, JavaScript/TypeScript, Java, Go
- **5 Review Categories**:
  - **Architecture**: Circular dependencies, god classes, file size analysis
  - **Code Quality**: Complexity, long functions, TODO/FIXME tracking, bare excepts
  - **Security**: Hardcoded secrets, SQL injection, XSS, unsafe functions, weak crypto
  - **Performance**: Nested loops, N+1 queries, memory leaks, blocking calls
  - **Style**: Naming conventions, line length, docstrings, import style
- **Multiple Output Formats**: JSON, Markdown, HTML (dark theme)
- **Web Dashboard**: Interactive report viewer with filtering
- **MiMo Integration**: Optional AI-powered analysis via MiMo-V2.5-Pro API

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/codeguardian.git
cd codeguardian

# Install dependencies
pip install -r requirements.txt

# Install as a package
pip install -e .
```

## Quick Start

### Scan a Project

```bash
# Basic scan (JSON output)
codeguardian scan ./my-project

# Generate HTML report
codeguardian report ./my-project -o report.html

# Verbose output with all details
codeguardian scan ./my-project --verbose

# Save as Markdown
codeguardian scan ./my-project --format markdown -o report.md
```

### View Report in Browser

```bash
# Start web server for a JSON report
codeguardian serve report.json

# Open http://localhost:5000 in your browser
```

## MiMo Integration

CodeGuardian is designed to work with **Xiaomi MiMo-V2.5-Pro** for AI-powered analysis:

```bash
# Set your MiMo API key
export MIMO_API_KEY="your-api-key"

# CodeGuardian will automatically use MiMo for enhanced analysis
```

Without an API key, CodeGuardian operates in standalone mode using built-in rule-based analysis.

## Example Output

```
Code Review Results
Project: sample_project
Score: 45.5/100 (F)
Total Issues: 28

Severity Distribution
┏━━━━━━━━━━┳━━━━━━━┓
┃ Severity ┃ Count ┃
┡━━━━━━━━━━╇━━━━━━━┩
│ CRITICAL │   5   │
│ HIGH     │   8   │
│ MEDIUM   │   7   │
│ LOW      │   5   │
│ INFO     │   3   │
└──────────┴───────┘
```

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface                           │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────────────┐  │
│  │ CLI Tool │  │ Web UI   │  │ MiMo-V2.5-Pro API        │  │
│  └────┬─────┘  └────┬─────┘  └──────────┬───────────────┘  │
└───────┼─────────────┼───────────────────┼──────────────────┘
        │             │                   │
        └─────────────┴──────┬────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                   Analysis Engine                            │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────┐   │
│  │ Repository  │ │  Parsers    │ │    Reviewers        │   │
│  │ Scanner     │ │ (AST/Regex) │ │ (5 categories)      │   │
│  └─────────────┘ └─────────────┘ └─────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Project Structure

```
codeguardian/
├── codeguardian/
│   ├── core/           # Analysis engine, scanner, reporter
│   ├── reviewers/      # 5 review modules
│   ├── parsers/        # Language parsers
│   ├── models/         # Data models
│   ├── web/            # Flask server & HTML generator
│   └── cli.py          # CLI entry point
├── examples/           # Sample projects for testing
└── tests/              # Unit tests
```

## Why MiMo-V2.5-Pro?

| Feature | Traditional Tools | CodeGuardian + MiMo |
|---------|------------------|---------------------|
| Context | Single file | Entire repository (1M tokens) |
| Cross-file analysis | No | Yes |
| Code generation | No | Yes (fixes & refactoring) |
| Agent capabilities | No | Yes (multi-step reasoning) |
| Understanding | Pattern matching | Semantic understanding |

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Powered by [Xiaomi MiMo](https://mimo.xiaomi.com/) - The most capable open-source code model
- Built for the [MiMo Orbit 100T Token Program](https://100t.xiaomimimo.com/)
