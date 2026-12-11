# Integration and pinned references

These are actual gitlinks intended as read-only research inputs, not linked libraries or implemented adapters. Pins were obtained from the accessible repository commits during bootstrap. The pin is reproducible even when upstream main advances. Selectively initialize; never use --recursive because upstream projects may depend on one another. Upstream code and license audits are required before redistribution or linking. Changes in upstream behavior require explicit migration tests.

| Repository | Pin | Owner responsibility |
|---|---|---|
| [BABE](https://github.com/clickbytes/BABE/tree/c7fbd185ea1dc4324cb06d5c03e0fba32f8f488a) | `c7fbd185ea1dc4324cb06d5c03e0fba32f8f488a` | Matter population evolution; import effective-law contracts and conservation tests, not speculative cosmology. |
| [MATTER](https://github.com/clickbytes/MATTER/tree/4c7fbd0b5ddc7f50d860aff07a456f9bc0b302e7) | `4c7fbd0b5ddc7f50d860aff07a456f9bc0b302e7` | Relational ledger, context, units, reductions and information loss; not a numerical solver. |
| [NICEIL](https://github.com/clickbytes/NICEIL/tree/9c36a171e9bdcb4d3d167e66fa99bc1882358a37) | `9c36a171e9bdcb4d3d167e66fa99bc1882358a37` | Nuclear masses, nuclear/electronic states and reaction landscape; validate source coverage. |
| [TRUTH](https://github.com/clickbytes/TRUTH/tree/fd136de73c56f5c652c0d8c9f3189bf4a91003b5) | `fd136de73c56f5c652c0d8c9f3189bf4a91003b5` | Observation operators, calibration, causal null, synthetic and independent controls. |
| [SEED](https://github.com/clickbytes/SEED/tree/69425004d1baec92c87928e0598b3451e6bcff36) | `69425004d1baec92c87928e0598b3451e6bcff36` | Parameter accounting; negative results on simple common flavour hierarchies. |
| [SEED-G](https://github.com/clickbytes/SEED-G/tree/c0584e7f0e127f667127c2bdbb1712d8582d86e6) | `c0584e7f0e127f667127c2bdbb1712d8582d86e6` | Typed genealogy of laws, approximations and shared inputs. |
| [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/tree/c9946cb371c8ea8a7d79e251bcbbe72737149b00) | `c9946cb371c8ea8a7d79e251bcbbe72737149b00` | Correspondence and invariant ratios; distinguish equivalence from O6 hypotheses. |
| [time-matters](https://github.com/clickbytes/time-matters/tree/d5a13735bbb0a6959e480645c4eba931214e0908) | `d5a13735bbb0a6959e480645c4eba931214e0908` | Binding, phase, internal energy and clock counterexamples; D1-077 and D1-127. |
| [AVED](https://github.com/clickbytes/AVED/tree/d17643a4955079bcaeb43b0497193840912726e8) | `d17643a4955079bcaeb43b0497193840912726e8` | Conditional scalar criticality and inflation; preserve failed benchmark. |
| [dessert](https://github.com/clickbytes/dessert/tree/531ad8e064572b3763bff2b9efa262b9f31e762a) | `531ad8e064572b3763bff2b9efa262b9f31e762a` | High-energy threshold matching and alternatives to an empty desert. |
| [ASAP](https://github.com/clickbytes/ASAP/tree/6d6c13436f10b9c886d2e9b2012d045adb5c9be1) | `6d6c13436f10b9c886d2e9b2012d045adb5c9be1` | Spectral inference, mixing and observational bias. |
| [mass-confusion](https://github.com/clickbytes/mass-confusion/tree/02534cb51fda9150e8c7dae99a30a82f09aadac7) | `02534cb51fda9150e8c7dae99a30a82f09aadac7` | Relative mass variation as a conditional, falsifiable extension. |

## Adapter contracts
- BABE: populations and regime adapters, conservation and convergence; maintain upstream distinction between local cloud and cosmological spacetime. GENESIS historical source may need separate access.
- MATTER: typed relation records and reductions, provenance and unknown values; store heavy numerical arrays outside relational ledger. Not a mandate to use NOVA VM in CUDA loops.
- NICEIL: read versioned tables with units, coverage and uncertainty; reject missing species; do not import historical unverified extrapolations as facts.
- TRUTH/ASAP: observation operator, covariance, measurement distortions and causal null; FTL is not an established channel.
- Objectivity/time-matters/mass-confusion: invariants and testable differential effects, not core replacements. Import known exclusions and open questions.
- SEED/SEED-G/AVED/dessert: parameter accounting, typed graph, optional scalar physics; resolve known failed reference gate on instability scale before using it as selection criterion. FOUNDATION conventions explicitly named.

## Optional links, not installed
[research-boilerplate pinned reference](https://github.com/clickbytes/research-boilerplate/tree/6a4b5c47813bae2562486289996d2f348b4a77fe) for record/release conventions; NOVA/NOVA-X optional computational benchmarks if useful; GERG/ANDROMEDA direction as observational context only, confirm exact repository and revision before import. FAFO and MIDDLE GROUND are programme names inside FRACTALS at bootstrap, not assumed accessible standalone repos.

## Workflow
```sh
git submodule update --init --depth 1 -- related/BABE related/MATTER
git submodule status
```
If a shallow pin cannot be fetched, use non-shallow initialization of that named path. Do not recursively checkout other projects. Record actual checked-out commit and adapter version in manifests. A pin update is a separate reviewed commit; validate bridge tests, record breaking changes and preserve earlier runs. Do not edit submodules to fix FRACTALS; submit a separate upstream proposal when authorized.
