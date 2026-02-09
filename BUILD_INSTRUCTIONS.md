# Building FamilyHub OS

## Quick Start

To build the FamilyHub OS image:

```bash
# Copy the example config file
cp config.familyhub.example config

# (Optional) Edit config to customize settings
# nano config

# Build the image (will take 1-3 hours)
sudo ./build.sh

# The final image will be in the deploy/ directory
ls -lh deploy/*.img
```

## What Gets Built

The build process creates a custom Raspberry Pi OS image that includes:

1. **Base System** (stage0-stage2): Minimal Raspberry Pi OS Lite
2. **FamilyHub Layer** (stage-familyhub): Custom dashboard and optimizations

## Build Output

- Image name: `familyhub-os-<release>-armhf-familyhub.img`
- Location: `deploy/` directory
- Compressed versions (.xz) are also created

## Configuration

The `config` file contains all build settings. Key settings:

- `IMG_NAME`: Base name for the image (`familyhub-os`)
- `FIRST_USER_NAME`/`FIRST_USER_PASS`: Default credentials
- `ENABLE_SSH`: SSH enabled by default for initial setup
- `TARGET_HOSTNAME`: Sets hostname to `familyhub`

## Customization

### Adding Packages

Edit `stage-familyhub/00-install-packages/00-packages` and add package names (one per line).

### Modifying the Application

Application files are in:
```
stage-familyhub/00-install-packages/files/opt/familyhub/app/
```

### Changing Boot Configuration

Edit `stage-familyhub/01-boot-config/00-run.sh` to modify `/boot/config.txt` settings.

## Docker Build (Alternative)

If you prefer to build in Docker:

```bash
./build-docker.sh
```

This avoids installing dependencies on your host system.

## Incremental Builds

After the first build, you can modify stages and rebuild:

```bash
# Only rebuild stage-familyhub
SKIP_IMAGES="stage3,stage4,stage5" STAGE_LIST="stage-familyhub" sudo ./build.sh
```

## Troubleshooting

### Build fails with "command not found"

Install missing dependencies:
```bash
sudo apt install -y coreutils quilt parted qemu-user-static debootstrap zerofree \
  zip dosfstools e2fsprogs libarchive-tools libcap2-bin grep rsync xz-utils \
  file git curl bc gpg pigz xxd arch-test bmap-tools kmod
```

### Out of disk space

Builds require ~10-15GB of free space. Clean work directory:
```bash
sudo rm -rf work/
```

### Permission errors

Run with sudo:
```bash
sudo ./build.sh
```

## Build Environment

Tested on:
- Ubuntu 22.04/24.04
- Debian 11/12
- Raspberry Pi OS

Requires:
- ~10-15GB free disk space
- 4GB+ RAM
- Internet connection
