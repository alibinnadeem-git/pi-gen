#!/bin/bash
set -e

ROT="$1"
if [[ "$ROT" != "normal" && "$ROT" != "left" && "$ROT" != "right" && "$ROT" != "inverted" ]]; then
  exit 0
fi

export DISPLAY=:0
export XAUTHORITY=/home/pi/.Xauthority

OUT=$(xrandr | awk '/ connected primary/ {print $1; exit} / connected/ {print $1; exit}')
if [[ -n "$OUT" ]]; then
  xrandr --output "$OUT" --rotate "$ROT" || true
fi
