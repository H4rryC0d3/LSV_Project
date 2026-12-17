import pytest
from config import config as cfg
pytestmark = pytest.mark.phase4

def test_uart_configuration_present():
    if not cfg.UART_DEV:
        pytest.skip('UART loopback not configured; set LSV_UART_DEV after safe TX-RX wiring')
    pytest.skip('UART loopback is hardware-specific; confirm board console is not using this port')
