"""Simple connection class: local dry run or SSH target."""
import os
import shlex
import subprocess
from collections import namedtuple
from config import config as cfg

Result = namedtuple('Result', 'rc out err')

class Connection:
    def __init__(self):
        self.client = None

    def connect(self):
        if cfg.HOST != 'local':
            import paramiko
            self.client = paramiko.SSHClient()
            self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            key = cfg.KEY_FILE if os.path.isfile(cfg.KEY_FILE) else None
            self.client.connect(cfg.HOST, port=cfg.PORT, username=cfg.USER,
                password=cfg.PASSWORD, key_filename=key,
                timeout=cfg.CONNECT_TIMEOUT, banner_timeout=cfg.CONNECT_TIMEOUT)
        return self

    def run(self, command, timeout=30, sudo=False):
        if sudo and cfg.SUDO:
            command = cfg.SUDO + command
        if cfg.HOST == 'local':
            p = subprocess.run(command, shell=True, capture_output=True,
                               text=True, timeout=timeout)
            return Result(p.returncode, p.stdout, p.stderr)
        _, stdout, stderr = self.client.exec_command(command, timeout=timeout)
        out, err = stdout.read().decode(errors='replace'), stderr.read().decode(errors='replace')
        return Result(stdout.channel.recv_exit_status(), out, err)

    def upload_file(self, local_path, remote_path):
        if cfg.HOST == 'local':
            os.makedirs(os.path.dirname(remote_path), exist_ok=True)
            import shutil
            shutil.copy2(local_path, remote_path)
        else:
            sftp = self.client.open_sftp()
            try:
                parent = os.path.dirname(remote_path)
                self.run('mkdir -p ' + shlex.quote(parent))
                sftp.put(local_path, remote_path)
            finally:
                sftp.close()

    def close(self):
        if self.client:
            self.client.close()

def get_connection():
    return Connection()
