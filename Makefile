# develop
dev-api:
	poetry run python -m app.main_api

dev-bot:
	poetry run python -m app.main_bot

# deploy
deploy:
	docker-compose -f docker/docker-compose.yml --project-directory . up --build


# PostgreSql
migration: revision head

revision: 
	poetry run alembic revision --autogenerate -m "auto"

head:
	poetry run alembic upgrade head
