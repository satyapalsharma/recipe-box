# Contributing to Recipe API

Thank you for your interest in contributing! This document provides guidelines and instructions for making contributions to this project.

---

## Development Setup

### Prerequisites

- Python 3.10+
- PostgreSQL 14+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- Node.js 18+ (for frontend, if applicable)

### Clone & Install

```bash
git clone https://github.com/<your-org>/recipe-api.git
cd recipe-api

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file and configure
cp .env.example .env
# Edit .env with your local database credentials
```

### Database Setup

```bash
# Create the PostgreSQL database
createdb recipe_api

# Run migrations
alembic upgrade head
```

### Run the Development Server

```bash
uvicorn src.backend.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`.
Interactive docs at `http://localhost:8000/docs`.

---

## Running Tests

```bash
# Run the full test suite
pytest

# Run with coverage report
pytest --cov=src/backend --cov-report=term-missing

# Run a specific test file
pytest tests/test_recipes.py

# Run with verbose output
pytest -v
```

---

## Code Style

- **Formatter**: [Black](https://black.readthedocs.io/) — `black src/ tests/`
- **Linter**: [Ruff](https://docs.astral.sh/ruff/) — `ruff check src/ tests/`
- **Type checking**: [mypy](https://mypy.readthedocs.io/) — `mypy src/`
- **Line length**: 88 characters (Black default)
- **Imports**: sorted with `isort` (or `ruff check --select I --fix`)

Before submitting a PR, ensure:

```bash
black src/ tests/
ruff check src/ tests/
mypy src/
```

---

## Pull Request Guidelines

1. **Branch naming**: Use descriptive prefixes:
   - `feature/<short-description>` — new features
   - `fix/<short-description>` — bug fixes
   - `chore/<short-description>` — tooling, dependencies, etc.
   - `docs/<short-description>` — documentation only

2. **Commit messages**: Follow [Conventional Commits](https://www.conventionalcommits.org/):
   - `feat: add recipe import from URL`
   - `fix: handle empty ingredient list gracefully`
   - `docs: update API reference for meal plans`

3. **PR description**: Fill out the pull request template completely. Include:
   - What changed and why
   - Screenshots or curl examples for UI/API changes
   - Any migration steps or breaking changes

4. **Tests**:
   - Add unit/integration tests for every new feature or bug fix
   - Ensure all existing tests pass (`pytest`)
   - Aim for meaningful coverage, not just 100% line coverage

5. **Documentation**:
   - Update `README.md` or relevant docs for user-facing changes
   - Add docstrings to new public functions/classes

6. **Reviews**:
   - At least one approval required before merging
   - Address all review comments before requesting re-review

---

## Questions?

Open an issue or reach out to the maintainers. Happy coding!
