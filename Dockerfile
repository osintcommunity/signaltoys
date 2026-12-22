# Signal Toys: one container for local use
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    SIGNALTOYS_HOST=0.0.0.0 \
    SIGNALTOYS_PORT=8080 \
    SIGNALTOYS_ALLOWED_HOSTS=localhost,127.0.0.1 \
    SIGNALTOYS_DB=/app/state/signaltoys.db \
    SIGNALTOYS_CONFIG_DIR=/app/state/config \
    WATCHLIST_DIR=/app/state \
    DATA_DIR=/app/data

# Tor: lets Settings → Network / OPSEC → "Start Tor" work inside the container too
RUN apt-get update \
 && apt-get install -y --no-install-recommends tor \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
RUN useradd --create-home --uid 10001 signaltoys \
 && mkdir -p /app/state /app/data \
 && if [ -f watchlist.json ] && [ ! -f /app/state/watchlist.json ]; then cp watchlist.json /app/state/; fi \
 && chown -R signaltoys:signaltoys /app/state
USER signaltoys

VOLUME ["/app/state"]
EXPOSE 8080

# One worker keeps the caches and the area-monitor scheduler in one process; 180 s timeout for long scans
CMD ["gunicorn", "--workers", "1", "--threads", "16", "--timeout", "180", "--bind", "0.0.0.0:8080", "app_v2:app"]
