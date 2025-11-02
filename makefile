# .SILENT: install
SERVICE_NAME := e2e-tests
CONTAINER_NAME := $(shell basename $(PWD))-$(SERVICE_NAME)-1
SHELL := /bin/bash

export PATH := $(HOME)/.local/bin:$(PATH)

install:
	poetry install --no-root && poetry run playwright install

install-playwright:
	poetry run playwright install

copy-envs:
	@cp -n .example.secrets.toml .secrets.toml

run:
	@python -m pytest

run_headed:
	@python -m pytest --headed

debug:
	@PWDEBUG=1 python -m pytest

generate-list:
	poetry run pytest $(cat ./assets/tmp/testes.txt)

setup: ## Setup poetry environment -> Already have poetry installed? Run it here
	poetry shell

requirements: ## Export requirements file based on poetry packages
	poetry export -f requirements.txt --output requirements.txt --without-hashes

pre-commit: ## Run the pre-commit config
	poetry run pre-commit run -a

clean: ## Clean up
	@find ./ -name '*.pyc' -exec rm -f {} \;
	@find ./ -name 'Thumbs.db' -exec rm -f {} \;
	@find ./ -name '*~' -exec rm -f {} \;
	rm -rf .coverage
	rm -rf  coverage_html
	rm -rf .pytest_cache
	rm -rf .cache
	rm -rf build
	rm -rf dist
	rm -rf *.egg-info
	rm -rf htmlcov
	rm -rf .tox/
	rm -rf docs/_build
	rm -rf celerybeat-schedule
	rm -rf *.pyc
	rm -rf *__pycache__
menu:
	@poetry run python ./app/menu/menu.py

menu-batches:
	@poetry run python ./app/menu/menu_batch.py

new-scenario:
	@poetry run python ./app/template/create_template.py

generate-tests:
	@poetry run python ./app/menu/menu_generate_tests.py

generate-tests-mapper:
	@poetry run python ./app/menu/menu_generate_tests_mapper.py

.PHONY: test-container

test-container:
	@echo "1. Iniciando o serviço $(SERVICE_NAME) em modo detached..."
	# Inicia o serviço em modo detached (-d)
	docker compose up -d $(SERVICE_NAME)

	@echo "2. Anexando-se ao contêiner $(CONTAINER_NAME) para interação..."
	@echo "   Use Ctrl+P seguido de Ctrl+Q para desanexar sem parar o contêiner."
	# Anexa-se ao contêiner. O -t é para garantir o TTY, 
	# embora o Compose já deva fornecer.
	docker attach $(CONTAINER_NAME) 

# ----------------------------------------------------------------------
# COMANDO AUXILIAR: make stop
# ----------------------------------------------------------------------

.PHONY: stop

stop:
	@echo "Parando e removendo o contêiner..."
	# Derruba os serviços definidos no docker-compose.yml
	docker compose down