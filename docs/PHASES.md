# Validation phases

| Phase | Scope | Current status |
|---|---|---|
| 2 | SSH connection, command execution, Linux kernel/architecture/hostname, `/proc/meminfo`, Python 3 | Implemented |
| 3 | GPIO direction and physical loopback | Hardware setup required; safely skipped in starter |
| 4 | I2C sensor, UART loopback, actual driver ioctl, stress | Sensor/device/datasheet/driver details required; safely skipped in starter |
| 5 | Read kernel log using `dmesg` and permissions | Basic access check implemented |

Run a phase with `bash scripts/run_phase.sh 2` etc. Read pytest SKIP reasons carefully.
