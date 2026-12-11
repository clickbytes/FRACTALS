# C++ / CUDA architecture and execution contract

## Stack and initial support
C++20, CMake + Ninja, CPU-only required; CUDA toolchain selected and pinned after P00 checks compiler/driver compatibility. RTX 3070 Ti targets sm_86, verify with deviceQuery or equivalent. Use OpenMP or a bounded task pool, SIMD when measured, CUB/Thrust for scans/sorts/reductions, HDF5 for checkpoints with checksums, JSON for manifests. AMReX is a candidate for grid AMR, not an obligatory duplicate in-house implementation. Independent GADGET-4 and LAMMPS reference runs can be file/process adapters. Python for analysis and plots only. Start single workstation, no MPI requirement until profiling warrants it.

Proposed layout (not existing implementation):
```
include/fractals/{core,units,world,models,bridges,scheduler,io}
src/{core,cpu,cuda,models,bridges,io,server}
tests/{unit,reference,conservation,convergence,metamorphic}
benchmarks/{hardware,gravity,hydro,md,bridges}
scenarios/{two_body,jeans_cloud,galaxy_cloud_sample}
ui/{index.html,app.js,shaders}
research/{graph.json,mutations,runs}
```

## Memory and performance
128 GB host and 8 GB nominal device are capacity constraints. Reserve roughly 16 GiB host for OS/other processes; query actual capacity at startup. Working host target: 64 GiB state, 32 GiB cold/detail cache, 16 GiB buffers; dynamically reduce based on measured available memory. GPU proposed cap min(6 GiB, 75% of free bytes at startup); account allocator overhead, scratch, rendering and driver use. Never allocate a full 128 GB array. Hot data SoA/AoSoA; FP32 relative positions only if matched-error tests allow, FP64 reductions, accumulators and coordinates where necessary. CPU FP64 oracle, compensated reductions for diagnostics; GPU FP64 may be slow on consumer Ampere. Keep tiles resident, pinned host staging limited, async H2D/D2H streams with events, avoid managed-memory page thrash. Batch small jobs; CPU for irregular tiny tasks. Measure bandwidth and wall time, not theoretical TFLOPS.

Record size estimate: one million x 128 B = 128 MB payload; ten million x 128 B x 3 = 3.84 GB with hypothetical overhead. Actual neighbor lists, mesh, checkpoint, duplication and force buffers can dominate. Report peak RSS, VRAM and transfer separately; memory capacity does not imply affordable interactions. No O(N^2) at a million in production.

## Coordinates
Use per-tile origin in double + local coordinates in scaled units, not a global float world. At 10^21 m a double ulp is about 1.3e5 m; it cannot represent nm offsets directly. Maintain hierarchical frames and integer IDs. Store timestamps by epoch + local offset; avoid adding femtoseconds to a gigayear double. Tick bins are local and synchronized on explicit events, not a single 64-bit femtosecond counter for cosmic age.

## Scheduler
1. At synchronization barrier, compute error indicators independent of camera (gradient, residual, Jeans resolution, requested observable).
2. Select refine/coarsen by estimated error reduction per measured cost, hysteresis, neighbor constraints and memory cap. If requested accuracy is infeasible, mark it unmet.
3. Build task DAG: halo/neighbor -> force/flux -> integrate -> chemistry/source -> sync/correct -> diagnostics. Each task declares region generation, read/write set, model and interval. Avoid concurrent ownership conflicts. Keep rollback state.
4. Assign to CPU/GPU using measured cost including transfers; use CUDA streams only with dependency events. No observer/UI dependence in standard mode.
5. Validate balances, reject invalid step; reduce timestep or rollback. A failed run is archived, not silently repaired.
6. Publish immutable decimated render snapshot; checkpoint only at consistent barriers, or record in-flight state if supported.

Use leapfrog/kick-drift-kick for conservative gravity baseline (fixed-step test first), positivity-preserving finite-volume hydro with CFL, implicit or subcycled stiff chemistry, velocity Verlet for suitable MD. Different integrators require explicit coupling. AMR subcycling dt_l=dt0/2^k is a convenience, not physical time dilation. Compare matched-error direct reference, tree opening-angle and PM convergence. Benchmark fast math, FMA, precision and compiler flags independently. Exclude unsafe speed modes from scientific defaults.

## Interface contracts (planned)
Model::capabilities, Model::estimate_dt, Model::advance, Model::boundary_flux, Model::observe, Bridge::restrict, Bridge::prolong, Bridge::validate. Inputs immutable or exclusive, outputs carry diagnostics, validity, uncertainty and provenance. Use bounded queues, generation-checked IDs, cancellation at barriers. Backend failure -> explicit CPU fallback only if numerically compatible; otherwise stop. Log unsupported capabilities.

## Checkpoints
Store model/schema versions, configuration hash, data checksums, seed/counters, active ownership, fields, time bins, event history and closure cache keys. Atomic temp + rename and checksum. Restart test must match reference within deterministic or statistical criterion. I/O and render cost included in full-run benchmark.
