import importlib.util
from pathlib import Path

import numpy as np
import pytest

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "LENR"
    / "01_coulomb_barrier"
    / "simulation.py"
)
SPEC = importlib.util.spec_from_file_location("coulomb_barrier_simulation", MODULE_PATH)
simulation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(simulation)

gamow_exponent = simulation.gamow_exponent
log10_penetration = simulation.log10_penetration
thermal_energy_keV = simulation.thermal_energy_keV


def test_gamow_exponent_decreases_with_energy():
    assert gamow_exponent(1.0) > gamow_exponent(10.0)


def test_log10_penetration_is_negative():
    assert log10_penetration(1.0) < 0


def test_300k_reference_is_around_minus_2680():
    value = float(log10_penetration(thermal_energy_keV(300)))
    assert -2700 < value < -2600


@pytest.mark.parametrize("bad_energy", [0, -1, np.nan, np.inf])
def test_invalid_energy_is_rejected(bad_energy):
    with pytest.raises(ValueError):
        gamow_exponent(bad_energy)


def test_invalid_temperature_is_rejected():
    with pytest.raises(ValueError):
        thermal_energy_keV(0)
