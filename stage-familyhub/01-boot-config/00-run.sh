#!/bin/bash -e
# Configure boot/config.txt for Pi 1 optimization

CONFIG="${ROOTFS_DIR}/boot/firmware/config.txt"
[ ! -f "$CONFIG" ] && CONFIG="${ROOTFS_DIR}/boot/config.txt"

# Backup original
if [ ! -f "${CONFIG}.familyhub.bak" ]; then
  cp "$CONFIG" "${CONFIG}.familyhub.bak"
fi

# Maximize RAM for CPU (Graphics don't need much for 2D web)
if ! grep -q "gpu_mem=64" "$CONFIG"; then
  echo "" >> "$CONFIG"
  echo "# FamilyHub: Reduce GPU memory to maximize system RAM" >> "$CONFIG"
  echo "gpu_mem=64" >> "$CONFIG"
fi

# Modest Overclock (Safe for most Pi 1s)
if ! grep -q "arm_freq=900" "$CONFIG"; then
  echo "" >> "$CONFIG"
  echo "# FamilyHub Overclock (Pi 1 optimization)" >> "$CONFIG"
  echo "arm_freq=900" >> "$CONFIG"
  echo "core_freq=250" >> "$CONFIG"
  echo "sdram_freq=450" >> "$CONFIG"
  echo "over_voltage=2" >> "$CONFIG"
fi
