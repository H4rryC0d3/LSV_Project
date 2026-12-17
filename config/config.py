"""Simple LSV settings. Configure these with environment variables."""
import os

HOST = os.getenv('LSV_HOST', 'local')  # 'local' for PC-only dry run
PORT = int(os.getenv('LSV_PORT', '22'))
USER = os.getenv('LSV_USER', 'ubuntu')
PASSWORD = os.getenv('LSV_PASSWORD')
KEY_FILE = os.getenv('LSV_KEY', os.path.expanduser('~/.ssh/id_rsa'))
SUDO = os.getenv('LSV_SUDO', '')
CONNECT_TIMEOUT = int(os.getenv('LSV_CONNECT_TIMEOUT', '10'))
REMOTE_DIR = os.getenv('LSV_REMOTE_DIR', '/tmp/lsv_framework')
REPORT_DIR = os.getenv('LSV_REPORT_DIR', 'reports')

# Hardware tests are skipped unless the relevant real device is configured.
GPIO_CHIP = os.getenv('LSV_GPIO_CHIP')
GPIO_OUT_LINE = os.getenv('LSV_GPIO_OUT')
GPIO_IN_LINE = os.getenv('LSV_GPIO_IN')
I2C_BUS = os.getenv('LSV_I2C_BUS')
I2C_ADDR = os.getenv('LSV_I2C_ADDR')
UART_DEV = os.getenv('LSV_UART_DEV')
UART_BAUD = int(os.getenv('LSV_UART_BAUD', '115200'))
CHAR_DEV = os.getenv('LSV_CHAR_DEV')
STRESS_SECONDS = int(os.getenv('LSV_STRESS_SECONDS', '60'))





# RubikPi Linux Driver Validation
REMOTE_PYTHON = os.getenv("LSV_REMOTE_PYTHON", "python3")

DRIVER_CHECK_PATHS = [
    "/sys/bus/i2c/devices",
    "/sys/bus/serial/devices",
    "/sys/class/gpio",
    "/sys/class/tty",
    "/sys/bus/platform/drivers",
]

KERNEL_MODULES = "/proc/modules"
DEVICE_DIRECTORY = "/dev"
