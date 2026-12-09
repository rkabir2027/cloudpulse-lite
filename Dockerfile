
# ==========================================
# Stage 1: Build Python dependencies
# ==========================================
FROM python:3.12-slim AS builder

WORKDIR /build

RUN python -m venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"

COPY app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt


# ==========================================
# Stage 2: Production runtime
# ==========================================
FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH" \
    APP_VERSION="1.0.0" \
    APP_ENV="Production"

WORKDIR /app

COPY --from=builder /opt/venv /opt/venv

RUN groupadd --gid 10001 appuser && \
    useradd --uid 10001 --gid 10001 \
    --no-create-home --shell /usr/sbin/nologin appuser

COPY app/app.py .
COPY app/templates/ ./templates/

USER appuser

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=5s \
    --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=3)" || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "--access-logfile", "-", "--error-logfile", "-", "app:app"]
