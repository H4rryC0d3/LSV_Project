import pytest
pytestmark = pytest.mark.phase2

def test_connection_runs_command(ssh):
    result = ssh.run('echo LSV_CONNECTION_OK')
    assert result.rc == 0
    assert 'LSV_CONNECTION_OK' in result.out

def test_remote_exit_code(ssh):
    result = ssh.run("sh -c 'exit 4'")
    assert result.rc == 4

def test_stderr_is_captured(ssh):
    result = ssh.run('ls /path_that_does_not_exist_lsv')
    assert result.rc != 0
    assert result.err
