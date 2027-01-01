# ETR25 D-D benchmark audit: source boundaries and Krauss extrapolation

**Date:** 2027-01-01  
**Status:** source audit completed; physical-model mismatch remains unresolved.

## 1. Correct interpretation of ETR25 tables

The selected benchmark rows at 0.001, 0.010, 0.100, 1.000, and 2.000 GK are transcribed from ETR25 Tables 7 and 8. These rows are not parenthesized high-temperature replacements in the published tables.

The high-temperature notes differ by channel:
- Table 7, D(d,n)3He: parenthesized high-temperature rates are adopted from A. Coc et al. (2015).
- Table 8, D(d,p)3H: parenthesized high-temperature rates are adopted from P. Descouvemont et al. (2004).

Do not describe both channels as using Coc et al. at high temperature. ETR25 explains that parenthesized values indicate high-temperature estimates/matching rather than the direct Bayesian rate evaluation.

ETR25 Table 7 values at 2.5 GK are parenthesized; the 2.0 GK benchmark used here is not. The exact matching boundary must always be read from the relevant channel's table and note, not generalized across channels.

## 2. Published rate statistics and units

ETR25 reports:
- Temperature in GK.
- Rate as N_A <sigma v> in cm^3 mol^-1 s^-1.
- Low, median, high as the 16th, 50th, 84th percentiles of the Monte Carlo/Bayesian rate distribution.
- Factor uncertainty as a lognormal approximation, not a substitute for the three percentiles.

Conversion used for the repository comparison:

`N_A<sigma v> [cm^3 mol^-1 s^-1] = <sigma v> [m^3/s] * N_A * 10^6`.

## 3. Why the current Krauss model fails at 1–2 GK

The current implementation evaluates the Krauss S-factor polynomial over the full numerical integration grid. The cited polynomial fit is documented for approximately 2.98–162.5 keV. The code does not stop at that range, so high-temperature rates rely heavily on extrapolation.

A diagnostic calculation using the current polynomial and Maxwellian integrand gives:

| Temperature | Integrand peak (D(d,n)3He) | Fraction of integral above 162.5 keV |
|---:|---:|---:|
| 0.1 GK | ~27 keV | negligible |
| 0.3 GK | ~62 keV | ~7.1% |
| 0.5 GK | ~97 keV | ~33.6% |
| 1 GK | ~200 keV | ~77.5% |
| 2 GK | ~417 keV | ~95.8% |

For D(d,p)3H the corresponding peaks are approximately 197 keV at 1 GK and 428 keV at 2 GK; the fractions above 162.5 keV are approximately 76.7% and 95.7%.

These fractions are diagnostic properties of the current extrapolated model, not independent experimental facts. They quantify how much of the computed rate is being driven by S(E) outside the documented Krauss fit interval.

## 4. Interpretation

- The excellent grid-convergence result remains valid as a numerical integration result.
- It does not validate the physical S(E) input.
- The large 1–2 GK discrepancy is consistent with unjustified polynomial extrapolation.
- The smaller but nonzero discrepancies at 1–100 MK remain to be investigated; they may reflect differences between the Krauss fit and the ETR25 Bayesian S(E) model, uncertainties, or implementation/transcription details.
- ETR25's D-D Bayesian rates are based on Gómez Iñesta et al. (2017), with modifications. ETR25 rate percentiles cannot be inverted into a unique correlated S(E) posterior.

## 5. Decision

1. Keep the Krauss implementation as a legacy/reference model, not as a validated high-temperature production model.
2. Do not tune its coefficients to ETR25.
3. Do not use the Krauss polynomial above 162.5 keV as if it were experimentally constrained.
4. Keep ETR25 table rates as benchmark data.
5. A replacement requires a documented energy-dependent S(E) source/model and uncertainty propagation. If the complete Arai/Bayesian inputs are unavailable, use a separately labelled rate-table benchmark path rather than inventing S(E) samples.

## Sources

- Iliadis et al., *The 2025 Evaluation of Experimental Thermonuclear Reaction Rates (ETR25)*, ApJS 283, 17 (2026), DOI: 10.3847/1538-4365/ae2bdc. Tables 7 and 8 and their notes.
- Gómez Iñesta, Iliadis & Coc (2017), *Bayesian Estimation of Thermonuclear Reaction Rates for Deuterium+Deuterium Reactions*, ApJ 849, 134, DOI: 10.3847/1538-4357/aa9025.
- Krauss et al. (1987) S-factor parameterization as reproduced in Honda (2017), with documented approximate energy interval 2.98–162.5 keV.
