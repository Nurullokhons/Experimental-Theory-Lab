# D-D Coulomb barrier and Maxwellian reaction-rate baseline

**Model IDs:** ETL-LENR-001 and ETL-LENR-002  
**Track:** CORE PHYSICS / conventional bare-nucleus plasma baseline

## What is included

1. Gamow barrier-penetration factor for two bare deuterons.
2. Maxwell distribution of relative kinetic energies.
3. D-D cross sections from astrophysical S-factor fits.
4. Maxwellian-averaged reactivity, <sigma*v>, for both branches:
   - D(d,p)T
   - D(d,n)He3

The relative-energy Maxwell PDF is

    f(E) = 2/sqrt(pi) * sqrt(E)/(kT)^(3/2) * exp(-E/kT)

The cross section is

    sigma(E) = S(E)/E * exp(-2*pi*eta)

The reactivity is

    <sigma*v> = integral sigma(E) * sqrt(2E/mu) * f(E) dE

E is the center-of-mass relative energy. The result is in m^3/s.

## S-factor parameterization

The initial polynomial fits are reproduced from Krauss et al. D-D measurements in Honda, *Study of the low-energy d+d reaction in liquid metals*, section 2.3 / Table 2.1:

- D(d,p)T: S(E) = 52.9 + 0.019 E + 1.92e-3 E^2 keV*b
- D(d,n)He3: S(E) = 49.7 + 0.170 E + 2.12e-3 E^2 keV*b

These are empirical fits over the measured low-energy range (approximately 3 to 162.5 keV), not precision extrapolations to arbitrary energies. Fit uncertainties are not propagated yet.

Reference: https://tohoku.repo.nii.ac.jp/record/123668/files/170419-Honda-3074-1.pdf

## Run

    python -m pip install -r requirements.txt
    python LENR/01_coulomb_barrier/simulation.py
    python LENR/01_coulomb_barrier/rate_analysis.py

The analysis script prints selected rates and writes:
- results/graphs/dd_maxwellian_distributions.png
- results/graphs/dd_maxwellian_reactivity.png

## Scientific limitations

- Bare nuclei only: no electron screening.
- Maxwell-Boltzmann equilibrium distribution: assumes a classical thermal plasma.
- No lattice, hydride, surface, defect, or condensed-matter model.
- No non-thermal energetic tails or non-equilibrium distributions.
- S-factor fits are empirical and limited to the measured energy range.
- Fit uncertainties and systematic errors are not propagated.
- Reactivity is a rate coefficient per particle pair, not an absolute reaction rate. Number density and kinetic equations are required for that.
- This is a conventional thermonuclear baseline, not evidence for LENR.

## Validation

Run python -m pytest from the repository root.
