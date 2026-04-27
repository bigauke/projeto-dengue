FROM apache/airflow:2.7.1-python3.11

USER root
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential libpq-dev && apt-get clean

USER airflow
# Instalando o uv conforme boas práticas modernas
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

COPY pyproject.toml .
# Instalando dependências no ambiente do Airflow
RUN uv pip install --no-cache-dir -r pyproject.toml