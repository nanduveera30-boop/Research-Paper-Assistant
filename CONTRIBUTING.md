# Contributing to Research Paper Assistant

Thank you for your interest in contributing! We welcome contributions from the community.

## How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run linting and tests
5. Commit using conventional commits (`feat:`, `fix:`, `docs:`, etc.)
6. Push to your fork and open a Merge Request

## Development Setup

```bash
git clone https://code.swecha.org/Alakananda/research-paper-assistant.git
cd research-paper-assistant
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
pre-commit install
```

## Code Quality

- Run `ruff check .` for linting
- Run `mypy .` for type checking
- Run `pytest` for tests
- All code must pass pre-commit hooks before merging

## Commit Guidelines

We follow Conventional Commits:

- `feat:` — A new feature
- `fix:` — A bug fix
- `docs:` — Documentation changes
- `style:` — Code style changes (formatting, etc.)
- `refactor:` — Code refactoring
- `test:` — Adding or updating tests
- `chore:` — Maintenance tasks

## Merge Request Process

1. Ensure all checks pass in CI
2. Update documentation if needed
3. Request review from maintainers
4. Squash commits before merging

## Code of Conduct

Please be respectful and constructive. Harassment and offensive behavior will not be tolerated.
