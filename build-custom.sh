#!/bin/bash
set -e

echo "=========================================="
echo "Custom Raspberry Pi OS Build Script"
echo "=========================================="
echo ""
echo "This script will build a custom Raspberry Pi OS image"
echo "with the following features:"
echo "  - Base: Raspberry Pi OS Lite (Debian Trixie)"
echo "  - Custom hostname: custom-pi"
echo "  - SSH enabled by default"
echo "  - Additional packages: htop, tmux, vim, git, python3, etc."
echo "  - Custom welcome message and system tools"
echo ""
echo "Build will take 30-60 minutes depending on your system."
echo "Press Ctrl+C to cancel, or wait 5 seconds to continue..."
echo ""

# Wait 5 seconds
sleep 5

echo "Starting build..."
echo ""

# Check if Docker is available
if command -v docker &> /dev/null; then
    echo "Docker detected. Using Docker build method..."
    echo ""
    ./build-docker.sh
else
    echo "Docker not detected. Using native build method..."
    echo "Note: This requires root privileges and all dependencies installed."
    echo ""
    
    # Check if running as root
    if [ "$EUID" -ne 0 ]; then
        echo "Native build requires root. Running with sudo..."
        sudo ./build.sh
    else
        ./build.sh
    fi
fi

echo ""
echo "=========================================="
echo "Build Complete!"
echo "=========================================="
echo ""
echo "Your custom image is available in the deploy/ directory"
echo ""
echo "To write to SD card:"
echo "  1. Extract: unxz deploy/*.img.xz"
echo "  2. Write: sudo dd if=deploy/*.img of=/dev/sdX bs=4M status=progress"
echo "     (Replace /dev/sdX with your SD card device)"
echo ""
echo "Default credentials:"
echo "  Username: pi"
echo "  Password: raspberry"
echo "  ⚠️  IMPORTANT: Change password on first boot!"
echo ""
