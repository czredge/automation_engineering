# The access-request workers: one image, two services (provisioner, auditor).
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-venv \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /app/
COPY wheels/ /tmp/wheels/
# install only from the wheels we downloaded and checked in: the build needs no internet, and gets the same versions every time
RUN python3 -m venv /app/venv && /app/venv/bin/pip install --no-cache-dir --no-index --find-links /tmp/wheels -r /app/requirements.txt \
    && rm -rf /tmp/wheels
COPY access_mq.py provisioner.py auditor.py health.py check_login.py /app/
RUN groupadd --system --gid 10001 access && useradd --system --uid 10001 --gid 10001 --no-create-home access
USER access
WORKDIR /app
ENV PATH=/app/venv/bin:$PATH PYTHONUNBUFFERED=1
HEALTHCHECK --interval=15s --timeout=5s --start-period=20s --retries=2 CMD ["python", "health.py"]
