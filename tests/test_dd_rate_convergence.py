import importlib.util
from pathlib import Path
import sys

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULE_DIR = ROOT / "LENR" / "01_coulomb_barrier"

SPEC = importlib.util.spec_from_file_location(
    "coulomb_barrier_simulation", MODULE_DIR / "simulation.py"
)
simulation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(simulation)
sys.modules["simulation"] = simulation

RATE_SPEC = importlib.util.spec_from_file_location(
    "dd_rate_model", MODULE_DIR / "rate_model.py"
)
rate_model = importlib.util.module_from_spec(RATE_SPEC)
RATE_SPEC.loader.exec_module(rate_model)


@pytest.mark.parametrize("temperature_K", [1e6, 1e7, 1e9, 2e9])
@pytest.mark.parametrize("channel", ["D(d,p)T", "D(d,n)He3"])
def test_reactivity_grid_convergence(temperature_K, channel):
    coarse = rate_model.maxwellian_reactivity(
        temperature_K, channel, energy_grid_keV=np.logspace(-6, 3.5, 1500)
    )
    fine = rate_model.maxwellian_reactivity(
        temperature_K, channel, energy_grid_keV=__import__("numpy").logspace(-6, 3.5, 6000)
    )
    relative_difference = abs(coarse - fine) / fine
    assert relative_difference < 1e-4
