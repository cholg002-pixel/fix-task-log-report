FROM python:3.12-slim@sha256:REPLACE_WITH_DIGEST_FROM_DOCKER_PULL

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
