# D-D S-factor reference audit: Gómez Iñesta, Iliadis & Coc (2017)

**Status:** source reviewed; implementation pending  
**DOI:** https://doi.org/10.3847/1538-4357/aa9025  
**Preprint:** https://arxiv.org/abs/1710.01647

## Why this source is selected

This paper evaluates both non-resonant D-D branches:
- d(d,n)3He
- d(d,p)3H

It combines five experimental data sets: Leonard et al. (2006), Greife et al. (1995), Brown & Jarmie (1990), and two independent Krauss et al. (1987) data sets (Münster and Bochum).

The analysis uses an ab initio energy-dependence model from Arai et al. (2011), scaled against the measurements. It samples six parameters per reaction: one overall theoretical scale factor and five data-set normalization factors. Statistical and systematic uncertainties are included, and a robust regression treatment reduces the influence of potential outliers.

The authors use three MCMC chains of 7,500 steps, with 2,000 burn-in steps, and report checks with longer chains.

## Published S(0) results

Values below are medians with 68% credible intervals, in keV barn:

| Channel | S(0) |
|---|---:|
| d(d,n)3He | 51.70 (+0.54 / -0.51) |
| d(d,p)3H | 53.26 (+0.55 / -0.59) |

The scale factors are:
- d(d,n)3He: 0.961 (+0.010 / -0.010)
- d(d,p)3H: 0.956 (+0.010 / -0.011)

These S(0) intervals are not independent polynomial-coefficient errors. They arise from the posterior model.

## Energy range and limitations

The Arai et al. theoretical energy dependence was considered reliable by the authors only at low energies. Data above 0.6 MeV center-of-mass were excluded from the Bayesian fit because the theoretical model underestimates measurements above 1 MeV. The paper states that its Bayesian reaction-rate calculation is valid up to 2 GK; rates above that temperature are adopted from an earlier evaluation.

The fit therefore must not be extrapolated as an unrestricted universal S-factor law.

## Implementation decision

Do not replace the current Krauss polynomial with a made-up polynomial using only S(0) and its uncertainty. That would discard the energy dependence and posterior correlations.

The preferred implementation is:
1. Obtain a machine-readable Arai et al. S(E) curve or the posterior samples/code used by Gómez Iñesta et al.
2. Preserve the posterior scale and normalization uncertainty treatment, including correlations.
3. If posterior samples cannot be recovered, use the paper's published recommended reaction-rate table as an independent validation benchmark, not as fabricated S(E) posterior samples.
4. Keep the Krauss polynomial as a separately labelled legacy comparison model.

## Published rate benchmark

The companion CSV records selected entries from Table 3 of Gómez Iñesta et al. Rates are N_A<sigma*v> in cm^3 mol^-1 s^-1. The rate factor uncertainty is the 16th-to-84th percentile factor (approximately 68% coverage). The paper reports about 1.1% rate factor uncertainty at most temperatures.

For comparison with this repository's <sigma*v> in m^3/s per particle pair:

    <sigma*v> [m^3/s] = rate_table [cm^3 mol^-1 s^-1] * 1e-6 / N_A

Use only the Bayesian table entries at T <= 2 GK. The authors adopt earlier rates above 2 GK.

## Scientific scope warning

This evaluation is a conventional thermonuclear bare-nucleus plasma reference. It does not validate a condensed-matter or LENR mechanism, and it does not model lattice screening.
