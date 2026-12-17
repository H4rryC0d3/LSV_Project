"""Shared pytest connection fixture and report folder setup."""
import os
import pytest
from config import config as cfg
from connection.ssh_connection import get_connection

@pytest.fixture(scope='session')
def ssh():
    conn = get_connection().connect()
    yield conn
    conn.close()

def pytest_configure(config):
    os.makedirs(cfg.REPORT_DIR, exist_ok=True)
