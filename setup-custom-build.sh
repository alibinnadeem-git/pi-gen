#!/bin/bash
set -e

echo "=========================================="
echo "Custom Raspberry Pi OS - Build Setup"
echo "=========================================="
echo ""

# Check if config exists
if [ -f config ]; then
    echo "✓ config file already exists"
else
    echo "Creating config file from example..."
    cp config.example config
    echo "✓ config file created"
fi

# Create SKIP files
echo "Creating SKIP files for stages 3, 4, and 5..."
touch stage3/SKIP stage4/SKIP stage5/SKIP
echo "✓ SKIP files created (building lite system only)"

# Verify custom stage exists
if [ -d stage2-custom ]; then
    echo "✓ Custom stage directory exists"
else
    echo "⚠ Warning: stage2-custom directory not found!"
fi

# Check for required tools
echo ""
echo "Checking for required tools..."

# Check for docker
if command -v docker &> /dev/null; then
    echo "✓ Docker is installed"
    DOCKER_AVAILABLE=1
else
    echo "✗ Docker not found (optional, but recommended)"
    DOCKER_AVAILABLE=0
fi

# Check for debootstrap
if command -v debootstrap &> /dev/null; then
    echo "✓ debootstrap is installed"
else
    echo "✗ debootstrap not found (required for native build)"
fi

# Check for qemu-user-static
if command -v qemu-arm-static &> /dev/null; then
    echo "✓ qemu-arm-static is installed"
else
    echo "✗ qemu-arm-static not found (required for ARM emulation)"
fi

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""

if [ $DOCKER_AVAILABLE -eq 1 ]; then
    echo "You can now build with:"
    echo "  ./build-custom.sh"
    echo "  OR"
    echo "  ./build-docker.sh"
else
    echo "You can now build with:"
    echo "  ./build-custom.sh"
    echo "  OR"
    echo "  sudo ./build.sh"
fi

echo ""
echo "Edit the 'config' file to customize your build"
echo "See BUILD_INSTRUCTIONS.md for detailed documentation"
echo ""
