# Target-side scripts

No generic hardware agent is shipped in this starter because GPIO line numbering, I2C sensor register map, UART port, and driver ioctl ABI are board-specific. Implement an agent only after checking RubikPi documentation and hardware. A test must report a real measured result, or pytest must skip it with a reason; do not fake a PASS.
