"""
ETL-LENR-001 — Coulomb-barrier baseline for D-D.

Computes the Gamow barrier-penetration factor for two bare deuterons.

IMPORTANT:
- This is not a fusion-rate calculation.
- It does not include the nuclear S-factor, Maxwellian averaging,
  electron screening, lattice effects, or a LENR mechanism.
- log10(P) is used to avoid floating-point underflow.

Run:
    python LENR/01_coulomb_barrier/simulation.py
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

BOLTZMANN_EV_K = 8.617333262e-5  # eV/K
DEUTERON_MASS_U = 2.013553212745
REDUCED_MASS_U = DEUTERON_MASS_U / 2.0
Z1 = 1
Z2 = 1


def gamow_exponent(energy_keV: np.ndarray | float) -> np.ndarray:
    """Return 2*pi*eta for two nuclei, using E in keV and mass in u."""
    energy = np.asarray(energy_keV, dtype=float)
    if np.any(~np.isfinite(energy)) or np.any(energy <= 0):
        raise ValueError("Energy must contain finite, positive values.")
    return 31.29 * Z1 * Z2 * np.sqrt(REDUCED_MASS_U / energy)


def log10_penetration(energy_keV: np.ndarray | float) -> np.ndarray:
    """Return log10(exp(-2*pi*eta)) without numerical underflow."""
    return -gamow_exponent(energy_keV) / np.log(10.0)


def thermal_energy_keV(temperature_K: float) -> float:
    """Return k_B*T in keV (reference scale, not a thermal average)."""
    if not np.isfinite(temperature_K) or temperature_K <= 0:
        raise ValueError("Temperature must be finite and positive.")
    return BOLTZMANN_EV_K * temperature_K / 1000.0


def print_reference_table(temperatures_K: list[float]) -> None:
    print("ETL-LENR-001 | D-D Coulomb-barrier baseline")
    print(f"Reduced mass: {REDUCED_MASS_U:.9f} u")
    print("Bare nuclei; E = k_B*T is a reference point, not a rate average.")
    print(f"{'T (K)':>12} {'kT (keV)':>15} {'2*pi*eta':>15} {'log10(P)':>15}")
    for temp in temperatures_K:
        energy = thermal_energy_keV(temp)
        exponent = float(gamow_exponent(energy))
        logp = float(log10_penetration(energy))
        print(f"{temp:12.1f} {energy:15.7e} {exponent:15.3f} {logp:15.3f}")


def create_plot(output_path: Path, min_energy: float, max_energy: float,
                points: int, temperatures_K: list[float]) -> None:
    energies = np.logspace(np.log10(min_energy), np.log10(max_energy), points)
    values = log10_penetration(energies)

    fig, ax = plt.subplots(figsize=(9, 5.6))
    ax.plot(energies, values, linewidth=2,
            label="Bare D-D Gamow penetration factor")

    for temp in temperatures_K:
        energy = thermal_energy_keV(temp)
        value = float(log10_penetration(energy))
        ax.scatter([energy], [value], s=42, zorder=3)
        ax.annotate(f"{temp:g} K", (energy, value),
                    xytext=(7, 7), textcoords="offset points", fontsize=9)

    ax.set_xscale("log")
    ax.set_xlabel("Relative kinetic energy E (keV)")
    ax.set_ylabel("log10(P)")
    ax.set_title("D-D Coulomb-barrier baseline: bare nuclei")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend()
    fig.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-energy-kev", type=float, default=1e-3)
    parser.add_argument("--max-energy-kev", type=float, default=1e3)
    parser.add_argument("--points", type=int, default=800)
    parser.add_argument("--temperatures", type=float, nargs="+",
                        default=[300, 1000, 10000])
    parser.add_argument("--output", type=Path,
                        default=Path("results/graphs/dd_gamow_baseline.png"))
    args = parser.parse_args()

    if args.min_energy_kev <= 0 or args.max_energy_kev <= args.min_energy_kev:
        parser.error("Energy range must be positive and max must exceed min.")
    if args.points < 2:
        parser.error("--points must be at least 2.")

    print_reference_table(args.temperatures)
    create_plot(args.output, args.min_energy_kev, args.max_energy_kev,
                args.points, args.temperatures)
    print(f"\nPlot saved to: {args.output}")
    print("\nInterpretation: P is a barrier-penetration factor, not a reaction rate.")
    print("The model omits nuclear cross-section data, thermal averaging, screening,")
    print("lattice physics, products, and LENR-specific hypotheses.")


if __name__ == "__main__":
    main()
