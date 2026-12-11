# Master specification — v0 draft

## 1. Mission and scope
Build a research instrument, not a visually convincing substitute for physics. Start with standard effective laws and the minimum interface required to exchange conserved observables. The principal research object is the **map between descriptions**: what is retained, what is lost, which assumptions are needed, and when a lower model must be queried. A real galaxy-to-molecule zoom spans roughly 30 orders of length and even more orders of process time. A uniform 3D grid at 1 nm over 10^21 m needs 10^90 cells; no workstation can do that. A sparse hierarchy only helps when local resolution and closure are adequate. A molecule is not a scaled-down galaxy.

Separate:
- visual LOD (never modifies physics), numerical AMR, model-level coarse graining, and measured fractal statistics;
- data-driven snapshots (catalogue observation), generated conditional detail, simulation prediction and hypothetical experiment;
- fixed-background Newtonian baseline, cosmological comoving background and proposed emergent geometry.

## 2. Layered architecture
| Layer | Responsibility | Must not do |
|---|---|---|
| world | stable region IDs, typed quantities, units, frame and ownership | double count parent + active children |
| spatial | sparse boxes, neighbor connectivity, particle index, local coordinate frames | represent full 100-level Morton path in one uint64 |
| model | explicit solver registry, validity, closure and capabilities | silently use chemistry at nuclear energies |
| bridge | conservative restriction/prolongation, sampling, boundary flux | recover nonexistent exact microstate |
| scheduler | error-, time- and resource-driven tasks, rollback | follow camera without declaring refinement policy |
| compute | CPU oracle, GPU tiles and reductions | infer speed from CUDA core count |
| history | events, checkpoints, persistent ancestry, immutable manifests | replace historical details after reseed |
| UI | render snapshots, focus, diagnostics, time controls | use invented numbers as measurements |
| science | independent checks, uncertainties, nulls and graph | promote an attractive pattern into a law |

## 3. First end-to-end scenario
A bounded local cloud in an externally specified galaxy potential, with gas/dust, H/H2 chemistry and a representative microvolume. Use dimensioned initial conditions. Start with an isothermal cloud and no star formation; verify hydrostatics or controlled collapse. Add cooling, dust chemistry, then star formation only after reference gates. Track weighted baryon populations and species abundances, not exact identities of every atom. Separate Lagrangian tracers from Eulerian mass ownership. A tracer crossing a boundary transfers its weight exactly once; nuclear reactions can change rest mass while total accounted energy and appropriate conserved charges obey the model.

Visual progression: galaxy context -> selected cloud (pc) -> core (AU) -> sample volume (m, um) -> molecular ensemble (nm). The intermediate scene may be a representative ensemble, not a literal continuous nested picture. Each pane must show resolution, effective law, provenance and uncertainty. Local perturbations feed back through closures with stated response domain, not arbitrary scaled copies.

## 4. Functional requirements
FR01 reproducible scenario from canonical config + version + seed.
FR02 headless run and checkpoint/resume without UI.
FR03 physical extent, resolution, mass represented per parcel, timestep, error and units at every zoom.
FR04 CPU/GPU backends with explicit capability checks and fallback.
FR05 conservative hand-off and no parent-child double counting.
FR06 independent scheduler clocks, bounded compute budget and backpressure.
FR07 observation export with synthetic/observed distinction.
FR08 explicit nulls for fractal and emergent-geometry claims.
FR09 parameter mutation with immutable lineage, max D6.
FR10 error/refinement diagnostics visible even when aesthetically undesirable.
FR11 snapshot versioning, schema migrations and event logs.
FR12 inspect a region and track it through splits, merges and checkpoints.
FR13 no hidden physics changes from camera, rendering FPS or UI timescale.

## 5. Non-goals
No arbitrary galaxy history reconstruction, exact quantum wavefunction of astrophysical matter, complete QCD or GR solver in v0, literal FTL detector, or mandatory one-number SEED. Do not use absolute mass drift without a dimensionless ratio. Do not confuse a procedural hierarchy with a physical fractal. Do not claim that Newtonian dynamics is false in its valid limit.

## 6. Delivery
Start with documentation and graph; next freeze R00. Implement a minimal baseline, compare independent references, then expand. Ship one reproducible experiment per iteration; research progress is not percentage of physics solved.
