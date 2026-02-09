# Custom Raspberry Pi OS Build Instructions

This repository contains a customized pi-gen configuration to build a personalized Raspberry Pi OS image.

## Build Configuration

The build is configured through the `config` file with the following customizations:

### Image Settings
- **Image Name**: `custom-raspios`
- **Release Name**: `Custom Pi Build`
- **Base Release**: Debian Trixie (current stable)

### Localization
- **Locale**: en_US.UTF-8
- **Timezone**: America/New_York
- **Keyboard**: US layout

### System Settings
- **Hostname**: custom-pi
- **Default User**: pi (password: raspberry)
  - ⚠️ **Security Warning**: Default credentials are enabled for testing. Change the password immediately after first boot!
- **SSH**: Enabled by default
- **WiFi Country**: US

### Custom Packages Included
The custom build includes these additional packages:
- htop - Interactive process viewer
- tmux - Terminal multiplexer
- vim - Advanced text editor
- curl/wget - Download utilities
- git - Version control
- python3-pip - Python package manager
- python3-venv - Python virtual environments

### Custom Features
- Custom welcome message (MOTD)
- System information script (`sysinfo` command)
- Helpful bash aliases (ll, update, temp)
- Automatic system info display on login

## Build Requirements

### System Dependencies
Install required packages on your build system:
```bash
sudo apt install coreutils quilt parted qemu-user-static debootstrap zerofree zip \
dosfstools e2fsprogs libarchive-tools libcap2-bin grep rsync xz-utils file git curl bc \
gpg pigz xxd arch-test bmap-tools kmod
```

### Disk Space
- Minimum: 15-20 GB free space
- Recommended: 25+ GB for comfortable builds

## Building the Image

### Option 1: Native Build (Debian/Ubuntu systems)

1. Ensure all dependencies are installed
2. Enable ARM emulation:
   ```bash
   sudo modprobe binfmt_misc
   sudo mount -t binfmt_misc binfmt_misc /proc/sys/fs/binfmt_misc
   ```

3. Run the build:
   ```bash
   sudo ./build.sh
   ```

### Option 2: Docker Build (Any Linux distribution)

1. Build using Docker (recommended for non-Debian systems):
   ```bash
   ./build-docker.sh
   ```

2. To continue after an error:
   ```bash
   CONTINUE=1 ./build-docker.sh
   ```

3. To preserve the build container:
   ```bash
   PRESERVE_CONTAINER=1 ./build-docker.sh
   ```

## Build Output

After a successful build, you'll find:
- **Location**: `deploy/` directory
- **Image Format**: `.img.xz` (compressed with xz)
- **Filename**: `custom-raspios-lite-armhf-[date].img.xz`

## Writing the Image

1. Extract the image:
   ```bash
   unxz deploy/*.img.xz
   ```

2. Write to SD card (replace /dev/sdX with your SD card device):
   ```bash
   sudo dd if=deploy/*.img of=/dev/sdX bs=4M status=progress conv=fsync
   ```

   Or use a tool like:
   - Raspberry Pi Imager
   - Balena Etcher
   - `dd` command (Linux/Mac)

## First Boot

1. Insert SD card into Raspberry Pi
2. Connect to network (Ethernet or WiFi)
3. Boot the device
4. **Important**: Change the default password immediately!
   ```bash
   passwd
   ```

## Customizing the Build

### Adding More Packages
Edit `stage2-custom/00-custom-packages/00-packages` and add package names (one per line).

### Adding Custom Scripts
Create executable scripts in `stage2-custom/01-custom-setup/`:
- `00-run.sh` - Runs on the host system
- `00-run-chroot.sh` - Runs inside the image chroot

### Changing Configuration
Edit the `config` file to modify:
- IMG_NAME - Change the output image name
- LOCALE_DEFAULT - Change system locale
- TIMEZONE_DEFAULT - Change timezone
- TARGET_HOSTNAME - Change hostname
- And many more options (see README.md)

### Building Full Desktop Version
To build with the full desktop environment:
1. Remove SKIP files:
   ```bash
   rm stage3/SKIP stage4/SKIP stage5/SKIP
   ```
2. Update STAGE_LIST in config:
   ```bash
   STAGE_LIST="stage0 stage1 stage2 stage2-custom stage3 stage4 stage5"
   ```

## Troubleshooting

### Build Fails with "binfmt_misc" Error
```bash
sudo modprobe binfmt_misc
sudo update-binfmts --enable
```

### Not Enough Disk Space
The build requires significant space. Consider:
- Using a separate partition with more space
- Setting WORK_DIR in config to point to a larger filesystem

### Build Hangs or Fails
- Check logs in `work/` directory
- Try Docker build method if native build fails
- Ensure you have a stable internet connection for package downloads

## Security Considerations

⚠️ **Important Security Notes**:
1. The default user "pi" with password "raspberry" is enabled
2. SSH is enabled by default
3. Always change default credentials on first boot
4. Consider disabling password authentication and using SSH keys
5. Keep the system updated: `sudo apt update && sudo apt upgrade`

## Build Time

Expected build times (approximate):
- Lite system (stage 0-2): 30-60 minutes
- With custom stage: +5-10 minutes
- Full desktop: 2-4 hours

Times vary based on:
- Internet connection speed
- System performance
- Using native vs Docker build

## Additional Resources

- [Official pi-gen Documentation](https://github.com/RPi-Distro/pi-gen)
- [Raspberry Pi Documentation](https://www.raspberrypi.org/documentation/)
- [Debian ARM Wiki](https://wiki.debian.org/RaspberryPi)

## License

This configuration follows the same license as pi-gen. See LICENSE file for details.
