import importlib.util
from pathlib import Path
import sys
import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULE_DIR = ROOT / "LENR" / "01_coulomb_barrier"

SPEC = importlib.util.spec_from_file_location("coulomb_barrier_simulation", MODULE_DIR / "simulation.py")
simulation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(simulation)
sys.modules["simulation"] = simulation

RATE_SPEC = importlib.util.spec_from_file_location("dd_rate_model", MODULE_DIR / "rate_model.py")
rate_model = importlib.util.module_from_spec(RATE_SPEC)
RATE_SPEC.loader.exec_module(rate_model)

def test_maxwell_energy_pdf_normalizes():
    energy = np.logspace(-5, 2, 20000)
    pdf = rate_model.maxwell_energy_pdf(energy, 1e7)
    integral = np.sum(0.5 * (pdf[1:] + pdf[:-1]) * np.diff(energy))
    assert integral == pytest.approx(1.0, rel=2e-3)

def test_maxwell_pdf_peaks_near_kT_over_two():
    temperature = 1e7
    energy = np.logspace(-4, 1, 10000)
    pdf = rate_model.maxwell_energy_pdf(energy, temperature)
    peak_energy = energy[np.argmax(pdf)]
    kt_keV = simulation.thermal_energy_keV(temperature)
    assert peak_energy == pytest.approx(kt_keV / 2, rel=2e-3)

@pytest.mark.parametrize("channel", ["D(d,p)T", "D(d,n)He3"])
def test_cross_section_is_positive(channel):
    assert rate_model.dd_cross_section_m2(10.0, channel) > 0

def test_total_reactivity_is_sum_of_branches():
    rates = rate_model.total_dd_reactivity(1e7)
    assert rates["total"] == pytest.approx(rates["D(d,p)T"] + rates["D(d,n)He3"])
    assert rates["total"] > 0

def test_reactivity_increases_over_selected_temperature_range():
    low = rate_model.total_dd_reactivity(1e6)["total"]
    high = rate_model.total_dd_reactivity(1e7)["total"]
    assert high > low

def test_invalid_temperature_is_rejected():
    with pytest.raises(ValueError):
        rate_model.maxwell_energy_pdf(1.0, 0)

def test_invalid_channel_is_rejected():
    with pytest.raises(ValueError):
        rate_model.astrophysical_s_factor(1.0, "unknown")
