# Krauss polynomial vs digitized Viviani et al. (2023) S-factor

## Scope

This is a first-pass comparison of the current Krauss polynomial in `LENR/01_coulomb_barrier/rate_model.py` with the central cyan-band trace digitized from Figure 1 of Viviani et al. (2023).

The digitized curve is raster-derived and is not author-supplied numerical data. Its visible band edges are not statistical confidence limits. The pointwise comparison uses only the digitized central trace; the extracted band is not propagated as a formal uncertainty distribution.

## Pointwise comparison

Selected energies are tabulated in `experiments/reference_data/dd_sfactor_krauss_vs_viviani.csv`.

Within the approximate Krauss source range (about 2.98–162.5 keV):
- D(d,n)3He: the polynomial is close at low energies but is about 23% above the digitized central trace at 150 keV and about 27% above at 162.5 keV.
- D(d,p)3H: the polynomial is about 8% above at 150 keV and about 13% above at 162.5 keV.
- The signed difference changes with energy; there is no single constant normalization offset.

Outside the Krauss source range, the polynomial rapidly diverges from the digitized curve. At 500 keV it is about 2.1–2.2 times the digitized central trace; at 1 MeV it is about 7.7–7.9 times. These are extrapolation diagnostics, not evidence that the digitized trace is exact.

## Maxwellian-averaged reactivity comparison

A numerical quadrature was performed with the same bare-nucleus Gamow factor, reduced mass, Maxwell relative-energy PDF, and velocity factor as the repository model. The Krauss S(E) polynomial was compared against log-log interpolation of the digitized central curve. The reported values are in m^3/s.

| T (K) | Channel | Digitized-curve reactivity | Krauss reactivity | Krauss relative difference |
|---:|---|---:|---:|---:|
| 1.0e7 | D(d,n)3He | 3.8610e-29 | 3.7866e-29 | -1.93% |
| 1.0e7 | D(d,p)3H | 3.8570e-29 | 3.9522e-29 | +2.47% |
| 1.0e8 | D(d,n)3He | 3.9909e-25 | 3.8002e-25 | -4.78% |
| 1.0e8 | D(d,p)3H | 3.8684e-25 | 3.6600e-25 | -5.39% |
| 5.0e8 | D(d,n)3He | 9.1400e-24 | 1.0827e-23 | +18.46% |
| 5.0e8 | D(d,p)3H | 8.3719e-24 | 9.0316e-24 | +7.88% |
| 1.0e9 | D(d,n)3He | 2.3155e-23 | 3.8773e-23 | +67.45% |
| 1.0e9 | D(d,p)3H | 2.0572e-23 | 3.1382e-23 | +52.55% |
| 2.0e9 | D(d,n)3He | 4.8531e-23 | 1.4255e-22 | +193.73% |
| 2.0e9 | D(d,p)3H | 4.2316e-23 | 1.1718e-22 | +176.92% |

These are diagnostic comparisons, not a validation against an independent high-precision S(E) dataset. At the higher temperatures, the Maxwellian integral samples energies where the old Krauss polynomial is being extrapolated beyond its source range. The digitized curve is also only an approximate raster reconstruction.

## Interpretation

1. The existing polynomial is a usable legacy approximation at sufficiently low energies, but its accuracy degrades toward the upper end of its fitted range.
2. Extrapolating the quadratic polynomial to hundreds of keV or MeV produces rapidly increasing S(E) and materially inflated reactivities.
3. The digitized Viviani curve should remain a separate reference model until its digitization, energy calibration, and theoretical band extraction are independently reviewed.
4. Do not replace the production S-factor function solely on the basis of this first-pass comparison.
5. The next validation step is to inspect the image-processing procedure and quantify sensitivity to calibration, cyan-band threshold, bin width, and interpolation method. Then compare rate benchmarks with ETR25 in its applicable temperature range.

## Reproducibility note

The comparison uses:
- the repository's constants and bare-nucleus Gamow factor;
- a log-spaced integration grid from 0.001 to 2000 keV;
- log-log interpolation of the digitized central S(E);
- the existing Krauss quadratic polynomial;
- trapezoidal numerical integration.

The digitized curve was clamped to its endpoint values outside the extracted energy interval for numerical completeness; contributions from those tails are negligible for the listed temperature range. This does not extend the scientific validity of the digitized data.
