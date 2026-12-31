# Experimental Theory Lab

A computational research workspace for evaluating LENR (Low-Energy Nuclear Reactions) claims and related physical mechanisms.

## Research principles

This project separates two tracks:

- **CORE PHYSICS**: established physical laws and experimentally confirmed phenomena.
- **HYPOTHESIS LAB**: speculative mechanisms, recorded as hypotheses with explicit assumptions and falsifiable predictions.

A simulation is not experimental confirmation. Each model must document its assumptions, parameter sources, numerical limits, uncertainties, and validation checks.

## Current research: LENR

Initial work focuses on:

1. Coulomb-barrier penetration for bare deuterium nuclei (baseline).
2. Muon-catalyzed fusion as a confirmed comparison case.
3. Screening and condensed-matter effects in metal lattices.
4. Separate exploratory models for LENR hypotheses, without treating them as established physics.
5. Energy accounting and testable predictions.

## Repository structure

```text
docs/                 Research plan, principles, and lab log
LENR/
  01_coulomb_barrier/ Baseline D-D Gamow-factor model
  02_muon_catalysis/  Planned reference model
  03_metal_lattice/   Planned condensed-matter models
  04_hypothesis_models/ Exploratory hypotheses
notebooks/            Reproducible analysis notebooks
results/              Generated plots and numerical outputs
```

## Run the first simulation

Requirements:

```bash
python -m pip install -r requirements.txt
```

Run:

```bash
python LENR/01_coulomb_barrier/simulation.py
```

The model calculates the Gamow penetration factor for a pair of bare deuterons. It is **not** a complete thermonuclear reaction-rate model: it omits the nuclear S-factor, thermal averaging, screening, lattice effects, and reaction kinetics.

## Scientific status labels

- `ESTABLISHED`: supported by reproducible experiments and accepted theory.
- `SUPPORTED_MODEL`: a model with empirical support, but limited scope.
- `HYPOTHESIS`: proposed mechanism not independently established.
- `UNVERIFIED_CLAIM`: reported observation requiring independent reproduction.

## Project rule

Never tune parameters solely to obtain a desired result. Record negative results, uncertainties, and model limitations alongside positive findings.
