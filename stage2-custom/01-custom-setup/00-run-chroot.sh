#!/bin/bash -e

# Create a custom welcome message
cat > /etc/motd << 'EOF'
  ____          _                    ____  _ 
 / ___|   _ ___| |_ ___  _ __ ___   |  _ \(_)
| |  | | | / __| __/ _ \| '_ ` _ \  | |_) | |
| |__| |_| \__ \ || (_) | | | | | | |  __/| |
 \____\__,_|___/\__\___/|_| |_| |_| |_|   |_|

Welcome to your Custom Raspberry Pi OS Build!
Built with pi-gen on $(date -u +"%Y-%m-%d %H:%M:%S UTC")

Installed custom packages: htop, tmux, vim, curl, wget, git, python3
EOF

# Create a custom info script
cat > /usr/local/bin/sysinfo << 'EOF'
#!/bin/bash
echo "=== System Information ==="
echo "Hostname: $(hostname)"
echo "OS: $(cat /etc/os-release | grep PRETTY_NAME | cut -d'"' -f2)"
echo "Kernel: $(uname -r)"
echo "Uptime: $(uptime -p)"
echo "Memory: $(free -h | awk '/^Mem:/ {print $3 "/" $2}')"
echo "Disk: $(df -h / | awk 'NR==2 {print $3 "/" $2 " (" $5 " used)"}')"
echo "IP Address: $(hostname -I | awk '{print $1}')"
echo "CPU Temp: $(vcgencmd measure_temp 2>/dev/null || echo 'N/A')"
EOF

chmod +x /usr/local/bin/sysinfo

# Create .bashrc additions for the pi user
cat >> /home/${FIRST_USER_NAME}/.bashrc << 'EOF'

# Custom aliases
alias ll='ls -lah'
alias update='sudo apt update && sudo apt upgrade -y'
alias temp='vcgencmd measure_temp'

# Show system info on login
if [ -f /usr/local/bin/sysinfo ]; then
    /usr/local/bin/sysinfo
fi
EOF
