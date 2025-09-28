#!/usr/bin/env bash
set -euo pipefail
docker compose build
docker compose up -d server
echo "Server is up. Starting client in attached mode..."
docker compose run --rm client
