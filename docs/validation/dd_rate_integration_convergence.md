# D-D reactivity numerical integration convergence

## Scope

This validation checks numerical quadrature convergence of the existing conventional bare-nucleus D-D Maxwellian reactivity implementation in `LENR/01_coulomb_barrier/rate_model.py`.

It does **not** validate the physical S-factor model, the Krauss fit outside its documented energy range, electron screening, condensed-matter effects, or any LENR hypothesis.

## Current implementation

- Integration method: composite trapezoidal rule.
- Default energy grid: logarithmic, 1e-6 to 10^3.5 keV.
- Default grid size: 6000 points.
- Integrand: `sigma(E) * v(E) * f_E(E)`.
- The reduced mass and Gamow exponent are imported from `simulation.py`.

## Grid-density study

The current implementation was evaluated on 750, 1500, 3000, 6000, 12000 and 24000 point logarithmic grids over the same energy interval. Temperatures tested: 1e6, 1e7, 1e8, 1e9 and 2e9 K, for both D-D branches.

Maximum absolute difference from the 24000-point result, across both channels and all tested temperatures:

| Grid points | Maximum difference |
|---:|---:|
| 750 | 0.01420% |
| 1500 | 0.00354% |
| 3000 | 0.000873% |
| 6000 | 0.000208% |
| 12000 | 0.000041% |
| 24000 | reference |

The 6000-point default grid is therefore numerically stable to approximately 2.1e-6 relative against the 24000-point result in this tested temperature range. The automated regression test compares 1500 and 6000 points and requires relative difference below 1e-4.

## Integration-range sensitivity

A separate range check compared the default interval [1e-6, 10^3.5] keV against a wider [1e-8, 1e4] keV interval using 12000 points.

| Temperature | Maximum absolute difference, both channels |
|---:|---:|
| 1e6 K | 0.000044% |
| 1e7 K | 0.000044% |
| 1e8 K | 0.000044% |
| 1e9 K | 0.1411% |
| 2e9 K | 0.00040% |

The 1e9 K row above is the largest observed discrepancy in the sampled range check; the 2e9 K comparison was approximately 0.0004%. The non-monotonicity is a consequence of comparing finite grids with different endpoints and point spacing; it is not a physical effect. A future refinement should compare range truncation with a common grid construction or adaptive quadrature.

At 5e9 K, the default upper bound 3162 keV is insufficient: the default-range result is about 3.3-3.4% below the wider-range result. This temperature is outside the 0.001-2 GK benchmark interval tabulated in ETR25 and should not be treated as validated by the default integration range.

## Interpretation and limitations

1. Grid-density convergence is strong for the tested interval and temperatures.
2. The default energy range is adequate for the checked temperatures up to 2e9 K in this comparison, but high-temperature use requires explicit range checks.
3. Numerical convergence does not establish physical accuracy. The S-factor parameterization and its validity range remain separate sources of model uncertainty.
4. The 24000-point result is a numerical reference, not an exact analytical solution.
5. CI status must be checked from the GitHub Actions run after this commit; adding the test file alone does not prove that the workflow passes.

## Reproducibility

Automated test: `tests/test_dd_rate_convergence.py`.

The tests compare the existing implementation at 1500 and 6000 logarithmically spaced points for both channels and temperatures 1e6, 1e7, 1e9 and 2e9 K.
