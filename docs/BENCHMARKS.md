# Benchmark campaign — proposed

All values below are proposed targets to freeze after pilot; no measurements yet. Baseline CPU serial FP64 and 16-core parallel, then GPU. Record hardware actual cores, OS, compiler/flags, driver/runtime, clocks and free memory, thermal state, PCIe link. Warm up before timing; report median and p95 plus repetitions and variability. Include setup, transfers, checkpoint and visualization separately and end-to-end. Use matched-error comparisons; no speedup claims based on kernel-only timing.

| ID | Case | Sweep | Acceptance to preregister |
|---|---|---|---|
| B00 | allocation, H2D/D2H, memcpy, reduction, sort | 1 MiB–safe budget; varied tiles | finite results, measured bandwidth, no OOM |
| B01 | two-body orbit | dt/2, dt/4; CPU vs GPU | trajectory and energy converge; momentum conserved |
| B02 | softened many-body gravity | 10^3,10^4,10^5,10^6 only if safe | compare direct oracle on small subset; force error vs tree angle |
| B03 | hydro shock / smooth advection | 3 meshes, CFL sweeps | positivity, known solution convergence, flux ledger |
| B04 | refinement roundtrip | synthetic partition, random states, open boundary | no double count; conservation within frozen FP error bound |
| B05 | stiff reaction box | density/temp grid within model range | independent reference, nonnegative species, energy accounting |
| B06 | molecular sampling | small to moderate ensembles | energy/distribution vs LAMMPS or validated reference |
| B07 | galaxy-cloud bridge | synthetic nested scenario | error/cost vs uncoupled and uniform-resolution feasible reference |
| B08 | SR phase/proper time | v/c in [0,.999], finite gaps | analytic clocks; null for photon rest-clock |
| B09 | fractal controls | known fractal, Poisson, radial null | estimator bias, resolution and confidence |
| B10 | restart, replay, UI | checkpoint, camera, timescale | consistent physics at same t; no hidden UI changes |
| B11 | resource stress | adaptively increase N and region count | bounded RSS/VRAM, explicit refusal when cap reached |

First target is 10^6 weighted elements for a **specified** gravity or simple grid test, not a guarantee of full multi-physics performance. Target sizes are not quotas. Report particle-steps/s, cells/s, solver residual, balance drift normalized by appropriate nonzero scale, cache hit, scheduling overhead, IO and error-vs-cost curves. Use independent GPU correctness checks and sanitized CPU tests; repeat on owner hardware. Numerical tolerances are problem-specific; e.g. closed manufactured mass transfer target relative residual ≤1e-10 in FP64, no generic tolerance for long-term chaotic trajectories. Distinguish reproducibility bitwise vs within numerical/statistical tolerance.

### Related external research intake (2026-12-15)

[Middle Ground / Pressure research note](static-scalar-hierarchy.md): exploratory external evidence, constraints, negative results and proposed follow-up; no new native claim or completed gate.
