# Hardware wiring — verify before connecting

This framework does not assume GPIO numbers, connector pin numbers, voltage, I2C sensor, or UART console pins.

- GPIO loopback: connect a selected GPIO output to a selected GPIO input only after checking RubikPi pinout, voltage levels, and line numbering. Avoid pins used by boot, debug console, power, or other peripherals.
- I2C: connect a supported sensor to the board's documented I2C pins with correct supply, ground, SDA and SCL, and required pull-ups. Confirm bus/address with board tools and sensor datasheet.
- UART loopback: connect TX to RX only on a known free UART with compatible voltage levels. Do not loop back an active serial console.
- Custom driver: use its documented device node and ioctl ABI; don't send arbitrary ioctl values to a production device.

When unsure, do not connect or run hardware stress. Ask the board owner or consult the schematic/datasheet.
