"""Run a target script over SSH and return its JSON answer."""
import json
import shlex

from config import config as cfg


def run_agent(ssh, script, *args, timeout=60):
    cmd = f"{cfg.REMOTE_PYTHON} {cfg.REMOTE_DIR}/target/{script} " + \
          " ".join(shlex.quote(str(a)) for a in args)
    r = ssh.run(cmd, timeout=timeout, sudo=True)
    for line in reversed(r.out.strip().splitlines()):
        try:
            return json.loads(line)
        except ValueError:
            continue
    raise RuntimeError(f"{script} returned no JSON (rc={r.rc}): {r.err.strip() or r.out.strip()}")
