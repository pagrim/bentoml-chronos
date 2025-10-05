FROM python:3.10-slim

RUN rm -rf /var/lib/apt/lists/* && apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates gnupg2 bash build-essential git
