
.PHONY: dev migration-create migration-generate migration-run migration-revert migration-current migration-history test lint format

# Start development server
dev:
	uv run uvicorn app.main:app --reload

# Create an empty migration
migration-create:
	@test -n "$(name)" || (echo "Usage: make migration-create name=create_employee"; exit 1)
	uv run alembic revision -m "$(name)"

# Generate migration from SQLAlchemy models
migration-generate:
	@test -n "$(name)" || (echo "Usage: make migration-generate name=add_employee_fields"; exit 1)
	uv run alembic revision --autogenerate -m "$(name)"

# Run all pending migrations
migration-run:
	uv run alembic upgrade head

# Revert the latest migration
migration-revert:
	uv run alembic downgrade -1

# Show current migration version
migration-current:
	uv run alembic current

# Show migration history
migration-history:
	uv run alembic history

# Run tests
test:
	uv run pytest

# Check code quality
lint:
	uv run ruff check .

# Format Python files
format:
	uv run ruff format .
