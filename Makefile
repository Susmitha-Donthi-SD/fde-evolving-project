.PHONY: install dev-backend dev-frontend lint format test evals check

install:
	cd backend && uv sync
	cd frontend && npm install

dev-backend:
	cd backend && uv run sdc-api

dev-frontend:
	cd frontend && npm run dev

format:
	cd backend && uv run ruff format . && uv run ruff check --fix .

lint:
	cd backend && uv run ruff format --check . && uv run ruff check . && uv run mypy
	cd frontend && npm run lint

test:
	cd backend && uv run pytest
	cd frontend && npm test

evals:
	cd backend && uv run python ../evals/run_evals.py

check: lint test evals
