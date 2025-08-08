# Use an appropriate base image
FROM python:3.13-slim as base


WORKDIR /app
 
# Update and install dependencies
RUN apt-get update && apt-get install -y \
    curl \
    gnupg \
    && rm -rf /var/lib/apt/lists/*
 
# install UV
RUN pip install uv
# COPY configenv/ configenv/

  
# COPY .devcontainer/post_create_command.sh post_create_command.sh
# COPY .devcontainer/start.sh start.sh
# RUN sh post_create_command.sh
# RUN chmod +x start.sh

ENV PYTHONPATH="src:src"
ENV PATH="/app/.venv/bin:$PATH"