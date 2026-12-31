# Experimental Theory Lab

A computational research workspace for evaluating LENR (Low-Energy Nuclear Reactions) claims and related physical mechanisms.

## Research principles

This project separates two tracks:

- **CORE PHYSICS**: established physical laws and experimentally confirmed phenomena.
- **HYPOTHESIS LAB**: speculative mechanisms, recorded as hypotheses with explicit assumptions and falsifiable predictions.

A simulation is not experimental confirmation. Each model must document its assumptions, parameter sources, numerical limits, uncertainties, and validation checks.

## Current research: LENR

1. Coulomb-barrier penetration for bare deuterium nuclei.
2. Maxwellian energy distributions and conventional D-D thermonuclear reactivity.
3. Muon-catalyzed fusion as a confirmed comparison case.
4. Screening and condensed-matter effects in metal lattices.
5. Separate exploratory models for LENR hypotheses.
6. Energy accounting and testable predictions.

## Repository structure

    docs/                 Research plan, principles, and lab log
    LENR/
      01_coulomb_barrier/ Gamow factor and Maxwellian D-D rate baseline
      02_muon_catalysis/  Planned reference model
      03_metal_lattice/   Planned condensed-matter models
      04_hypothesis_models/ Exploratory hypotheses
    notebooks/            Reproducible analysis notebooks
    results/              Generated plots and numerical outputs

## Run

    python -m pip install -r requirements.txt
    python LENR/01_coulomb_barrier/simulation.py
    python LENR/01_coulomb_barrier/rate_analysis.py
    python -m pytest

The D-D reactivity calculation is a conventional bare-nucleus plasma baseline. It is not a condensed-matter or LENR model.

## Scientific status labels

- \`ESTABLISHED\`: supported by reproducible experiments and accepted theory.
- \`SUPPORTED_MODEL\`: a model with empirical support, but limited scope.
- \`HYPOTHESIS\`: proposed mechanism not independently established.
- \`UNVERIFIED_CLAIM\`: reported observation requiring independent reproduction.

## Project rule

Never tune parameters solely to obtain a desired result. Record negative results, uncertainties, and model limitations alongside positive findings.
