#!/bin/bash
# Launcher script for Tristanian Translator GUI

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Change to script directory
cd "$SCRIPT_DIR"

# Run the GUI
python3 tristeng_gui.py