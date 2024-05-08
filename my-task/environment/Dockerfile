FROM rust:1.78.0-bookworm

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /workspace

RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 python3-pip nodejs npm ca-certificates make \
    && rm -rf /var/lib/apt/lists/*

COPY . .

RUN set -eux; \
    cd apps/web && npm ci --no-audit --no-fund; \
    cd /workspace/services/audio-worker && cargo build

CMD ["bash"]
