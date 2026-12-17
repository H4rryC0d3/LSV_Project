#!/usr/bin/env bash
set -e
printf 'Target pre-checks (does not install packages):\n'
hostname
uname -a
python3 --version
printf '\nDevice nodes currently present:\n'
ls -l /dev/i2c-* /dev/gpiochip* /dev/tty* 2>/dev/null || true
printf '\nYocto/RubikPi package installation depends on your image build.\n'
