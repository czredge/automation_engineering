FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-venv \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /app/
COPY wheels/ /tmp/wheels/
RUN python3 -m venv /app/venv && /app/venv/bin/pip install --no-cache-dir --no-index --find-links /tmp/wheels -r /app/requirements.txt \
    && rm -rf /tmp/wheels
COPY monitor.py rules.yaml /app/
RUN groupadd --system --gid 10002 monitor && useradd --system --uid 10002 --gid 10002 --no-create-home monitor
USER monitor
WORKDIR /app
ENV PATH=/app/venv/bin:$PATH PYTHONUNBUFFERED=1
HEALTHCHECK --interval=30s --timeout=5s --start-period=40s CMD ["python", "-c", "import os,sys,time; sys.exit(time.time() - os.path.getmtime('/tmp/alive') > 90)"]
CMD ["uvicorn", "monitor:app", "--host", "127.0.0.1", "--port", "8700"]
