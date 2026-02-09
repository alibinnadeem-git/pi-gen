#!/bin/bash
set -e

DB="/opt/familyhub/data/familyhub.db"
SCHEMA="/opt/familyhub/app/schema.sql"

mkdir -p /opt/familyhub/data

if [ ! -f "$DB" ]; then
  sqlite3 "$DB" < "$SCHEMA"
fi

if [ ! -f /home/pi/.bash_profile ]; then
  touch /home/pi/.bash_profile
  chown pi:pi /home/pi/.bash_profile
fi

if ! grep -q "startx" /home/pi/.bash_profile; then
  cat >> /home/pi/.bash_profile <<'EOP'
if [ -z "$DISPLAY" ] && [ "$(tty)" = "/dev/tty1" ]; then
  startx
fi
EOP
fi

touch /opt/familyhub/data/.firstboot_done
