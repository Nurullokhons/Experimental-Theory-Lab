"""ETL-LENR-002: Maxwellian-averaged D-D thermonuclear reactivity.

Conventional bare-nucleus plasma baseline only. Not a condensed-matter or
LENR model. Energies are center-of-mass relative energies.
"""
from __future__ import annotations
import numpy as np
from simulation import BOLTZMANN_EV_K, REDUCED_MASS_U, gamow_exponent

ATOMIC_MASS_UNIT_KG = 1.66053906660e-27
KEV_TO_J = 1.602176634e-16
BARN_TO_M2 = 1e-28
REDUCED_MASS_KG = REDUCED_MASS_U * ATOMIC_MASS_UNIT_KG

# Krauss et al. polynomial fits: S(E) = S0 + S1*E + C2*E**2.
# E in keV; S in keV*barn. Coefficients are empirical fit parameters.
S_FACTOR_COEFFICIENTS = {
    "D(d,p)T": (52.9, 0.019, 1.92e-3),
    "D(d,n)He3": (49.7, 0.170, 2.12e-3),
}

def _validate_temperature(temperature_K):
    if not np.isfinite(temperature_K) or temperature_K <= 0:
        raise ValueError("Temperature must be finite and positive.")
    return float(temperature_K)

def maxwell_energy_pdf(energy_keV, temperature_K):
    """Relative-energy Maxwell PDF in keV^-1."""
    temperature = _validate_temperature(temperature_K)
    energy = np.asarray(energy_keV, dtype=float)
    if np.any(~np.isfinite(energy)) or np.any(energy <= 0):
        raise ValueError("Energy must contain finite, positive values.")
    kt_keV = BOLTZMANN_EV_K * temperature / 1000.0
    return 2.0 / np.sqrt(np.pi) * np.sqrt(energy) / kt_keV**1.5 * np.exp(-energy / kt_keV)

def astrophysical_s_factor(energy_keV, channel):
    """D-D astrophysical S-factor in keV*barn."""
    if channel not in S_FACTOR_COEFFICIENTS:
        raise ValueError(f"Unknown D-D channel: {channel}")
    energy = np.asarray(energy_keV, dtype=float)
    if np.any(~np.isfinite(energy)) or np.any(energy <= 0):
        raise ValueError("Energy must contain finite, positive values.")
    s0, s1, c2 = S_FACTOR_COEFFICIENTS[channel]
    return s0 + s1 * energy + c2 * energy**2

def dd_cross_section_m2(energy_keV, channel):
    """Bare-nucleus cross section in m^2."""
    energy = np.asarray(energy_keV, dtype=float)
    sigma_barn = astrophysical_s_factor(energy, channel) / energy * np.exp(-gamow_exponent(energy))
    return sigma_barn * BARN_TO_M2

def maxwellian_reactivity(temperature_K, channel, energy_grid_keV=None):
    """Return <sigma*v> in m^3/s from integral sigma(E)*v(E)*f_E(E) dE."""
    temperature = _validate_temperature(temperature_K)
    if energy_grid_keV is None:
        energy_grid_keV = np.logspace(-6, 3.5, 6000)
    energy = np.asarray(energy_grid_keV, dtype=float)
    if (energy.ndim != 1 or energy.size < 2 or np.any(~np.isfinite(energy))
            or np.any(energy <= 0) or np.any(np.diff(energy) <= 0)):
        raise ValueError("Energy grid must be finite, positive, and increasing.")
    pdf = maxwell_energy_pdf(energy, temperature)
    sigma = dd_cross_section_m2(energy, channel)
    speed = np.sqrt(2.0 * energy * KEV_TO_J / REDUCED_MASS_KG)
    integrand = sigma * speed * pdf
    return float(np.sum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(energy)))

def total_dd_reactivity(temperature_K, energy_grid_keV=None):
    """Both D-D branch reactivities and their sum, in m^3/s."""
    result = {
        channel: maxwellian_reactivity(temperature_K, channel, energy_grid_keV)
        for channel in S_FACTOR_COEFFICIENTS
    }
    result["total"] = sum(result.values())
    return result

def plot_maxwellian_distributions(temperatures_K, output_path):
    import matplotlib.pyplot as plt
    from pathlib import Path
    energy = np.logspace(-5, 2, 1600)
    fig, ax = plt.subplots(figsize=(9, 5.6))
    for temp in temperatures_K:
        ax.plot(energy, maxwell_energy_pdf(energy, temp), label=f"{temp:g} K")
    ax.set(xscale="log", yscale="log", xlabel="Relative kinetic energy E (keV)",
           ylabel="Probability density (keV^-1)",
           title="Maxwell distribution of D-D relative kinetic energy")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend()
    fig.tight_layout()
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=180)
    plt.close(fig)

def plot_dd_reactivity(temperatures_K, output_path):
    import matplotlib.pyplot as plt
    from pathlib import Path
    branches = {name: [] for name in S_FACTOR_COEFFICIENTS}
    totals = []
    for temp in temperatures_K:
        rates = total_dd_reactivity(float(temp))
        for name in branches:
            branches[name].append(rates[name])
        totals.append(rates["total"])
    fig, ax = plt.subplots(figsize=(9, 5.6))
    for name, values in branches.items():
        ax.plot(temperatures_K, values, label=name)
    ax.plot(temperatures_K, totals, "--", linewidth=2, label="Total D-D")
    ax.set(xscale="log", yscale="log", xlabel="Temperature (K)",
           ylabel=r"$<\sigma v>$ (m$^3$/s)",
           title="Maxwellian-averaged bare D-D reactivity")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend()
    fig.tight_layout()
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=180)
    plt.close(fig)
