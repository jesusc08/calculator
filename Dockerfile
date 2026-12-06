FROM docker.io/library/python:3.11-slim

WORKDIR /app

COPY requirements-dev.txt ./
RUN python3 -m pip install --no-cache-dir --upgrade pip \
 && if [ -f requirements-dev.txt ]; then python3 -m pip install --no-cache-dir -r requirements-dev.txt; fi \
 && python3 -m pip install --no-cache-dir pytest

COPY . .

CMD ["python3", "batch_runner.py", "data/normal.csv", "results.csv"]
