"""I2C validation."""
from config import config as cfg
from validation.common import run_agent


def scan(ssh):
    return run_agent(ssh, "i2c_agent.py", "scan", "--bus", cfg.I2C_BUS, timeout=120)


def chip_id(ssh):
    return run_agent(ssh, "i2c_agent.py", "chipid", "--bus", cfg.I2C_BUS,
                     "--addr", cfg.I2C_CHIP_ADDR, "--reg", cfg.I2C_CHIP_ID_REG)


def multibyte(ssh, n=4):
    return run_agent(ssh, "i2c_agent.py", "multibyte", "--bus", cfg.I2C_BUS,
                     "--addr", cfg.I2C_CHIP_ADDR, "--reg", cfg.I2C_CHIP_ID_REG, "--n", n)


def nack(ssh, addr):
    return run_agent(ssh, "i2c_agent.py", "nack", "--bus", cfg.I2C_BUS, "--addr", addr)
