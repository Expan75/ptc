app_dir := "src/core"
app_name := "ptc"

set dotenv-load

[private]
default:
  @just --list --unsorted

[group("install")]
sync:
  uv sync

[group("install")]
upgrade:
  uv lock --upgrade
  uv sync

[group("build")]
clean:
  rm -rf .pytest_cache .ruff_cache .mypy_cache .coverage htmlcov
  find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
  find . -type f -name "*.pyc" -delete
  find . -type f -name "*.pyo" -delete

[group("build")]
build: clean sync
  uv build

[group("build")]
dev: sync
  docker compose up -d
  uv run {{app_dir}}.app:app run --debug --reload

[group("build")]
check:
  uv run ty check {{app_dir}}
  uv run ruff check {{app_dir}}

[group("build")]
fix:
  uv run ruff check {{app_dir}} --fix

[group("test")]
test-unit *args:
  .venv/bin/python -m pytest -n auto -m "not e2e" src/core

[group("test")]
test-e2e *args:
  .venv/bin/python -m pytest -n auto -m e2e {{app_dir}} {{args}}

[group("test")]
test: test-e2e
  .venv/bin/python -m pytest -n auto -m "not e2e" --cov src/core

[group("dev")]
run:
  .venv/bin/python -m src.core.cli