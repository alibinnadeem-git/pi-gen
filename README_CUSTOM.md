# Custom Raspberry Pi OS Build

A ready-to-use configuration for building a customized Raspberry Pi OS image with pi-gen.

## 🎯 Quick Start

```bash
# 1. Set up the build environment
./setup-custom-build.sh

# 2. Build the custom image
./build-custom.sh
```

That's it! Your custom Raspberry Pi OS image will be built and ready in the `deploy/` directory.

## 📦 What You Get

### Pre-configured Image Settings
- **Base**: Raspberry Pi OS Lite (minimal, fast)
- **Hostname**: custom-pi
- **User**: pi / password: raspberry ⚠️
- **SSH**: Enabled by default
- **Locale**: en_US.UTF-8
- **Timezone**: America/New_York
- **Keyboard**: US layout

### Additional Software Included
- **Development**: vim, git, curl, wget
- **System Tools**: htop, tmux
- **Python**: python3-pip, python3-venv
- **Custom Utilities**: sysinfo command, helpful aliases

### Custom Features
- Personalized welcome message (MOTD)
- System information script (`sysinfo`)
- Bash aliases: `ll`, `update`, `temp`
- Auto-display system stats on login

## 📁 Project Structure

```
pi-gen/
├── config.example              # Example configuration (copy to 'config')
├── stage2-custom/              # Custom build stage
│   ├── 00-custom-packages/     # Additional packages to install
│   │   └── 00-packages
│   ├── 01-custom-setup/        # Custom setup scripts
│   │   └── 00-run-chroot.sh
│   └── prerun.sh
├── setup-custom-build.sh       # Initial setup script
├── build-custom.sh             # Automated build script
├── BUILD_INSTRUCTIONS.md       # Detailed build guide
└── CUSTOM_BUILD_README.md      # Quick reference guide
```

## 🚀 Build Methods

### Method 1: Automated Build (Recommended)
```bash
./build-custom.sh
```
Automatically detects Docker and uses the best build method.

### Method 2: Docker Build
```bash
./build-docker.sh
```
Works on any Linux distribution with Docker installed.

### Method 3: Native Build
```bash
sudo ./build.sh
```
Requires Debian/Ubuntu with all dependencies installed.

## ⚙️ Customization

### Change Basic Settings
Edit the `config` file:
```bash
IMG_NAME='my-custom-os'          # Image filename
TARGET_HOSTNAME='my-pi'          # System hostname
TIMEZONE_DEFAULT='Europe/London' # Your timezone
FIRST_USER_PASS='your-password'  # User password
```

### Add More Packages
Edit `stage2-custom/00-custom-packages/00-packages`:
```
htop
tmux
vim
your-package-name
another-package
```

### Add Custom Scripts
Create scripts in `stage2-custom/01-custom-setup/`:
- `XX-run-chroot.sh` - Runs inside the image during build
- `XX-run.sh` - Runs on the build host

### Build Full Desktop
Remove SKIP files and update config:
```bash
rm stage3/SKIP stage4/SKIP stage5/SKIP
```
Edit `config` to include all stages:
```bash
STAGE_LIST="stage0 stage1 stage2 stage2-custom stage3 stage4 stage5"
```

## 💾 Using the Built Image

### Extract and Write to SD Card
```bash
# Extract the compressed image
unxz deploy/*.img.xz

# Write to SD card (replace /dev/sdX with your SD card)
sudo dd if=deploy/*.img of=/dev/sdX bs=4M status=progress conv=fsync
```

### Or Use GUI Tools
- [Raspberry Pi Imager](https://www.raspberrypi.org/software/)
- [Balena Etcher](https://www.balena.io/etcher/)

### First Boot Checklist
1. ✅ Insert SD card into Raspberry Pi
2. ✅ Connect to network (Ethernet recommended for first boot)
3. ✅ Power on the device
4. ✅ SSH: `ssh pi@custom-pi.local` or `ssh pi@<IP_ADDRESS>`
5. ⚠️ **IMMEDIATELY change the password**: `passwd`

## 📚 Documentation

- **CUSTOM_BUILD_README.md** - Quick reference guide
- **BUILD_INSTRUCTIONS.md** - Complete build documentation
- **README.md** - Original pi-gen documentation

## 🔧 Requirements

### For Docker Build
- Docker installed and running
- 20+ GB free disk space
- Stable internet connection

### For Native Build
- Debian/Ubuntu Linux
- Root access (sudo)
- Required packages (see BUILD_INSTRUCTIONS.md)
- 20+ GB free disk space

## ⏱️ Build Time

- **Lite system** (default): 30-60 minutes
- **Full desktop**: 2-4 hours
- Varies based on internet speed and system performance

## ⚠️ Security Warnings

This build includes default credentials for convenience:
- Username: `pi`
- Password: `raspberry`
- SSH is enabled

**For production use:**
1. Change the default password immediately
2. Consider using SSH keys
3. Disable password authentication for SSH
4. Keep the system updated

## 🛠️ Troubleshooting

### Build fails with permission errors
```bash
# Ensure scripts are executable
chmod +x build-custom.sh setup-custom-build.sh
```

### Docker build fails
```bash
# Remove old container and try again
docker rm -v pigen_work
./build-docker.sh
```

### Need more disk space
```bash
# Edit config and change work directory
WORK_DIR="/path/to/large/disk/work"
```

### ARM emulation issues
```bash
sudo modprobe binfmt_misc
sudo update-binfmts --enable
```

## 📝 Examples

### Build for Different Region
```bash
# Edit config file
LOCALE_DEFAULT='en_GB.UTF-8'
TIMEZONE_DEFAULT='Europe/London'
KEYBOARD_KEYMAP='gb'
WPA_COUNTRY='GB'
```

### Add Docker to Image
```bash
# Add to stage2-custom/00-custom-packages/00-packages
docker.io
docker-compose
```

### Disable SSH (More Secure)
```bash
# Edit config file
ENABLE_SSH=0
```

## 🤝 Contributing

This is a custom configuration of the official pi-gen tool. For issues with:
- **Custom build configuration**: Open an issue in this repo
- **pi-gen itself**: See [RPi-Distro/pi-gen](https://github.com/RPi-Distro/pi-gen)

## 📄 License

This configuration follows the same license as pi-gen. See LICENSE file.

## 🔗 Resources

- [Raspberry Pi Documentation](https://www.raspberrypi.org/documentation/)
- [Official pi-gen Repository](https://github.com/RPi-Distro/pi-gen)
- [Debian ARM Wiki](https://wiki.debian.org/RaspberryPi)

---

**Ready to build?** Run `./setup-custom-build.sh` to get started! 🚀
