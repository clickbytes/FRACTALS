# 8D+F state contract

The eight entries are groups of typed information, possibly tensors, distributions or graphs, not eight scalar coordinates. They are a proposed FRACTALS mapping informed by BABE 8D+F and NICEIL's seven descriptive domains, not an amendment to either upstream schema.

| Domain | Example stored fields | Units / representation | Applicability |
|---|---|---|---|
| G geometry | support box, local frame, metric ID, volume, resolution | m, m^3; dimensionless metric in chosen coordinates | metric optional, fixed Euclidean baseline |
| C causality | model propagation cone, event dependencies, retarded times | m/s, s, graph | no faster-than-light inference from correlation |
| Q quantum | species state, spin, density operator or closure | normalized operator, discrete labels | unavailable for coarse parcels |
| P energy/momentum | rest mass, momentum, internal/kinetic/binding energy, stress | kg, kg m/s, J, Pa | specify energy zero and relativistic convention |
| M composition | counts, weighted populations, isotope/species fractions, charge | counts, kg, C, dimensionless fractions | no automatic nuclear-to-chemical conversion |
| I interactions | effective Hamiltonian/force/EOS IDs, field values, coupling versions | model-specific units, dimensionless coupling | validity and uncertainty required |
| T thermodynamics | temperature, pressure, density, entropy, phase | K, Pa, kg/m^3, J/K | ensemble/averaging definition required |
| K kinetics/history | timestamps, event lineage, reaction rates, residence time | s, s^-1, graph | record history vs inferred history |
| F hierarchy | scale ratios, parent/child relation, error, correlation estimates | m, dimensionless exponents | not an additional physical axis |

Every field has status KNOWN, ESTIMATED, UNKNOWN, NOT_APPLICABLE or CONTRADICTORY plus source, frame, epoch and uncertainty. Unknown values never default to zero. Values may be supported only inside a specified scale/temperature/density range.

## Region contract (logical)
```cpp
struct RegionHeader {
  RegionId id, parent;       // stable IDs, not floating coordinates
  ModelId model;
  FrameId frame;
  uint64_t epoch, generation;
  double extent_m, resolution_m;
  double t_s, dt_s;
  uint64_t rng_counter;
  DomainMask available;
  StatusMask field_status;
  ErrorBudget error;
};
```
This is interface pseudocode, not a binary ABI or a compiled struct. Hot arrays are SoA; variable-size domain data live in pools. Stable ID + generation avoids stale handles. Geometry uses local origins and normalized coordinates; conversions to SI are explicit. Parent summary is non-owning after a split; leaf/active representation owns conserved quantities. A separate event ledger records changes of ownership.

## Accounting and uncertainty
Use integrated mass/species counts, momentum, model-appropriate energy, charge and fluxes; distinguish conserved baryon number only in regimes where it is valid. In a Newtonian closed no-reaction test require exact accounting up to floating error. In radiating/open regions include boundary flux and escaped radiation; in GR do not impose an unjustified global energy invariant. Composition fractions sum to one on the declared basis, not mixed molar and mass fractions. Retain covariance or ensemble sample IDs; do not assume independent measurements when they share data. Each reduction records lost observables and reconstruction ambiguity.

## Model exchange
A bridge receives parent summary, context, boundary conditions, requested observable, tolerance and seed. It returns child representation, residuals, lost degrees of freedom, uncertainty, validity and provenance. An unsupported request fails explicitly. Do not serialize arbitrary pointers or GPU addresses. Version schemas, require units, and validate on input.

### Related external research intake (2026-12-15)

[Middle Ground / Pressure research note](static-scalar-hierarchy.md): exploratory external evidence, constraints, negative results and proposed follow-up; no new native claim or completed gate.
