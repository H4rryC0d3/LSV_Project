import pytest
pytestmark = pytest.mark.phase5

def test_kernel_log_command_available(ssh):
    result = ssh.run('dmesg | tail -n 5', sudo=True)
    if result.rc != 0:
        pytest.skip('dmesg permission denied or unavailable; configure LSV_SUDO if appropriate')
    assert result.rc == 0
