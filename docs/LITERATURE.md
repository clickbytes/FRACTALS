# Prior-art starting ledger

Reading level in this bootstrap is metadata/selected extracts, not comprehensive full-text verification. Exact paper equations must be read and recorded before implementations are frozen. URLs below are reference entry points. Do not claim novelty merely because a search found no exact match.

| ID | Reference | Read level | Reuse / required check |
|---|---|---|---|
| S01 | [AMReX documentation](https://amrex-codes.github.io/amrex/docs_html/Introduction.html) | extract | block AMR, particles, GPU and time subcycling; evaluate rather than rebuild |
| S02 | [GADGET-4 documentation: configuration](https://wwwmpa.mpa-garching.mpg.de/gadget4/04_config-options.html) | extract | hierarchical gravity; independent force/integration comparisons |
| S03 | [LAMMPS Kokkos](https://docs.lammps.org/latest/Speed_kokkos.html) | extract | CPU/GPU MD; reference potentials and matched precision |
| S04 | [NVIDIA compute capabilities](https://developer.nvidia.com/cuda/gpus) | extract | sm_86 target; verify actual installed driver |
| S05 | [Berger & Colella, Local adaptive mesh refinement for shock hydrodynamics](https://doi.org/10.1016/0021-9991(89)90035-1) | metadata | conservative AMR flux matching; read full method |
| S06 | [Barnes & Hut, hierarchical O(N log N) force algorithm](https://doi.org/10.1038/324446a0) | metadata | tree gravity, control error and complexity |
| S07 | [Anber & Donoghue, emergence of a universal limiting speed](https://doi.org/10.1103/PhysRevD.83.105027) | metadata | physically derived RG flow; reproduce equations and quantify slow convergence |
| S08 | [Zych & Brukner, quantum formulation of the Einstein equivalence principle](https://doi.org/10.1038/s41567-018-0197-6) | metadata | operator internal energy and composition |
| S09 | [Dicke, Mach's principle and invariance under transformation of units](https://doi.org/10.1103/PhysRev.125.2163) | metadata | distinguish conformal re-description from new observable |
| S10 | [Ambjorn, Jurkiewicz, Loll, spectral dimension of the universe](https://doi.org/10.1103/PhysRevLett.95.171301) | metadata | dimension diagnostic in a model, not measurement of universe |
| S11 | [Sornette, discrete scale invariance and complex dimensions](https://doi.org/10.1016/S0370-1573(97)00076-8) | metadata | log periodicity, null hypotheses |
| S12 | [Causal set theory review](https://arxiv.org/abs/1903.11544) | metadata | reconstruction limits and causal order/volume |
| S13 | [SME data tables](https://arxiv.org/abs/0801.0287) | metadata | verify relevant version and sector-specific constraints |
| S14 | [Grackle chemistry and cooling](https://grackle.readthedocs.io/) | reference pointer | chemical closures; inspect valid regimes |
| S15 | [MESA documentation](https://docs.mesastar.org/) | reference pointer | stellar benchmark, not galaxy-resolved interior simulation |
| S16 | [IllustrisTNG](https://www.tng-project.org/) | reference pointer | galaxy population and resolution limitations, not molecule truth |
| S17 | [HRCM pinned hypothesis](https://github.com/clickbytes/time-matters/blob/d5a13735bbb0a6959e480645c4eba931214e0908/HYPOTHESIS.md) | extract of repo hypothesis | D1-065, D1-077, D1-127, common-clock limitations |
| S18 | [BABE pinned hypothesis](https://github.com/clickbytes/BABE/blob/c7fbd185ea1dc4324cb06d5c03e0fba32f8f488a/HYPOTHESIS.md) | extract of repo hypothesis | 8D+F and effective-regime limits |

Required prior-art pass: heterogeneous multiscale method, equation-free computation, adaptive resolution MD, conservative AMR and multirate methods, effective field theory, causal reconstruction, Lorentz emergence, numerical relativity and statistical tests of fractality. Record exact search queries, reading extent, equations, units, competing methods and what remains unknown. Review dependency licenses and versions separately. Use already published negative results as controls, not evidence for alternative physics.
