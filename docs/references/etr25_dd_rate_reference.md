# ETR25 D-D reaction-rate reference (2026 publication)

**Publication:** Iliadis et al., *The 2025 Evaluation of Experimental Thermonuclear Reaction Rates (ETR25)*, ApJS 283, 17 (published 2026-02-19).  
**DOI:** https://doi.org/10.3847/1538-4365/ae2bdc  
**Data archive:** https://doi.org/10.5281/zenodo.17610211

## Important distinction

ETR25 is a newer evaluated reaction-rate reference, but it does **not** provide a new independent D-D S(E) posterior curve in its main evaluation. The authors state that the D-D rates are Bayesian rates adopted, with small modifications, from Gómez Iñesta et al. (2017). Table 7 (d(d,n)3He) and Table 8 (d(d,p)3H) are the appropriate published rate benchmarks.

Therefore:
- use ETR25 Tables 7 and 8 as the latest evaluated rate benchmark identified in this audit;
- use Gómez Iñesta et al. (2017) for the Bayesian S-factor model description;
- do not claim ETR25 supplies new independent D-D S-factor posterior samples;
- do not reconstruct S(E) posterior samples from the rate table alone.

## Published rate units

Tables 7 and 8 report N_A <sigma v> in cm^3 mol^-1 s^-1, with temperature in GK. Low, median, and high are the 16th, 50th, and 84th percentiles of the rate probability density. The factor uncertainty is a lognormal approximation and is not always exactly derivable from the three percentiles.

Conversion to the rate coefficient used in this repository:

    <sigma v> [m^3/s] = N_A<sigma v> [cm^3 mol^-1 s^-1] * 1e-6 / N_A

Use this table for validation of the independent numerical integration. Do not use the table to infer arbitrary S(E) values.

## Selected table entries

The accompanying CSV records selected entries transcribed from ETR25 Tables 7 and 8 at 0.001, 0.01, 0.1, 1, and 2 GK. Values above the matching temperature are printed in parentheses in ETR25 and use high-temperature rates from Coc et al. (2015); the selected 2 GK entries are below that transition.

## Research implementation decision

The current code's Krauss polynomial remains a legacy approximation. The next implementation should compare its integrated rates with the ETR25 table at matching temperatures, while separately documenting the S-factor model provenance. A fully probabilistic S(E) implementation requires the Arai theoretical curve and Bayesian posterior samples or a documented reproducible equivalent; rate-table percentiles alone are insufficient to reconstruct correlated S(E) samples.

## Scientific scope

These are conventional laboratory thermonuclear rates for bare-nucleus reactions. They are not a condensed-matter calculation and do not validate LENR.


## Additional modern ab initio reference (2023)

**Publication:** M. Viviani, L. Girlanda, A. Kievsky, D. Logoteta, and L. E. Marcucci, *Theoretical Study of the d(d,p)3H and d(d,n)3He Processes at Low Energies*, Physical Review Letters **130**, 122501 (2023).  
**DOI:** https://doi.org/10.1103/PhysRevLett.130.122501  
**Open preprint:** https://arxiv.org/abs/2207.01433

The authors solve the four-body scattering problem using the hyperspherical-harmonics method with modern two- and three-nucleon interactions derived from chiral effective field theory. They report astrophysical S factors, the quintet suppression factor, and spin observables. Their preliminary theoretical uncertainty estimate is based on varying the interaction cutoff (500 and 600 MeV).

Reported zero-energy S-factor estimates:
- d(d,p)3H: S(0) = 50.8 ± 1.9 keV b.
- d(d,n)3He: S(0) = 51.0 ± 1.4 keV b.

**How to use this reference:** treat it as an independent modern theoretical cross-check of the low-energy D-D S-factor and of the assumptions behind the legacy polynomial model. Do not treat the quoted S(0) values as a complete tabulation of S(E), nor interpret the quoted cutoff variation as a full Bayesian posterior. The published figure and energy-dependent calculation must be inspected before implementing an energy-dependent replacement.

## Reference hierarchy for this project

1. ETR25 Tables 7 and 8: evaluated thermonuclear-rate benchmarks and rate uncertainties.
2. Gómez Iñesta et al. (2017): Bayesian experimental normalization and rate methodology used as the basis for the D-D rates in ETR25.
3. Viviani et al. (2023): independent modern ab initio theoretical calculation and a useful low-energy S(0) cross-check.
4. Arai et al. (2011): earlier ab initio S(E) input used by the 2017 Bayesian evaluation; retain as a source to audit, not as the only current theoretical reference.

These sources answer different questions and must not be merged into one synthetic curve without a documented statistical and physical procedure.


## Figure-level audit of Viviani et al. (2023)

The open arXiv HTML version (arXiv:2207.01433v1, submitted 2022-07-04; linked to the 2023 PRL publication) exposes Figure 1 as a separate image:
https://arxiv.org/html/2207.01433v1/sfactor2_band.png

Figure 1 contains two panels:
- left: d(d,n)3He;
- right: d(d,p)3H.

The horizontal axis is the center-of-mass energy E_cm in MeV (logarithmic scale); the vertical axis is S-factor in keV b (logarithmic scale). The cyan band/curve is the authors' calculation with N3LO500/N2LO500 and N3LO600/N2LO600 chiral interactions; its width represents the spread between cutoff choices, not a posterior credible interval. Experimental points from multiple datasets are overlaid.

The paper states that the total cross section includes partial waves through L=4. Below deuteron laboratory energy T_d = 100 keV, L=0 transition amplitudes dominate, but a contribution from an L=1 amplitude is already sizable and becomes dominant above T_d = 100 keV. The paper defines E_cm = T_d/2 for a deuteron beam on a stationary deuteron target. Therefore, the 100 keV laboratory-energy statement corresponds to E_cm = 50 keV; do not confuse the two energy conventions.

The plotted curve is a useful independent theoretical reference, but the HTML article does not expose a numerical table of the curve values. Any digitization must therefore be stored as digitized/approximate data with an explicit digitization uncertainty and must not be represented as author-supplied tabular data. The figure's logarithmic axes must be calibrated before extraction.

**Audit conclusion:** Figure 1 is sufficient to establish the plotted energy range, channel ordering/trend, and comparison with experimental data. It is not sufficient by itself to claim high-precision numerical S(E) values. Before implementing a curve, prefer author-supplied numerical data or source code if found; otherwise perform documented digitization and retain its uncertainty separately from the theoretical band.


## Digitized Figure 1 data (user-supplied raster, 2027-01-01)

A first-pass digitization of Figure 1 from Viviani et al. (2023) has been added at:

`experiments/reference_data/viviani_2023_figure1_digitized.csv`

The source raster supplied in the project conversation was 2048 × 1181 pixels. The two panels were processed separately:
- `D(d,n)3He`: left panel;
- `D(d,p)3H`: right panel.

The CSV contains 20-pixel horizontal bins (approximately 68 rows total), with:
- `E_cm_MeV`: calibrated center-of-mass energy;
- `S_center_keV_b`: median cyan-curve pixel position in the bin;
- `S_lower_keV_b` and `S_upper_keV_b`: lower and upper S-factor envelope from the detected cyan pixels;
- source pixel-bin coordinates and pixel counts for traceability.

Calibration uses the logarithmic major ticks visible in the raster: E_cm = 0.001, 0.01, 0.1, and 1 MeV on each panel; S = 10, 100, and 1000 keV b. The extraction detects the cyan theoretical band, not the experimental red/green/blue/magenta markers.

**Important limitations:** this is raster digitization, not author-supplied numerical output. The extracted upper/lower envelope is the visible cyan-band pixel envelope and includes line thickness, anti-aliasing, raster resolution, and calibration error. It is not a statistically defined confidence interval. The two cutoff calculations are not independently identified as separate numerical series in this CSV; the envelope only records the visible band extent. The digitized values must not be treated as precision reference data or used to claim more accuracy than the figure supports.

The digitized central curve approaches approximately 52 keV b at the low-energy end for both channels, consistent at a visual level with the paper's quoted S(0) estimates (51.0 keV b for d(d,n)3He and 50.8 keV b for d(d,p)3H). This is a sanity check, not a fitted S(0) result.
