"""Generate Maxwellian D-D energy distributions and rate curves."""
from pathlib import Path
import numpy as np
from rate_model import plot_dd_reactivity, plot_maxwellian_distributions, total_dd_reactivity

temperatures = np.logspace(5, Math.log10(3e8), 60)
selected = [300.0, 1e6, 1e7, 1e8]

print("ETL-LENR-002 | Maxwellian-averaged D-D reactivity")
print("Bare nuclei; conventional thermal-plasma baseline.")
print(f"{'T (K)':>14} {'D(d,p)T':>16} {'D(d,n)He3':>16} {'Total (m3/s)':>18}")
for temperature in selected:
    rates = total_dd_reactivity(temperature)
    print(f"{temperature:14.4e} {rates['D(d,p)T']:16.6e} "
          f"{rates['D(d,n)He3']:16.6e} {rates['total']:18.6e}")

plot_maxwellian_distributions(
    selected, Path("results/graphs/dd_maxwellian_distributions.png"))
plot_dd_reactivity(
    temperatures, Path("results/graphs/dd_maxwellian_reactivity.png"))
print("\nPlots saved under results/graphs/")
print("These are not LENR predictions and do not include lattice effects.")
