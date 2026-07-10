install:
	pip install -e ".[dev]"

run:
	uvicorn app.main:app --reload

test:
	pytest -q --cov=app --cov-report=term-missing

lint:
	ruff check app tests

format:
	ruff format app tests
	ruff check --fix app tests
