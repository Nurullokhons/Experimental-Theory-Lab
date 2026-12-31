import numpy as np
import pytest

from LENR.\u0030\u0031_coulomb_barrier.simulation import (
    gamow_exponent,
    log10_penetration,
    thermal_energy_keV,
)


def test_gamow_exponent_decreases_with_energy():
    low = gamow_exponent(1.0)
    high = gamow_exponent(10.0)
    assert low > high


def test_log10_penetration_is_negative():
    assert log10_penetration(1.0) < 0


def test_300k_reference_is_around_minus_2680():
    energy = thermal_energy_keV(300)
    value = float(log10_penetration(energy))
    assert -2700 < value < -2600


@pytest.mark.parametrize("bad_energy", [0, -1, np.nan, np.inf])
def test_invalid_energy_is_rejected(bad_energy):
    with pytest.raises(ValueError):
        gamow_exponent(bad_energy)


def test_invalid_temperature_is_rejected():
    with pytest.raises(ValueError):
        thermal_energy_keV(0)
