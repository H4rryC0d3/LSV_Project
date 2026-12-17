import pytest
from validation.linux_test import system_info, device_exists
pytestmark = pytest.mark.phase2

def test_linux_kernel_and_architecture(ssh):
    info = system_info(ssh)
    assert info['os'] == 'Linux', info
    assert info['kernel'], info
    assert info['architecture'], info

def test_hostname_is_available(ssh):
    info = system_info(ssh)
    assert info['hostname'], info

def test_proc_meminfo_exists(ssh):
    assert device_exists(ssh, '/proc/meminfo')

def test_python3_available(ssh):
    info = system_info(ssh)
    assert info['python'].startswith('Python '), info['python']
