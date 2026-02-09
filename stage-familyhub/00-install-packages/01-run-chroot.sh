#!/bin/bash -e
# FamilyHub OS Setup Script (runs in chroot)

echo "=== Setting up FamilyHub OS ==="

# Configure ZRAM (60% of RAM as swap)
if [ -f /etc/default/zramswap ]; then
  sed -i 's/#PERCENT=50/PERCENT=60/' /etc/default/zramswap 2>/dev/null || true
  sed -i 's/PERCENT=50/PERCENT=60/' /etc/default/zramswap 2>/dev/null || true
fi

# Create directory structure
mkdir -p /opt/familyhub/app/services
mkdir -p /opt/familyhub/app/templates
mkdir -p /opt/familyhub/app/static
mkdir -p /opt/familyhub/config
mkdir -p /opt/familyhub/data
mkdir -p /opt/familyhub/logs
mkdir -p /etc/systemd/system/mosquitto.service.d

# Set ownership (pi user has UID 1000)
chown -R 1000:1000 /opt/familyhub/data
chown -R 1000:1000 /opt/familyhub/logs

# Create Python virtual environment with system site packages
python3 -m venv --system-site-packages /opt/familyhub/venv
chown -R 1000:1000 /opt/familyhub/venv

# Configure Nginx
rm -f /etc/nginx/sites-enabled/default
ln -sf /etc/nginx/sites-available/familyhub /etc/nginx/sites-enabled/

# Enable services
systemctl enable familyhub.service
systemctl enable familyhub-automation.service
systemctl enable familyhub-smarthome.service
systemctl enable familyhub-dashboard.service
systemctl enable mosquitto
systemctl enable nginx

# Set up autologin for pi user on tty1
mkdir -p /etc/systemd/system/getty@tty1.service.d
cat > /etc/systemd/system/getty@tty1.service.d/autologin.conf <<'EOF'
[Service]
ExecStart=
ExecStart=-/sbin/agetty --autologin pi --noclear %I $TERM
EOF

echo "FamilyHub OS setup complete"
