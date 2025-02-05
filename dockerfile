FROM python:3.12.3-bookworm

ENV PYTHONFAULTHANDLER=1 \
  PYTHONUNBUFFERED=1 \
  PYTHONHASHSEED=random \
  PIP_NO_CACHE_DIR=off \
  PIP_DISABLE_PIP_VERSION_CHECK=on \
  PIP_DEFAULT_TIMEOUT=100 \
  POETRY_NO_INTERACTION=1 \
  POETRY_VIRTUALENVS_CREATE=false \
  POETRY_CACHE_DIR='/var/cache/pypoetry' \
  POETRY_HOME='/usr/local' \
  POETRY_VERSION=1.8.4 \
  DEBIAN_FRONTEND=noninteractive \
  PYTHONDONTWRITEBYTECODE=1 \
  PYTHONUNBUFFERED=1

  RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libsm6 \
    libxrender1 \
    libxext6 \
    libatk-bridge2.0-0\
    libatspi2.0-0\
    libgbm1\
    libxkbcommon0\
    openjdk-17-jdk \
    curl wget git \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /src
COPY . /src
ENV PYTHONPATH=/src/
RUN  rm -rf /src/poetry.lock
RUN curl -sSL https://install.python-poetry.org | python3 -
RUN poetry install --no-root
RUN poetry run playwright install
RUN poetry run playwright install-deps

RUN cp -n .example.secrets.toml .secrets.toml || true
RUN poetry run pytest tests/teste.py

CMD ["bash", "-c", "poetry run pytest $(cat ./assets/tmp/ciot.txt)"]
