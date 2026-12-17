
import pytest

pytestmark = pytest.mark.phase4


def test_i2c_adapters_available(ssh):
    result = ssh.run("ls /dev/i2c-*")
    assert result.rc == 0, result.err
    assert result.out.strip()


def test_i2c_sysfs_devices_available(ssh):
    result = ssh.run("ls /sys/bus/i2c/devices/")
    assert result.rc == 0, result.err
    assert result.out.strip()


def test_i2c_clients_have_driver_binding(ssh):
    result = ssh.run(
        "for d in /sys/bus/i2c/devices/*; do "
        "[ -L \"$d/driver\" ] && echo \"$d -> $(readlink \"$d/driver\")\"; "
        "done"
    )
    assert result.rc == 0, result.err
    assert result.out.strip()
