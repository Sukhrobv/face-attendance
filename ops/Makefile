up:
	docker compose -f ../infra/docker-compose.yml up -d --build

down:
	docker compose -f ../infra/docker-compose.yml down

logs:
	docker compose -f ../infra/docker-compose.yml logs -f api

test:
	pytest -q

run:
	uvicorn backend.app.main:app --reload --port 8080
