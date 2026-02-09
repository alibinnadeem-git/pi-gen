# Getting Started with Your Custom Raspberry Pi OS Build

## 🎉 What Has Been Set Up

Your pi-gen repository is now configured to build a custom Raspberry Pi OS image with personalized settings and additional software.

## 📋 Files Created

### Documentation
- **README_CUSTOM.md** - Main custom build documentation (START HERE!)
- **CUSTOM_BUILD_README.md** - Quick reference guide
- **BUILD_INSTRUCTIONS.md** - Detailed build instructions
- **GETTING_STARTED.md** - This file

### Configuration
- **config.example** - Example configuration (template)
- **config** - Active configuration (gitignored, created by setup script)

### Scripts
- **setup-custom-build.sh** - Initial setup script
- **build-custom.sh** - Automated build script

### Custom Stage
- **stage2-custom/** - Custom build stage directory
  - `00-custom-packages/00-packages` - Additional packages list
  - `01-custom-setup/00-run-chroot.sh` - Custom setup script
  - `prerun.sh` - Stage initialization

## 🚀 Next Steps

### 1. Run Setup Script
```bash
./setup-custom-build.sh
```
This will:
- Create the `config` file from `config.example`
- Create SKIP files for stages 3, 4, 5
- Check for required tools
- Verify the environment

### 2. (Optional) Customize Settings
Edit the `config` file to personalize:
- Image name
- Hostname
- Timezone and locale
- User credentials
- And more...

### 3. Start the Build
```bash
./build-custom.sh
```
Or choose a specific build method:
- Docker: `./build-docker.sh`
- Native: `sudo ./build.sh`

### 4. Wait for Build to Complete
Expected time: 30-60 minutes for lite system

### 5. Flash Your Image
The built image will be in `deploy/` directory:
```bash
# Extract
unxz deploy/*.img.xz

# Flash to SD card
sudo dd if=deploy/*.img of=/dev/sdX bs=4M status=progress
```

## 📦 What's Included in Your Custom Build

### Base System
- Raspberry Pi OS Lite (Debian Trixie)
- Minimal footprint, fast boot

### Pre-configured Settings
- Hostname: `custom-pi`
- User: `pi` / Password: `raspberry` ⚠️
- SSH: Enabled
- Locale: en_US.UTF-8
- Timezone: America/New_York
- Keyboard: US layout

### Additional Software
- **Development**: vim, git, curl, wget
- **System tools**: htop, tmux
- **Python**: python3-pip, python3-venv

### Custom Features
- Custom welcome message
- `sysinfo` command for system information
- Helpful bash aliases (ll, update, temp)
- Auto-display system stats on login

## 🔧 Customization Options

### Add More Packages
Edit `stage2-custom/00-custom-packages/00-packages`:
```
package-name
another-package
```

### Change Settings
Edit `config` file:
```bash
IMG_NAME='your-name'
TARGET_HOSTNAME='your-hostname'
TIMEZONE_DEFAULT='Your/Timezone'
```

### Add Custom Scripts
Create new files in `stage2-custom/01-custom-setup/`:
- Name them with two-digit prefix (e.g., `02-run-chroot.sh`)
- Make them executable: `chmod +x filename`

### Build Full Desktop
```bash
rm stage3/SKIP stage4/SKIP stage5/SKIP
```
Edit config: `STAGE_LIST="stage0 stage1 stage2 stage2-custom stage3 stage4 stage5"`

## ⚙️ Requirements

### Minimum
- 20 GB free disk space
- Stable internet connection
- Docker OR Debian/Ubuntu with dependencies

### Recommended
- 25+ GB free space
- Fast internet connection
- Docker installed

## ⚠️ Important Security Notes

Your custom build includes default credentials:
- Username: `pi`
- Password: `raspberry`
- SSH enabled by default

**On first boot:**
1. Change the password: `passwd`
2. Update the system: `sudo apt update && sudo apt upgrade`
3. Consider using SSH keys instead of passwords

## 📖 Documentation

Read these for more details:
1. **README_CUSTOM.md** - Overview and quick start
2. **BUILD_INSTRUCTIONS.md** - Detailed build guide
3. **CUSTOM_BUILD_README.md** - Quick reference

## 🆘 Need Help?

### Build Issues
- Check BUILD_INSTRUCTIONS.md troubleshooting section
- Ensure enough disk space (20+ GB)
- Verify internet connection is stable

### Common Problems

**Permission denied**
```bash
chmod +x build-custom.sh setup-custom-build.sh
```

**Docker issues**
```bash
docker rm -v pigen_work
```

**ARM emulation**
```bash
sudo modprobe binfmt_misc
sudo update-binfmts --enable
```

## 🎯 Quick Command Reference

```bash
# Setup
./setup-custom-build.sh

# Build (auto-detect method)
./build-custom.sh

# Build with Docker
./build-docker.sh

# Build natively
sudo ./build.sh

# Check config
cat config

# View custom packages
cat stage2-custom/00-custom-packages/00-packages

# Clean build
sudo rm -rf work/ deploy/
```

## 🔗 Resources

- [Raspberry Pi Documentation](https://www.raspberrypi.org/documentation/)
- [Official pi-gen](https://github.com/RPi-Distro/pi-gen)
- [Debian on Raspberry Pi](https://wiki.debian.org/RaspberryPi)

---

**Ready to build your custom Raspberry Pi OS?**

Run: `./setup-custom-build.sh` and then `./build-custom.sh`

Happy building! 🚀
