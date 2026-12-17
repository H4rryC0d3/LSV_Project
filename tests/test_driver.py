
import pytest

pytestmark = pytest.mark.phase4


def test_kernel_information_available(ssh):
    result = ssh.run("uname -a")
    assert result.rc == 0, result.err
    assert result.out.strip()


def test_kernel_module_information(ssh):
    result = ssh.run("cat /proc/modules")
    assert result.rc == 0, result.err


def test_i2c_controller_discovery(ssh):
    result = ssh.run(
        "ls -d /sys/class/i2c-dev/i2c-* 2>/dev/null"
    )
    assert result.rc == 0, "I2C adapters not discovered"
    assert result.out.strip()


def test_driver_bindings_discovery(ssh):
    result = ssh.run(
        "find /sys/devices -type l -name driver 2>/dev/null"
    )
    assert result.rc == 0, result.err
    assert result.out.strip(), "No driver bindings discovered"


def test_spi_device_discovery(ssh):
    result = ssh.run(
        "ls -d /sys/bus/spi/devices/* 2>/dev/null"
    )
    assert result.rc == 0, "SPI devices not discovered"
    assert result.out.strip()
