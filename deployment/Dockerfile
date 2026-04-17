# ── Build stage ──────────────────────────────────────────────────────────────
FROM python:3.13-slim AS build

ENV USERNAME=app

# System deps (add more here if native extensions are needed)
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc \
    && rm -rf /var/lib/apt/lists/*

COPY ./src         /app/src
COPY pyproject.toml poetry.lock README.md /app/

WORKDIR /app

# Build a wheel and install it — Poetry itself is NOT present in final image
RUN pip install --upgrade pip \
    && pip install poetry \
    && poetry build --format wheel \
    && pip install dist/*.whl \
    && rm -rf /root/.cache/pip

# Non-root user for runtime security
RUN groupadd -g 999 ${USERNAME} \
    && useradd -u 999 -g 999 -s /sbin/nologin -c "Docker image user" ${USERNAME} \
    && mkdir -p /data \
    && chown -R 999:999 /data \
    && chmod -R 750 /data

COPY --chown=${USERNAME}:${USERNAME} ./deployment/entrypoints/*.sh /usr/local/bin/
RUN chmod +x /usr/local/bin/*.sh

WORKDIR /usr/local/lib/python3.13/site-packages/

USER ${USERNAME}

# ── Final stage ───────────────────────────────────────────────────────────────
FROM build AS final
