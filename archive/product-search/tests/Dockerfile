FROM python:3.12-slim

RUN pip install pytest==8.4.1 pytest-json-ctrf==0.3.5 fastapi httpx

WORKDIR /app

RUN mkdir -p /app
COPY . /tests/