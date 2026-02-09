# Custom Raspberry Pi OS Build - Quick Start

This is a customized pi-gen configuration ready to build your own Raspberry Pi OS image!

## What's Included

### Custom Configuration (config file)
- **Image Name**: custom-raspios
- **Hostname**: custom-pi
- **Locale**: en_US.UTF-8
- **Timezone**: America/New_York
- **Keyboard**: US layout
- **WiFi Country**: US
- **SSH**: Enabled by default
- **User**: pi / password: raspberry (⚠️ change on first boot!)

### Custom Stage (stage2-custom/)
Additional packages and customizations:
- **Development Tools**: vim, git, curl, wget
- **System Tools**: htop, tmux
- **Python**: python3-pip, python3-venv
- **Custom Scripts**: sysinfo command, custom MOTD
- **Bash Aliases**: ll, update, temp

### Build Type
- **Lite System**: Minimal Raspberry Pi OS (stage 0-2)
- **Build Time**: ~30-60 minutes
- **Disk Space**: ~15-20 GB required

## Quick Start

### Option 1: Simple Build (Recommended)
```bash
./build-custom.sh
```

### Option 2: Docker Build
```bash
./build-docker.sh
```

### Option 3: Native Build
```bash
sudo ./build.sh
```

## Files Created

### Configuration Files
- **config** - Main build configuration
- **stage2-custom/** - Custom stage with packages and scripts
  - `00-custom-packages/00-packages` - List of additional packages
  - `01-custom-setup/00-run-chroot.sh` - Custom setup script
  - `prerun.sh` - Stage initialization script
- **BUILD_INSTRUCTIONS.md** - Detailed build documentation
- **build-custom.sh** - Automated build script

### Skip Files
- **stage3/SKIP** - Skip desktop environment
- **stage4/SKIP** - Skip additional desktop packages
- **stage5/SKIP** - Skip full desktop system

## After Building

Your image will be in the `deploy/` directory:
- Format: `custom-raspios-lite-armhf-[date].img.xz`

### Write to SD Card

1. **Extract the image:**
   ```bash
   unxz deploy/*.img.xz
   ```

2. **Write to SD card:**
   ```bash
   sudo dd if=deploy/*.img of=/dev/sdX bs=4M status=progress conv=fsync
   ```
   Replace `/dev/sdX` with your SD card device

3. **Or use Raspberry Pi Imager** or Balena Etcher

## First Boot

1. Insert SD card and boot
2. Login with: `pi` / `raspberry`
3. **IMPORTANT**: Change password immediately!
   ```bash
   passwd
   ```

## Customization

### Add More Packages
Edit `stage2-custom/00-custom-packages/00-packages`:
```
htop
tmux
vim
your-package-here
```

### Change Configuration
Edit `config` file and modify any settings:
```bash
IMG_NAME='your-custom-name'
TARGET_HOSTNAME='your-hostname'
TIMEZONE_DEFAULT='Your/Timezone'
```

### Add Custom Scripts
Create new scripts in `stage2-custom/01-custom-setup/`:
- `01-run-chroot.sh` - Runs inside the image
- `01-run.sh` - Runs on the host system

### Build Full Desktop
Remove SKIP files and update config:
```bash
rm stage3/SKIP stage4/SKIP stage5/SKIP
```
Edit config:
```bash
STAGE_LIST="stage0 stage1 stage2 stage2-custom stage3 stage4 stage5"
```

## Troubleshooting

### Build Fails
- Check internet connection
- Ensure enough disk space (20+ GB)
- Try Docker build method

### Permission Errors
- Use `sudo` for native builds
- Check that scripts are executable

### ARM Emulation Issues
```bash
sudo modprobe binfmt_misc
sudo update-binfmts --enable
```

## Documentation

- **BUILD_INSTRUCTIONS.md** - Complete build guide
- **README.md** - Original pi-gen documentation
- [Raspberry Pi Documentation](https://www.raspberrypi.org/documentation/)

## Security Notes

⚠️ **WARNING**: This build includes default credentials!
- Username: `pi`
- Password: `raspberry`
- SSH is enabled by default

**Always change the password on first boot!**

For production use:
1. Change default password
2. Consider disabling password auth for SSH
3. Use SSH keys instead
4. Keep system updated

## What's Next?

After building, you can:
1. Test the image on a Raspberry Pi
2. Customize further and rebuild
3. Add more stages for additional features
4. Create automated deployment scripts
5. Share your custom configuration

Happy building! 🎉
