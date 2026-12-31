# Research log

## ETL-LENR-001 — Project initialization

**Status:** In progress  
**Track:** CORE PHYSICS baseline plus separately labeled hypothesis work

### Decisions
- Maintain separate CORE PHYSICS and HYPOTHESIS LAB tracks.
- Use the D-D Coulomb-barrier model as an initial baseline.
- Use muon-catalyzed fusion as a confirmed reference phenomenon.
- Do not treat a simulation as experimental proof.

### First numerical model
The first model evaluates the Gamow penetration factor for two bare deuterons:

`P(E) = exp(-2 pi eta)`

with the approximate exponent:

`2 pi eta = 31.29 Z1 Z2 sqrt(mu_u / E_keV)`

This is a barrier-penetration factor only, not a complete fusion rate.

### Known limitations
- No nuclear S-factor.
- No thermal averaging over the Maxwell-Boltzmann distribution.
- No electron screening or metallic lattice.
- No reaction network or product accounting.
- No LENR-specific mechanism.

### Next work
Implement a muon-catalysis reference model, then improve the D-D baseline with thermal averaging and documented nuclear data.
