# Architecture

```text
Host PC (Ubuntu)
  Python virtual environment + pytest
  tests/ -> validation/ -> connection/ssh_connection.py
                                |
                                | SSH (Paramiko)
                                v
RubikPi embedded Linux target
  uname / uptime / /proc / sys / device nodes
  GPIO, I2C, UART and custom drivers (board-specific)

pytest results -> reports/lsv_report.html
```

The Host PC controls the run and gathers results. The target is the device under test. Basic Linux tests are implemented. Hardware tests must use real board configuration and validated electrical connections. Generic ioctl or guessed sensor-register operations are not considered a correct custom-driver test.
