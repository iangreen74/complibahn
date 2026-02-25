.PHONY: install test lint lint-fix typecheck run

install:
	pip install -e ".[dev]"

test:
	python3 -m pytest tests/ -v

lint:
	ruff check complibahn/ tests/
	ruff format --check complibahn/ tests/

lint-fix:
	ruff check --fix complibahn/ tests/
	ruff format complibahn/ tests/

typecheck:
	mypy complibahn/

run:
	python3 -m complibahn
