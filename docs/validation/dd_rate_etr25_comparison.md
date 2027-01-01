# D-D rate comparison against ETR25

**Status:** diagnostic validation; current Krauss-polynomial implementation does not reproduce ETR25.

## Method

The repository's current `maxwellian_reactivity()` implementation was evaluated at 1, 10, 100, 1000, and 2000 MK for both D-D branches, using the current 6000-point logarithmic energy grid from 1e-6 to 10^3.5 keV and trapezoidal integration. Results were converted from <sigma v> in m^3/s to ETR25 units:

`N_A <sigma v> [cm^3 mol^-1 s^-1] = <sigma v> [m^3/s] * N_A * 1e6`.

The comparison data are in `experiments/validation/dd_rate_etr25_comparison.csv`.

## Results

| T (GK) | D(d,n)3He difference from ETR25 median | D(d,p)3H difference from ETR25 median |
|---:|---:|---:|
| 0.001 | -4.33% | -1.41% |
| 0.010 | -6.12% | -3.52% |
| 0.100 | -9.11% | -8.70% |
| 1.000 | +62.04% | +53.53% |
| 2.000 | +192.37% | +185.87% |

None of the ten calculated values lies inside the corresponding ETR25 16th–84th percentile interval in the transcribed benchmark data.

## Interpretation and limitations

1. This is a comparison of the current legacy Krauss polynomial implementation with ETR25 evaluated rates, not a test of integration accuracy alone.
2. The Krauss polynomial coefficients are an empirical fit over approximately 2.98–162.5 keV. The code currently evaluates that polynomial outside this energy interval when integrating at elevated temperatures. Such extrapolation is not justified by the fit's documented range and can strongly inflate the high-temperature rates.
3. ETR25 D-D rates are Bayesian rates adopted, with small modifications, from Gómez Iñesta et al. (2017). ETR25 reports low/median/high as the 16th/50th/84th percentiles. At temperatures beyond the ETR25 matching temperature, parenthesized table entries use the high-temperature adopted rates from Coc et al. (2015); these should not be treated as direct Bayesian-rate benchmarks. Check the original table's parentheses/matching-temperature annotation before interpreting individual high-temperature rows.
4. Even at 1–100 MK the model is outside the ETR25 68% intervals. This indicates a model/provenance mismatch that cannot be fixed by increasing the integration grid. It may reflect differences between the Krauss S(E) polynomial and the Bayesian S(E) model, plus any transcription or benchmark-selection issue. Recheck the ETR25 table transcription and the temperature mapping before changing production code.
5. ETR25 percentiles describe rate uncertainty; the current deterministic Krauss model has no propagated S-factor parameter uncertainties. Therefore it cannot be expected to reproduce the full ETR25 probability distribution.

## Decision

- Do **not** mark the ETR25 benchmark validation as passed.
- Do **not** tune coefficients to force agreement.
- Keep the current implementation as a legacy deterministic baseline.
- Next, independently verify the benchmark transcription and the ETR25 matching-temperature boundary; then obtain a defensible energy-dependent S(E) model and uncertainty treatment before attempting a replacement.
- Numerical integration convergence (Stage 1, item 5) was tested separately and was excellent over the validated temperature range. It does not remove the physical-model mismatch identified here.

## Sources

- Iliadis et al., *The 2025 Evaluation of Experimental Thermonuclear Reaction Rates (ETR25)*, ApJS 283, 17 (published 2026-02-19), DOI: 10.3847/1538-4365/ae2bdc.
- Gómez Iñesta, Iliadis & Coc (2017), Bayesian estimation of D+D thermonuclear rates, ApJ 849, 134, DOI: 10.3847/1538-4357/aa9025.
- Repository benchmark transcription: `experiments/reference_data/etr25_dd_rate_benchmarks.csv`.
