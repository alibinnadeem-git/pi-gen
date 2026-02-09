#!/bin/bash
set -e

xset -dpms
xset s off
xset s noblank

matchbox-window-manager &

ROT=$(sqlite3 /opt/familyhub/data/familyhub.db "SELECT value FROM settings WHERE key='display_rotation';" 2>/dev/null || echo "normal")
/usr/local/bin/familyhub-rotate.sh "${ROT:-normal}" || true

sleep 2

midori -e Fullscreen -a http://localhost
