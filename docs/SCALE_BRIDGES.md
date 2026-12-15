# Physics ladder and scale bridges

Lengths are examples of domain extents, not a total order of physics or strict transition thresholds. Models overlap; selection depends on Knudsen number, optical depth, ionization, coupling strength, Mach number, dynamical time, resolution and the requested observable.

| Level | Typical extent | Candidate reference solver | First benchmark |
|---|---:|---|---|
| S0 elementary/nuclear (optional) | 10^-15–10^-10 m | published QED/QCD/nuclear tables; NICEIL | hydrogen levels, measured binding energies with stated model scope |
| S1 molecule | 10^-10–10^-8 m | classical MD with vetted potential; LAMMPS | two-body energy, equilibrium distributions, transport coefficient |
| S2 material / dust / microvolume | 10^-7–1 m | kinetic or continuum EOS, grain chemistry | diffusion / heat flow, reaction box |
| S3 planet / stellar interior | 10^6–10^9 m | hydrodynamics, EOS, radiation, stellar evolution; MESA | polytrope, hydrostatic star |
| S4 system / disk | 10^11–10^15 m | softened N-body, gas disk | Kepler orbit, disk benchmark |
| S5 molecular cloud | 10^16–10^19 m | hydro/MHD, chemistry, cooling; AMReX/Grackle candidate | Jeans modes, shock tube, spherical collapse |
| S6 galaxy | 10^20–10^22 m | tree/PM or FMM + gas + stellar populations; GADGET-4 reference | equilibrium disk/halo, resolution study |
| S7 cosmology (later) | >10^22 m | comoving GR-derived equations | standard expansion and perturbation growth |

No need to run an S0 quantum solver to integrate every molecular trajectory. First choose a consistent chemical potential/force-field regime. Classical MD cannot describe nuclear reactions or ionization unless explicitly modeled. Do not extrapolate force fields from condensed phases to diffuse plasma.

## Interface mathematics
For a partition of parent volume, restriction of additive quantities Q is Q_parent = sum Q_child (plus declared field/interaction energy corrections). Intensives derive from the conserved totals and EOS; never average temperatures blindly. Flux matching requires coarse integrated face flux to equal sum of fine fluxes over synchronized time, using refluxing/correction. Record particle crossing and reaction source terms. In gravity, near/far decomposition must not compute the same force twice; define matching boundaries and multipole error.

Prolongation P_s draws an ensemble compatible with macrostate, not its unique history. Define constraints A q_child = q_parent, positivity, species bounds and a conditional distribution. Compare multiple seeds. In deterministic manufactured tests require R(P_s(Q)) = Q within tolerance; in stochastic physical cases check ensemble moments and error bars. If a valid child cannot be generated, leave unresolved.

## Time separation
A molecular micro-simulation can estimate rates or transport coefficients over a short representative interval. It does not march every molecule through cosmic time. A closure needs scale separation, local equilibrium or a quantified non-equilibrium memory; otherwise refine dynamically or declare unsupported. Compare held-out macro predictions with and without closure and report extra model cost. Do not upscale effects based solely on a picture.

## Example S5 -> S1 feedback
A cloud cell supplies number density, temperature, radiation, abundances and dust properties. A validated kinetics calculation or micro sample returns rate coefficients, cooling and uncertainty within its applicability. The hydro solver uses the closure as source terms with energy/species accounting. The reverse query cannot recover the actual molecules. First implement only a reaction-box/hydro coupling with known rates; MD-derived rates are optional and must be independently validated.

## Spatial hierarchy
Keep geometric AMR levels separate from physics levels. A binary linear-size hierarchy over 30 decades needs ceil(log2(10^30)) = 100 splits along a path. Avoid a full 8^100 tree. Multi-root tiles, explicit parent IDs and variable-length paths permit deep logical paths; Morton64 holds at most 21 bits per axis in 3D. A 100-level address needs 300 path bits before metadata. Jump between physical models via bridge records instead of forced adjacent subdivisions.

### Related external research intake (2026-12-15)

[Middle Ground / Pressure research note](static-scalar-hierarchy.md): exploratory external evidence, constraints, negative results and proposed follow-up; no new native claim or completed gate.
