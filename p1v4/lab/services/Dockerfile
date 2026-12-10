# The lab's fictional help desk and chat: one image, two services.
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-venv && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /app/
COPY wheels/ /tmp/wheels/
RUN python3 -m venv /app/venv && /app/venv/bin/pip install --no-cache-dir --no-index --find-links /tmp/wheels -r /app/requirements.txt && rm -rf /tmp/wheels
COPY ticketing.py chat.py /app/
WORKDIR /app
ENV PATH=/app/venv/bin:$PATH PYTHONUNBUFFERED=1
