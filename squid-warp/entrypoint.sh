#!/bin/bash

# Start warp-svc temporarily in background to register/connect
warp-svc &
sleep 3

# Register WARP (if not already registered)
warp-cli --accept-tos registration new || true

# Set WARP mode to proxy and set local port to 40000
warp-cli --accept-tos mode proxy || true
warp-cli --accept-tos proxy port 40000 || true

# Connect to Cloudflare WARP
warp-cli --accept-tos connect || true

# Kill the background warp-svc so Supervisor can manage it cleanly
pkill warp-svc
sleep 1

# Start Supervisor to manage both services
exec /usr/bin/supervisord -c /etc/supervisor/conf.d/supervisord.conf
