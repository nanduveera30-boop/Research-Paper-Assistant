# AI Agents Configuration

This file documents AI agent behavior and tool configurations for the Research Paper Assistant project.

## OpenCode Configuration

This project uses OpenCode for AI-assisted development. Configuration is located in `.opencode/`.

### Available Skills

| Skill | Description |
|-------|-------------|
| Document Summarization | Abstractive and extractive summarization of research papers |
| Multimedia Processing | Handling images, diagrams, charts in research papers |
| PDF Processing | PDF parsing, extraction, and loading for RAG pipeline |
| Prompt Engineering | Optimizing prompts and model instructions |
| RAG Pipeline | Vector storage, embedding, and retrieval operations |

### Agents

| Agent Type | Purpose |
|------------|---------|
| Explore | Fast codebase exploration and search |
| General | Complex multi-step research and implementation tasks |

### Development Workflow

1. Load relevant skill before working on a task
2. Use `task` tool for complex multi-step operations
3. Run `lint` and `typecheck` after implementation
4. Verify changes with tests before committing

## Pre-commit Hooks

Pre-commit hooks ensure code quality:

- **ruff**: Python linting
- **ruff-format**: Code formatting
- **mypy**: Static type checking
- **pytest**: Run test suite

## CI/CD Pipeline

The GitLab CI pipeline runs:

1. Linting (ruff, pylint, flake8)
2. Type checking (mypy)
3. Security scanning (bandit)
4. Testing with coverage
5. Build and dependency audit
