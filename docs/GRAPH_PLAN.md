# FAFO / MIDDLE GROUND: mutable D6 genealogy

For engineering assignments, see the [agent guide](../MASTERPROMPT_GRAPH_PLAN.md) and [task graph](../graph-plan.json). From the repository root, run python graph_task.py P00.01.1.spec for the first assignment. The D0-D6 identifiers below track research ancestry.

57 planned nodes, 65 parent edges, eight families, eight crossover nodes. Depth is longest mutation lineage, not spatial AMR depth, scale index or engineering phase. The initial graph schedules candidate model changes/tests; a test that does not alter physics is administrative and can be attached without consuming depth. The initial assigned depths are reserved campaign slots, never an assertion that the corresponding physical mutations have been executed.

```mermaid
flowchart TD
  D0["D0 D0: Reference physics and frozen corpus"]
  A1["A1 D1: Reference dispersion"]
  A2["A2 D2: Operational clock"]
  A3["A3 D3: Mutate energy coupling"]
  A4["A4 D4: Composite clocks"]
  A5["A5 D5: Common rate"]
  A6["A6 D6: Clock discriminator"]
  B1["B1 D1: Distinct speeds"]
  B2["B2 D2: RG reference"]
  B3["B3 D3: Mutate coupling network"]
  B4["B4 D4: Radiative limits"]
  B5["B5 D5: Shared cone"]
  B6["B6 D6: Causal discriminator"]
  C1["C1 D1: Energy ledger"]
  C2["C2 D2: Nuclear/atomic binding"]
  C3["C3 D3: Mutate inertia"]
  C4["C4 D4: Composite stress-energy"]
  C5["C5 D5: Propagate via bridges"]
  C6["C6 D6: Composition discriminator"]
  D1["D1 D1: Geometry reconstruction controls"]
  D2["D2 D2: Coordinate-free graph"]
  D3["D3 D3: Mutate locality"]
  D4["D4 D4: Dimension reconstruction"]
  D5["D5 D5: Effective geometry"]
  D6["D6 D6: Geometric discriminator"]
  E1["E1 D1: State schema"]
  E2["E2 D2: Reference ladder"]
  E3["E3 D3: Perturb inputs"]
  E4["E4 D4: Bridge mutation"]
  E5["E5 D5: Fractal diagnostics"]
  E6["E6 D6: Cross-scale prediction"]
  F1["F1 D1: Causal observation"]
  F2["F2 D2: Constraint map"]
  F3["F3 D3: Mutate observation model"]
  F4["F4 D4: Identifiability"]
  F5["F5 D5: Blind predictions"]
  F6["F6 D6: Empirical verdict"]
  G1["G1 D1: Audit criticality"]
  G2["G2 D2: Fixed-point comparison"]
  G3["G3 D3: Mutate common sector"]
  G4["G4 D4: Coupled flow"]
  G5["G5 D5: Parameter reduction"]
  G6["G6 D6: Foundation verdict"]
  H1["H1 D1: Transform dictionary"]
  H2["H2 D2: Counterexamples"]
  H3["H3 D3: Mutate relational dynamics"]
  H4["H4 D4: Bridge descriptions"]
  H5["H5 D5: Identifiability test"]
  H6["H6 D6: MIDDLE GROUND verdict"]
  X1["X1 D3: Clock from complete internal energy"]
  X2["X2 D4: Shared cone from relational dynamics"]
  X3["X3 D5: Energy transfer through 8D bridges"]
  X4["X4 D5: Criticality versus cone emergence"]
  X5["X5 D6: Observable distinction"]
  X6["X6 D6: Universal clock across matter"]
  X7["X7 D6: Shared effective structure"]
  X8["X8 D5: Scale-dependent geometry versus AMR artifact"]
  D0 --> A1
  A1 --> A2
  A2 --> A3
  A3 --> A4
  A4 --> A5
  A5 --> A6
  D0 --> B1
  B1 --> B2
  B2 --> B3
  B3 --> B4
  B4 --> B5
  B5 --> B6
  D0 --> C1
  C1 --> C2
  C2 --> C3
  C3 --> C4
  C4 --> C5
  C5 --> C6
  D0 --> D1
  D1 --> D2
  D2 --> D3
  D3 --> D4
  D4 --> D5
  D5 --> D6
  D0 --> E1
  E1 --> E2
  E2 --> E3
  E3 --> E4
  E4 --> E5
  E5 --> E6
  D0 --> F1
  F1 --> F2
  F2 --> F3
  F3 --> F4
  F4 --> F5
  F5 --> F6
  D0 --> G1
  G1 --> G2
  G2 --> G3
  G3 --> G4
  G4 --> G5
  G5 --> G6
  D0 --> H1
  H1 --> H2
  H2 --> H3
  H3 --> H4
  H4 --> H5
  H5 --> H6
  A2 --> X1
  C2 --> X1
  B3 --> X2
  D3 --> X2
  C4 --> X3
  E4 --> X3
  B4 --> X4
  G4 --> X4
  F5 --> X5
  H5 --> X5
  A5 --> X6
  C5 --> X6
  E5 --> X6
  X2 --> X7
  X4 --> X7
  D4 --> X8
  E4 --> X8
```

## A — Phase and clocks

Owner references: time-matters.

| Node | Experiment | Gate |
|---|---|---|
| A1: Reference dispersion | derive/check E,p,phase,proper time for free massive and massless cases | SR reference; analytic residual |
| A2: Operational clock | compare finite internal energy gaps at fixed p and fixed v | independent two-level Hamiltonian; report errors |
| A3: Mutate energy coupling | vary internal-inertial coupling only with explicit action | positive energy; compare SR null |
| A4: Composite clocks | include bound and field energy; isolated stationary and accelerating controls | mass defect and independent composite reference |
| A5: Common rate | compare several species and interaction energies | same-v ratios and covariance; no fit-only criterion |
| A6: Clock discriminator | freeze a new clock observable not used in fit | held-out result or exclude family |

## B — Causal cones and RG

Owner references: time-matters,TRUTH.

| Node | Experiment | Gate |
|---|---|---|
| B1: Distinct speeds | derive characteristic matrix for two fields | uncoupled and mass-mixing nulls |
| B2: RG reference | reproduce published two-sector speed flow | published beta coefficients and reference curve |
| B3: Mutate coupling network | test physically derived interactions vs graph-consensus toy | stability, hyperbolicity, no hand-inserted convergence |
| B4: Radiative limits | propagate thresholds, loop corrections and uncertainties | SME sector-specific constraints, no universal bound |
| B5: Shared cone | test several sectors and composite probes | front velocity and principal symbol, not group speed alone |
| B6: Causal discriminator | compare retarded response/clock predictions | operational causal null and independent constraints |

## C — Energy and binding

Owner references: BABE,NICEIL.

| Node | Experiment | Gate |
|---|---|---|
| C1: Energy ledger | derive conserved quantities for closed and open reference systems | known analytical energy balance |
| C2: Nuclear/atomic binding | compare mass defect and nuclear mass tables | independent data, source overlap audit |
| C3: Mutate inertia | parameterize differential coupling with clear validity | equivalence limits, physical positivity |
| C4: Composite stress-energy | track full internal energy and boundary flux | reference composite and radiation accounting |
| C5: Propagate via bridges | test response across atomic and matter levels | no hidden mass/energy duplication |
| C6: Composition discriminator | predict differential response of new composition | held-out clock/free-fall bound |

## D — Relational geometry

Owner references: MATTER,Objectivity.

| Node | Experiment | Gate |
|---|---|---|
| D1: Geometry reconstruction controls | reproduce causal-set/EPS scoped results | known geometry, independent references |
| D2: Coordinate-free graph | recover distances from relational observations | held-out distances, missing scale documented |
| D3: Mutate locality | change adjacency/topology with explicit rules | causality and stability; compare random graph |
| D4: Dimension reconstruction | compare Hausdorff-like and spectral estimators | known dimension and finite-size controls |
| D5: Effective geometry | recover propagation and weak-field observable | independent target; no inserted metric used as discovery |
| D6: Geometric discriminator | test novel invariant or equivalence-only result | held-out curvature/propagation |

## E — 8D scale transfer

Owner references: BABE,MATTER,NICEIL.

| Node | Experiment | Gate |
|---|---|---|
| E1: State schema | map typed domains and missingness | schema, units, frame and source gates |
| E2: Reference ladder | validate one reference per supported regime | independent solvers and benchmark errors |
| E3: Perturb inputs | propagate dimensionless perturbations through closure | conservation and covariance; sensitivity controls |
| E4: Bridge mutation | compare restriction/prolongation and model switching | roundtrip, matched-error cost, no exact microstate claim |
| E5: Fractal diagnostics | estimate scaling on generated and observed data | matched density and selection nulls; convergence |
| E6: Cross-scale prediction | predict withheld macro observable using validated micro closure | independent comparison, failure allowed |

## F — Observation and inference

Owner references: TRUTH,ASAP.

| Node | Experiment | Gate |
|---|---|---|
| F1: Causal observation | implement observation operator and calibration reference | retarded signal and known delay null |
| F2: Constraint map | record measured limits and covariance | source lineage and regime coverage |
| F3: Mutate observation model | vary noise, aperture and response before test | sham and injected signal controls |
| F4: Identifiability | sensitivity rank and posterior degeneracy | prior and nuisance sensitivity; matched baselines |
| F5: Blind predictions | freeze model and data split by independent lineage | calibration/holdout separation |
| F6: Empirical verdict | report effect, uncertainty, nulls and scope | replication or bounds; not discovery by simulation |

## G — SEED and FOUNDATION

Owner references: SEED,SEED-G,AVED,dessert.

| Node | Experiment | Gate |
|---|---|---|
| G1: Audit criticality | separate F1/F2 endpoint and V2/tangency | check known failed gates and conventions |
| G2: Fixed-point comparison | distinguish scalar minima, RG and flavour symmetry points | typed relation graph, not analogy as derivation |
| G3: Mutate common sector | propose explicit shared action or symmetry | parameter cost, gauge consistency, prior-art dedupe |
| G4: Coupled flow | compute threshold and running with reference solver | reproduce benchmark before interpreting result |
| G5: Parameter reduction | count physical independent parameters and decoder cost | held-out flavour/criticality test; random controls |
| G6: Foundation verdict | state discriminating prediction or reject link | independent observation; no arbitrary retune |

## H — Objectivity equivalence

Owner references: SPECIAL-THEORY-OF-OBJECTIVITY,MATTER.

| Node | Experiment | Gate |
|---|---|---|
| H1: Transform dictionary | define variables, frames and invariant observables | explicit invertible map and domain |
| H2: Counterexamples | test photons, bound states, curvature, anomalies | known equivalence boundaries |
| H3: Mutate relational dynamics | propose explicit underlying rule | no coordinate or clock inserted unnoticed |
| H4: Bridge descriptions | compute both maps and information loss | same observables at same conditions |
| H5: Identifiability test | search dimensionless observational difference | equivalent model baseline and calibration |
| H6: MIDDLE GROUND verdict | classify reparameterization, novel prediction or failure | independent discriminator or no-new-physics verdict |

## Crossovers
| Node | Parents | Depth | Experiment | Gate |
|---|---|---:|---|---|
| X1: Clock from complete internal energy | A2, C2 | 3 | Compare phase beat with bound energy accounting | independent composite control |
| X2: Shared cone from relational dynamics | B3, D3 | 4 | Test physically derived cone convergence on relational model | stable causal dynamics and independent limit |
| X3: Energy transfer through 8D bridges | C4, E4 | 5 | Propagate binding energy with conservative flux correction | roundtrip and boundary accounting |
| X4: Criticality versus cone emergence | B4, G4 | 5 | Try explicit common action with two independent reference gates | no conflation of fixed points; held-out constraint |
| X5: Observable distinction | F5, H5 | 6 | Compare competing representations using sealed probes | independent likelihood and nuisance audit |
| X6: Universal clock across matter | A5, C5, E5 | 6 | Check several forms of energy and macro closures | same-v held-out ratios and uncertainty |
| X7: Shared effective structure | X2, X4 | 6 | Join only if both parent gates pass | novel invariant or document redundancy |
| X8: Scale-dependent geometry versus AMR artifact | D4, E4 | 5 | Compare real dimension estimates under changing resolution | manufactured fractals and matched nonfractal null |

## Mutation protocol
Add immutable model hash, parent IDs, operator, equation/action diff, parameter count, known equivalents, assumptions, domain, anticipated discriminators and evidence references. Freeze score and computational budgets. Reject duplicate physics, invalid units, unstable states and inadmissible symmetry violations; preserve rejected nodes. Administrative literature review may open a task without changing the model. Selection is multiobjective: prediction error, uncertainty, description length, compute cost and novelty against known baselines. Do not maximize an arbitrary scalar score after viewing holdout data. Keep diversity and counterexamples. A new root must be genuinely independent; never evade D6 by re-rooting the same lineage.

Initial pilot: 8 family paths, at most 64 total *new* candidate mutations across the campaign, ≤ 8 per family before review, budget 10^5 cheap evaluations proposed, expensive solver runs separately frozen. No guarantee that the number is feasible. A node at D6 may be evaluated but has no mutation children. A stopped branch is not discarded. New independent campaigns record inherited assumptions explicitly. 
