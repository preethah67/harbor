FROM python:3.11-slim
RUN pip install pytest
WORKDIR /app
COPY input.json /app/input.json