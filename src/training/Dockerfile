# Training container
FROM python:3.11-slim AS training

RUN groupadd -r ztea && useradd -r -g ztea -u 1000 ztea

WORKDIR /app

COPY src/training/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/training/ .

USER ztea

ENTRYPOINT ["python", "train.py"]
