#!/bin/bash
set -e

echo "[warp-init] waiting for warp-svc..."
until warp-cli --accept-tos status 2>/dev/null | grep -q "Status update"; do
  sleep 1
done

echo "[warp-init] registering (if needed)..."
warp-cli --accept-tos registration show >/dev/null 2>&1 || \
  warp-cli --accept-tos registration new

echo "[warp-init] normalizing state..."
warp-cli --accept-tos disconnect || true
warp-cli --accept-tos mode proxy
warp-cli --accept-tos proxy port 40000

echo "[warp-init] connecting..."
warp-cli --accept-tos connect

echo "[warp-init] verifying proxy..."
until nc -z 127.0.0.1 40000; do sleep 1; done

echo "[warp-init] ready"
touch /tmp/warp-ready

exit 0
