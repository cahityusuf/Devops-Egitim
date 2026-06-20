#!/usr/bin/env bash
# Uzak Docker host'ta TEK SEFER çalıştırılır: ağ + nginx proxy + ilk (blue) sürüm.
# Sonraki sürümler pipeline'daki blue-green deploy ile kesintisiz gelir.
#
# Kullanım:  ./host-setup.sh [ilk-imaj]
#   örn:     ./host-setup.sh cahityusuf/example-project:latest

set -e
APP=example-app
NET=web-net
DIR=/opt/example-app
IMAGE="${1:-cahityusuf/example-project:latest}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

sudo mkdir -p "$DIR"
sudo cp "$SCRIPT_DIR/nginx.conf" "$DIR/nginx.conf"

docker network create "$NET" 2>/dev/null || true

# İlk sürüm (blue)
docker rm -f "${APP}-blue" 2>/dev/null || true
docker run -d --name "${APP}-blue" --network "$NET" -e App__Version=initial "$IMAGE"

# Kalıcı reverse proxy (80 portunu yalnız bu açar)
docker rm -f "${APP}-proxy" 2>/dev/null || true
docker run -d --name "${APP}-proxy" --network "$NET" -p 80:80 \
  -v "$DIR/nginx.conf:/etc/nginx/conf.d/default.conf:ro" \
  nginx:1.27-alpine

echo "Kurulum tamam -> http://<host>/  (aktif: ${APP}-blue)"
