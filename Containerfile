FROM python:3.14-slim-trixie
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ARG UID=1000
RUN useradd \
    --uid ${UID} \
    --shell "/usr/bin/bash" \
    --create-home \
    user

RUN mkdir -p /opt/portaudio-container \
    && chown user:user /opt/portaudio-container
WORKDIR /opt/portaudio-container/
COPY --chown=user:user ./pyproject.toml ./uv.lock ./
RUN uv sync --locked --no-cache --compile-bytecode

COPY --chown=user:user ./ ./

USER user
ENTRYPOINT ["uv", "run", "main.py"]
CMD []
