.PHONY: db-up db-down makemigrations migrate run freeze

db-up:
	cd storage && docker build -t my-postgres . && docker run -d -p 5432:5432 --name pg-db my-postgres

db-down:
	docker stop pg-db && docker rm pg-db

makemigrations:
	cd core && python3 manage.py makemigrations

migrate:
	cd core && python3 manage.py migrate

run:
	cd core && python3 manage.py runserver

freeze:
	cd core && pip3 freeze > requirements.txt