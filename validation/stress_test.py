"""Multi-threaded stress run (blocking call; run it in a thread if you need to watch it)."""
from config import config as cfg
from validation.common import run_agent

STOP_FILE = "/tmp/lsv_stop"


def run_stress(ssh, seconds=None, cycles=0, workers=None):
    seconds = cfg.STRESS_SECONDS if seconds is None else seconds
    workers = cfg.STRESS_WORKERS if workers is None else workers
    return run_agent(ssh, "stress_agent.py", "--dev", cfg.CHAR_DEV, "--workers", workers,
                     "--seconds", seconds, "--cycles", cycles, "--stop-file", STOP_FILE,
                     timeout=seconds + 60)


def request_stop(ssh):
    ssh.run(f"touch {STOP_FILE}")
