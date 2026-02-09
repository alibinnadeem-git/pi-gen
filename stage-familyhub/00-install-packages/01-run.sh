#!/bin/bash -e
# FamilyHub OS File Installation (runs on host, copies to ROOTFS_DIR)

# Install application files
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/schema.sql "${ROOTFS_DIR}/opt/familyhub/app/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/db.py "${ROOTFS_DIR}/opt/familyhub/app/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/familyhub.py "${ROOTFS_DIR}/opt/familyhub/app/"

# Install service modules
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/services/mqtt_bus.py "${ROOTFS_DIR}/opt/familyhub/app/services/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/services/automation_engine.py "${ROOTFS_DIR}/opt/familyhub/app/services/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/services/weather.py "${ROOTFS_DIR}/opt/familyhub/app/services/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/services/rss.py "${ROOTFS_DIR}/opt/familyhub/app/services/"

# Install templates
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/base.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/home.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/calendar.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/tasks.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/chores.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/lists.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/notes.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/meals.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/devices.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/automations.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/templates/settings.html "${ROOTFS_DIR}/opt/familyhub/app/templates/"

# Install static files
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/static/app.css "${ROOTFS_DIR}/opt/familyhub/app/static/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/app/static/app.js "${ROOTFS_DIR}/opt/familyhub/app/static/"

# Install config files
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/config/familyhub.env "${ROOTFS_DIR}/opt/familyhub/config/"
install -v -m 644 -o 1000 -g 1000 files/opt/familyhub/config/familyhub.yaml "${ROOTFS_DIR}/opt/familyhub/config/"

# Install system scripts
install -v -m 755 files/usr/local/bin/familyhub-firstboot.sh "${ROOTFS_DIR}/usr/local/bin/"
install -v -m 755 files/usr/local/bin/familyhub-kiosk.sh "${ROOTFS_DIR}/usr/local/bin/"
install -v -m 755 files/usr/local/bin/familyhub-rotate.sh "${ROOTFS_DIR}/usr/local/bin/"

# Install X11 config
install -v -m 755 files/etc/X11/xinit/xinitrc "${ROOTFS_DIR}/etc/X11/xinit/"

# Install Nginx config
install -v -m 644 files/etc/nginx/sites-available/familyhub "${ROOTFS_DIR}/etc/nginx/sites-available/"

# Install systemd service files
install -v -m 644 files/etc/systemd/system/familyhub.service "${ROOTFS_DIR}/etc/systemd/system/"
install -v -m 644 files/etc/systemd/system/familyhub-automation.service "${ROOTFS_DIR}/etc/systemd/system/"
install -v -m 644 files/etc/systemd/system/familyhub-smarthome.service "${ROOTFS_DIR}/etc/systemd/system/"
install -v -m 644 files/etc/systemd/system/familyhub-dashboard.service "${ROOTFS_DIR}/etc/systemd/system/"
install -v -m 644 files/etc/systemd/system/mosquitto.service.d/override.conf "${ROOTFS_DIR}/etc/systemd/system/mosquitto.service.d/"

# Set up .bash_profile for pi user to start X on tty1
cat >> "${ROOTFS_DIR}/home/${FIRST_USER_NAME}/.bash_profile" <<'EOF'
if [ -z "$DISPLAY" ] && [ "$(tty)" = "/dev/tty1" ]; then
  startx
fi
EOF
chown 1000:1000 "${ROOTFS_DIR}/home/${FIRST_USER_NAME}/.bash_profile"
