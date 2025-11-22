FROM python:3.14-slim-trixie
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ARG UID=1000
RUN useradd \
    --uid ${UID} \
    --shell "/usr/bin/bash" \
    --create-home \
    user

RUN apt-get update -q \
    && apt-get install -q --no-install-recommends --yes \
    build-essential \
    portaudio19-dev \
    libasound2 \
    libasound2-plugins \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /opt/portaudio-container \
    && chown user:user /opt/portaudio-container
WORKDIR /opt/portaudio-container/
COPY --chown=user:user ./pyproject.toml ./uv.lock ./
RUN uv sync --locked --no-cache --compile-bytecode --no-dev

COPY --chown=user:user ./ ./

USER user
ENTRYPOINT ["/opt/portaudio-container/.venv/bin/python", "main.py"]
CMD ["list"]
