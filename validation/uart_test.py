"""UART loopback validation."""
from config import config as cfg
from validation.common import run_agent


def loopback(ssh, payload="LSV_UART_TEST_0123456789"):
    return run_agent(ssh, "uart_agent.py", "--dev", cfg.UART_DEV, "--baud", cfg.UART_BAUD,
                     "--payload", payload)
