"""Character driver / ioctl tests."""
from validation.common import run_agent

TESTS = ["open_close", "struct_roundtrip", "ioctl_encoding", "ioctl_positive",
         "ioctl_invalid_cmd", "ioctl_efault", "ioctl_ebadf"]


def run_driver_test(ssh, dev, name, invalid_errno="ENOTTY"):
    return run_agent(ssh, "driver_agent.py", "--dev", dev, "--test", name,
                     "--invalid-errno", invalid_errno)
