FROM mcr.microsoft.com/playwright/python:3.12-slim

ENV PLAYWRIGHT_LAUNCH_OPTIONS '{"headless": true}'
ENV POETRY_VERSION=1.8.3

RUN pip install "poetry==$POETRY_VERSION"
RUN poetry config virtualenvs.create false

# 3. DIRETÓRIO DE TRABALHO
WORKDIR /app


COPY pyproject.toml poetry.lock Makefile ./

# Instala as dependências do projeto
RUN poetry install --no-root --only main

