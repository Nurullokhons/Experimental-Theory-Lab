# Low-temperature D-D rate discrepancy audit (1, 10, 100 MK)

**Date:** 2027-01-01  
**Status:** formula/unit audit completed; remaining difference is primarily S(E) model/provenance and fit-range applicability, not an identified implementation error.

## 1. Code reviewed

- `LENR/01_coulomb_barrier/rate_model.py`
- `LENR/01_coulomb_barrier/simulation.py`
- `tests/test_dd_rate_model.py`

## 2. Formula and constants audit

### Reduced mass
The code uses the deuteron nuclear mass:
`m_D = 2.013553212745 u`
and
`mu = m_D / 2 = 1.0067766063725 u`.
With `1 u = 1.66053906660e-27 kg`, this gives
`mu = 1.671791886220507e-27 kg`.

This is appropriate for the D-D relative-motion coordinate. The mass choice is not the source of a several-percent rate discrepancy.

### Gamow exponent
For D-D, the exact constants give
`2*pi*eta = 31.2910585263 * sqrt(mu_u / E_keV)`
for Z1=Z2=1. The code uses 31.29, a relative coefficient difference of about 0.0034%, far too small to explain the observed 1–9% differences.

### Maxwellian relative-energy distribution
The code uses
`f(E) = 2/sqrt(pi) * sqrt(E)/(kT)^(3/2) * exp(-E/kT)`
with E and kT both in keV. Independent quadrature gives normalization 1 to better than 1e-12 at 1, 10 and 100 MK. The mean relative energy is exactly the expected `3/2 kT` to numerical precision.

### Relative speed
`v(E) = sqrt(2 E_J / mu_kg)` is correct for center-of-mass relative kinetic energy. The conversion `1 keV = 1.602176634e-16 J` and `1 barn = 1e-28 m^2` is correct.

### Rate units
The integral `integral sigma(E) v(E) f(E) dE` returns m^3/s because f(E)dE is dimensionless. Conversion to ETR25 units is:
`N_A <sigma v> [cm^3 mol^-1 s^-1] = <sigma v> [m^3/s] * N_A * 1e6`.
This conversion is correct.

### Independent integration
The current implementation was independently reproduced using adaptive quadrature over energy. It returned the same values as the repository calculation at 1, 10 and 100 MK to the displayed precision. No numerical integration or unit-conversion defect was identified.

## 3. Krauss coefficients and fit interval

The coefficients in the code match the Krauss parameterization reproduced in the cited source:
- D(d,p)T: `S(E)=52.9 + 0.019 E + 1.92e-3 E^2` keV b.
- D(d,n)3He: `S(E)=49.7 + 0.170 E + 2.12e-3 E^2` keV b.

Here E is center-of-mass energy in keV. The reported fit/data interval is approximately 2.98–162.5 keV. The original Krauss publication describes measurements over this interval (DOI 10.1016/0375-9474(87)90302-2).

## 4. Key finding: the 1 MK benchmark is outside the Krauss fit interval

The Gamow-peak estimate `E0 = (b kT / 2)^(2/3)`, with `b = 31.2910585 sqrt(mu_u)`, is approximately:
- 1 MK: 1.22 keV;
- 10 MK: 5.68 keV;
- 100 MK: 26.3 keV.

Fractions of the current rate integrand outside the Krauss interval 2.98–162.5 keV:

| Temperature | Channel | Below 2.98 keV | Above 162.5 keV |
|---:|---|---:|---:|
| 1 MK | D(d,p)T | 99.99935% | negligible |
| 1 MK | D(d,n)3He | 99.99935% | negligible |
| 10 MK | D(d,p)T | 1.294% | negligible |
| 10 MK | D(d,n)3He | 1.279% | negligible |
| 100 MK | D(d,p)T | 0.000074% | 0.000304% |
| 100 MK | D(d,n)3He | 0.000067% | 0.000367% |

Therefore:
- 1 MK is not a valid direct test of the Krauss fit: essentially the entire calculated rate is based on low-energy extrapolation below the fit interval.
- 10 MK is mostly within the fit interval, but the low-energy tail is a small extrapolated contribution.
- 100 MK is effectively fully within the documented interval. The remaining ~9% mismatch with ETR25 at 100 MK cannot be attributed to extrapolation beyond the Krauss fit interval.

## 5. Current rates vs ETR25 median

| T | Channel | Current Krauss model | ETR25 median | Difference |
|---:|---|---:|---:|---:|
| 1 MK | D(d,n)3He | 1.26567e-8 | 1.323e-8 | -4.33% |
| 1 MK | D(d,p)3H | 1.34183e-8 | 1.361e-8 | -1.41% |
| 10 MK | D(d,n)3He | 22.8037 | 24.29 | -6.12% |
| 10 MK | D(d,p)3H | 23.8006 | 24.67 | -3.52% |
| 100 MK | D(d,n)3He | 228855.9 | 251800 | -9.11% |
| 100 MK | D(d,p)3H | 220410.2 | 241400 | -8.70% |

Rates are `N_A<sigma v>` in cm^3 mol^-1 s^-1. ETR25 numbers are transcribed from repository benchmark CSV; this audit does not independently re-transcribe the journal tables.

## 6. Interpretation

1. The reduced mass, Gamow coefficient, Maxwellian PDF, relative speed, energy conversion, barn conversion and Avogadro conversion are consistent.
2. The current rate implementation agrees with an independent adaptive-quadrature implementation.
3. The 1 MK discrepancy is not a useful validation of the Krauss fit because the dominant energies are below the published fit interval.
4. The 10 MK discrepancy is small-to-moderate; only about 1.3% of the current integrand lies below the fit interval.
5. The 100 MK discrepancy is the cleanest comparison within the Krauss interval. It likely reflects the difference between the legacy Krauss S(E) parameterization and the modern Bayesian ETR25 evaluation, including their data treatment and uncertainty model. It is not explained by the checked constants or numerical formula.
6. The current deterministic model does not propagate the experimental covariance/uncertainties of the Krauss fit parameters, so its output is not a full uncertainty distribution.

## 7. Decision / next work

- Do not modify mass constants, units, or Maxwellian formula; no defect was found.
- Keep the Krauss polynomial as a legacy deterministic reference, explicitly bounded to its documented energy interval.
- Treat the 1 MK result as extrapolative and not as a validation point.
- Use 100 MK as the most informative low-to-intermediate temperature diagnostic among these three.
- Next investigate the exact Krauss parameter covariance/uncertainties and compare the energy-dependent S(E) with the Bayesian model underlying ETR25. Do not tune coefficients to match ETR25.
