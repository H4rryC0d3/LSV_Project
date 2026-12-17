import pytest
pytestmark = pytest.mark.phase4

def test_stress_duration_is_positive():
    from config import config as cfg
    assert cfg.STRESS_SECONDS > 0
    pytest.skip('Device stress is disabled in the safe starter version until target device/ioctl are specified')
