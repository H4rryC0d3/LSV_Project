# LSV Framework — simple Python + pytest starter for RubikPi

This is a **Host-PC driven Linux System Validation starter framework**. The Host PC runs pytest and connects to RubikPi over SSH. It checks Linux information and can be extended for GPIO, I2C, UART, driver, stress and kernel-log tests.

> Safety/accuracy: generic Linux/SSH checks are implemented. GPIO/I2C/UART/custom-driver hardware tests are intentionally skipped until the real board, pin wiring, sensor datasheet and driver ioctl details are configured. Do not treat skipped tests as a hardware PASS. This framework cannot confirm hardware behavior without running on your board.

## Folder structure

```text
lsv_framework/
├── config/config.py             # IP, login and hardware settings
├── connection/ssh_connection.py # Local mode and SSH command execution
├── validation/linux_test.py     # Basic Linux system checks
├── target/                      # Existing target helper scripts (hardware-specific)
├── monitoring/kernel_logs.py    # Existing kernel log helper
├── tests/                       # pytest test cases grouped by phase
├── scripts/
│   ├── setup_host.sh            # Create venv and install host packages
│   ├── setup_target.sh          # Show target pre-check information
│   └── run_phase.sh             # Run a selected pytest phase
├── docs/                        # Architecture, phase plan and wiring notes
├── reports/                     # HTML test report output
├── conftest.py                  # Shared SSH connection fixture
├── pytest.ini                   # pytest settings and markers
├── requirements_host.txt
└── requirements_target.txt
```

## A. Test on Host PC without RubikPi (dry run)

Open Ubuntu terminal in the extracted folder:

```bash
bash scripts/setup_host.sh
source .venv/bin/activate
export LSV_HOST=local
bash scripts/run_phase.sh 2
```

Local mode runs Linux commands on your Host PC. It verifies framework/test flow only, **not RubikPi**. Open report:

```bash
xdg-open reports/lsv_report.html
```

## B. Connect to RubikPi

1. On RubikPi terminal, find IP and check SSH service:

```bash
hostname
hostname -I
python3 --version
```

2. From Host PC, test network and login (replace IP/user):

```bash
ping -c 4 172.20.40.69
ssh ubuntu@172.20.40.69
```

3. Configure Host PC terminal. These are temporary environment settings for that terminal:

```bash
export LSV_HOST=172.20.40.69
export LSV_USER=ubuntu
export LSV_PORT=22
# Optional if using a password instead of SSH key:
# export LSV_PASSWORD='your_password'
# Optional if user needs non-interactive sudo for dmesg:
# export LSV_SUDO='sudo -n '
```

The framework uses an existing `~/.ssh/id_rsa` key if present. If needed, create/copy a key:

```bash
ssh-keygen -t rsa -b 4096
ssh-copy-id ubuntu@172.20.40.69
ssh ubuntu@172.20.40.69
```

Do not overwrite an existing key without checking it first. Never save a real password in this project or commit it to Git.

## C. Run phases

```bash
bash scripts/run_phase.sh 2     # SSH + Linux basics
bash scripts/run_phase.sh 3     # GPIO configuration placeholder / safe skip
bash scripts/run_phase.sh 4     # I2C, UART, driver, stress placeholders / safe skip
bash scripts/run_phase.sh 5     # dmesg access check
bash scripts/run_phase.sh all   # complete test suite
```

After each run, view `reports/lsv_report.html`. A pytest **SKIP** means not tested, not passed.

## D. Check board before hardware tests

Run on RubikPi:

```bash
uname -a
cat /etc/os-release
free -h
df -h
ls -l /dev/i2c-* /dev/gpiochip* /dev/tty* 2>/dev/null
i2cdetect -l
gpiodetect
gpioinfo
```

Set variables only after confirming the actual hardware:

```bash
export LSV_GPIO_CHIP=/dev/gpiochip0
export LSV_GPIO_OUT=actual_output_line
export LSV_GPIO_IN=actual_input_line
export LSV_I2C_BUS=/dev/i2c-1
export LSV_I2C_ADDR=0x76
export LSV_UART_DEV=/dev/ttyUSB0
export LSV_UART_BAUD=115200
export LSV_CHAR_DEV=/dev/your_driver_node
export LSV_STRESS_SECONDS=60
```

GPIO requires a safe physical output-to-input jumper and correct voltage/pinout. I2C register tests require the exact sensor and datasheet. UART loopback requires a safe TX-to-RX connection and must not interfere with the active debug console. Driver tests require the real driver's ioctl specification. These are not guessed by the starter code.

## E. Troubleshooting

- `Connection refused`: enable SSH server on target and confirm port 22.
- `No route to host` / timeout: check Wi-Fi/Ethernet, IP and firewall.
- `Authentication failed`: check username, password/key and target SSH settings.
- `pytest: command not found`: activate `.venv` and run host setup.
- `dmesg: permission denied`: use a suitable account or configure `LSV_SUDO='sudo -n '`; sudo must work without an interactive prompt.
- Missing `/dev/i2c-*`, `/dev/gpiochip*`, or UART node: check board device tree, drivers, enabled interfaces and hardware.
- Hardware test is skipped: read the skip reason in pytest output and configure/implement the exact hardware-specific test before considering it validated.

## Test result meaning

- **PASSED**: the executed check met its assertion.
- **FAILED**: the executed check did not meet its assertion; investigate output.
- **SKIPPED**: required hardware or access is not configured, so no validation was performed.

This is a starter framework. Review board-specific tests and safety before running them on production hardware.
