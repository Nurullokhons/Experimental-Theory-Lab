# D-D Coulomb-barrier baseline

**Model ID:** ETL-LENR-001  
**Evidence status:** CORE PHYSICS / simplified baseline

## What it calculates

For a pair of bare deuterons, the program calculates the Gamow barrier-penetration factor:

`P(E) = exp(-2*pi*eta)`

using the approximation:

`2*pi*eta = 31.29 * Z1 * Z2 * sqrt(mu_u / E_keV)`

The implementation stores `log10(P)` to avoid floating-point underflow.

## Run

From the repository root:

```bash
python -m pip install -r requirements.txt
python LENR/01_coulomb_barrier/simulation.py
```

The plot is written to `results/graphs/dd_gamow_baseline.png`.

## Limitations

This is only a barrier-penetration factor at a selected relative energy. It is not a complete D-D fusion probability or reaction rate. It omits:

- nuclear S-factor / measured cross-section;
- thermal averaging over the relative-energy distribution;
- electron screening and condensed-matter effects;
- target density and reaction kinetics;
- reaction products and energy deposition.

The point `E = k_B T` is shown only as a characteristic reference energy. It must not be confused with a Maxwellian-averaged reaction rate.

## Validation

Unit tests are in `tests/test_coulomb_barrier.py`. Install pytest and run:

```bash
python -m pip install pytest
python -m pytest
```
