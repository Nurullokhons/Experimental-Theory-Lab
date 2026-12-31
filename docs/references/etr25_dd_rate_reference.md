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
