# Engineering roadmap (all planned)

The stages are dependency gates, not dates. Engineering progress = completed acceptance gates / fixed gates, with partial work reported separately; scientific progress = resolved questions, not "percentage of truth". Rebaseline explicitly, never retrospectively change denominator.

| Phase | Depends | Deliverable / exit gate |
|---|---|---|
| P00 | none | workstation probe, CPU-only CMake, optional CUDA smoke, frozen B00 report |
| P01 | P00 | typed SI units, region/frame/time IDs, deterministic seed, versioned schema, tests |
| P02 | P01 | CPU two-body and small direct N-body, reference convergence, CUDA matched-error differential |
| P03 | P02 | sparse hierarchy, tree/PM choice from measured cost, 10^6 target with memory report |
| P04 | P01,P03 | conservative split/merge, ownership, boundary flux, independent local time bins, restart tests |
| P05 | P04 | first finite-volume hydro reference, error-driven refinement, AMReX decision |
| P06 | P05 | reaction box and H/H2 cooling/chemistry closure; independent benchmark |
| P07 | P01,P06 | local molecular sample and validated rate transfer; LAMMPS comparison |
| P08 | P03,P06,P07 | galaxy-cloud representative sample, weighted tracer lineage, no exact reconstruction claim |
| P09 | P01,P04 | real-scale UI, camera lock, physical rulers, simulation/proper time, recorded playback |
| P10 | P08,P09 | measured fractal diagnostics against matched controls, uncertainty reports |
| P11 | P10 | phase/cone/geometry research plug-ins, TRUTH causal/clock validation |
| P12 | P11 | frozen D6 pilot, independent replication, release only scoped verified capabilities |

P09 may proceed in parallel once its data contracts stabilize. P11–P12 may yield only negative findings; that is a valid outcome. No production guarantee on 3070 Ti. Core engine usable without speculative modules. Migrate research-boilerplate tools in a separate tooling iteration and verify them before claiming compatibility.

## Release checklist
Pinned deps; CPU reference and GPU tests; replayable scenario; data licenses; run manifest; numerical and empirical status separate; known limitations and unsupported domains; no misleading claims. First public runnable build after P00/P01, first physically validated scenario only after its own gates.
