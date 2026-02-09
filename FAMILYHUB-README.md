# FamilyHub OS - Custom Raspberry Pi OS Build

FamilyHub OS is a custom Raspberry Pi OS image optimized for Raspberry Pi 1 devices, designed to run a family dashboard application with calendar, tasks, chores, smart home integration, and more.

## Features

- **Optimized for Raspberry Pi 1**: Includes ZRAM swap, CPU overclocking, and minimal GPU memory allocation
- **Lightweight Kiosk Mode**: Uses Matchbox window manager and Midori browser for minimal resource usage
- **Family Dashboard**: Web-based interface with:
  - Calendar and events
  - Task management
  - Chore tracking
  - Shopping lists
  - Notes
  - Meal planning
  - MQTT-based smart home device control
  - Time-based automations
  - Weather and RSS feed integration
- **Auto-start on Boot**: Configured to automatically start X11 and launch the dashboard in kiosk mode
- **Portrait/Landscape Support**: Dynamic screen orientation with automatic display rotation

## Building the Image

### Prerequisites

Install pi-gen dependencies:

```bash
sudo apt install coreutils quilt parted qemu-user-static debootstrap zerofree zip \
dosfstools e2fsprogs libarchive-tools libcap2-bin grep rsync xz-utils file git curl bc \
gpg pigz xxd arch-test bmap-tools kmod
```

### Build Process

1. Clone this repository (if not already done):
   ```bash
   git clone https://github.com/RPI-Distro/pi-gen.git
   cd pi-gen
   ```

2. The `config` file is already set up for FamilyHub OS. Review and modify if needed.

3. Run the build:
   ```bash
   sudo ./build.sh
   ```

4. The build process will take 1-3 hours depending on your system. The final image will be in the `deploy/` directory.

### Build Configuration

The build includes:
- `stage0`: Bootstrap
- `stage1`: Base system  
- `stage2`: Raspberry Pi OS Lite
- `stage-familyhub`: FamilyHub customizations

Stages 3-5 (desktop environment) are skipped to keep the image lightweight.

## Flashing the Image

Use Raspberry Pi Imager or dd to flash the image to an SD card:

```bash
# Find your SD card device
lsblk

# Flash the image (replace /dev/sdX with your SD card device)
sudo dd if=deploy/image_*.img of=/dev/sdX bs=4M status=progress conv=fsync
```

## First Boot

1. Insert the SD card into your Raspberry Pi 1
2. Connect HDMI display, keyboard, and power
3. The system will boot and automatically:
   - Run firstboot initialization
   - Create the FamilyHub database
   - Start all services
   - Launch X11 and open the dashboard in kiosk mode

Default credentials:
- Username: `pi`
- Password: `raspberry`

## Configuration

### Network Setup

On first boot, connect via SSH or use a keyboard to configure WiFi:

```bash
sudo raspi-config
# Navigate to System Options > Wireless LAN
```

### Accessing the Dashboard

- Locally: The dashboard opens automatically in kiosk mode
- Network: Access from other devices at `http://familyhub.local` or `http://<raspberry-pi-ip>`

### Environment Variables

Edit `/opt/familyhub/config/familyhub.env` to configure:

```bash
# Weather API (get free key from openweathermap.org)
WEATHER_API_KEY=your_api_key_here
WEATHER_CITY="Your City,Country Code"

# RSS Feed
RSS_URL=https://example.com/rss

# MQTT Broker (if using external broker)
MQTT_HOST=127.0.0.1
MQTT_PORT=1883
```

After changes, restart services:
```bash
sudo systemctl restart familyhub familyhub-automation familyhub-smarthome
```

### Display Rotation

The dashboard supports portrait and landscape modes:
- Use the "Switch" button in the web UI
- Or manually via Settings page
- Physical display rotation uses `xrandr` (can be disabled in settings)

## Services

FamilyHub OS runs these systemd services:

- `familyhub.service`: Main web application (Flask + Gunicorn)
- `familyhub-automation.service`: Time-based automation engine
- `familyhub-smarthome.service`: MQTT device state listener
- `mosquitto.service`: Local MQTT broker
- `nginx.service`: Reverse proxy

View service status:
```bash
sudo systemctl status familyhub
```

View logs:
```bash
sudo journalctl -u familyhub -f
```

## File Structure

```
/opt/familyhub/
├── app/
│   ├── familyhub.py          # Main Flask application
│   ├── db.py                 # Database helper functions
│   ├── schema.sql            # SQLite database schema
│   ├── services/             # Background services
│   │   ├── automation_engine.py
│   │   ├── mqtt_bus.py
│   │   ├── weather.py
│   │   └── rss.py
│   ├── templates/            # HTML templates
│   └── static/               # CSS and JavaScript
├── config/
│   ├── familyhub.env         # Environment variables
│   └── familyhub.yaml        # Application configuration
├── data/
│   └── familyhub.db          # SQLite database
├── logs/                     # Application logs
└── venv/                     # Python virtual environment
```

## Performance Optimizations

For Raspberry Pi 1:
- ZRAM swap enabled (60% of RAM)
- GPU memory reduced to 64MB
- CPU overclocked to 900MHz (safe for most Pi 1s)
- Lightweight Matchbox WM instead of full desktop
- Midori browser instead of Chromium
- System Python packages to reduce memory footprint

## Customization

### Adding New Features

Edit the application code in `/opt/familyhub/app/` and restart:
```bash
sudo systemctl restart familyhub
```

### Modifying the Build

1. Edit files in `stage-familyhub/`
2. Rebuild the image with `sudo ./build.sh`

### Adding Packages

Add package names to:
```
stage-familyhub/00-install-packages/00-packages
```

## Troubleshooting

### Dashboard not loading
```bash
# Check web service
sudo systemctl status familyhub nginx

# Check logs
sudo journalctl -u familyhub -n 50
```

### X11 not starting
```bash
# Check ~/.bash_profile
cat /home/pi/.bash_profile

# Manually start X
startx
```

### Database issues
```bash
# Reinitialize database
sudo rm /opt/familyhub/data/familyhub.db
sudo /usr/local/bin/familyhub-firstboot.sh
sudo systemctl restart familyhub
```

## License

This custom build is based on pi-gen and Raspberry Pi OS, which are licensed under the Apache 2.0 and various open source licenses.

FamilyHub application code is provided as-is for personal and educational use.

## Credits

- Built with [pi-gen](https://github.com/RPI-Distro/pi-gen)
- Based on Raspberry Pi OS
- Optimized for low-resource environments
