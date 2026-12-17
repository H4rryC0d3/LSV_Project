"""GPIO loopback validation."""
from config import config as cfg
from validation.common import run_agent


def loopback(ssh):
    return run_agent(ssh, "gpio_agent.py", "--chip", cfg.GPIO_CHIP, "--out", cfg.GPIO_OUT_LINE,
                     "--inp", cfg.GPIO_IN_LINE, "--cycles", cfg.GPIO_CYCLES)
