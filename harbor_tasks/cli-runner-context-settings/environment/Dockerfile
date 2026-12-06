FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y git

RUN pip install pytest==8.4.1

RUN git clone https://github.com/pallets/click.git . \
    && git checkout cf19179e8e2fd54c601378cec9e0d21bb12b6fb1 \
    && pip install -e .