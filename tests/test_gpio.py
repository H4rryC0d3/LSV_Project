import pytest
from config import config as cfg
pytestmark = pytest.mark.phase3

def test_gpio_configuration_present():
    if not (cfg.GPIO_CHIP and cfg.GPIO_OUT_LINE and cfg.GPIO_IN_LINE):
        pytest.skip('GPIO hardware not configured; set LSV_GPIO_CHIP, LSV_GPIO_OUT and LSV_GPIO_IN')
    pytest.skip('GPIO loopback requires board-specific safe pin validation; not run by generic starter code')
