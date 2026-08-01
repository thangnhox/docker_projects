#!/bin/bash

echo "[squid] waiting for WARP proxy..."
until nc -z 127.0.0.1 40000; do sleep 1; done

echo "[squid] starting..."
exec /usr/sbin/squid -N -d 1
