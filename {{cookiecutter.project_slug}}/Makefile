.PHONY: install dev test lint run

install:
	pip install -e .

dev:
	pip install -e ".[dev]"

test:
	pytest

lint:
	ruff check src/ tests/

run:
	mcp run src/{{ cookiecutter.project_slug }}/server.py

inspect:
	mcp dev src/{{ cookiecutter.project_slug }}/server.py
