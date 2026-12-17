# FRACTALS — Fractal Physics Engine

**Multiscale evolution of matter and geometry · C++ / CUDA · 8D+F · MIDDLE GROUND**

> Can a common, conservation-aware hierarchy of effective descriptions simulate matter from molecules to galaxies, and can measured cross-scale relations expose a deeper structure shared by matter and geometry?

**Status: bootstrap research specification, not a released engine, not a confirmed physical theory.** No solver, performance result, new law, or observational discovery is claimed. The initial hypothesis graph is a plan. The main branch is an initial documentation snapshot.

## Two independent tracks

- **ENGINE:** sparse adaptive representation, physical units, CPU reference and CUDA acceleration, asynchronous local timesteps, a real-scale interactive cockpit, verified interfaces between models.
- **RESEARCH:** test scaling, causal structure, universal coupling of internal energy to motion, equivalence of Objectivity and Relativity, and any relationship to SEED/FOUNDATION. Null results are successful research outcomes. Never force a fractal morphology or a common seed.

The initial target is one selected molecular cloud and a representative local molecular sample embedded in a galactic context. A galaxy is not resolved molecule by molecule; refinement reconstructs conditional ensembles, not the lost exact microscopic history.

```mermaid
flowchart TD
  S[Initial conditions and RNG seed] --> W[World state: typed 8D+F]
  W <--> R[Sparse hierarchy / refinement]
  R --> Q[Error and budget scheduler]
  Q --> C[CPU reference FP64]
  Q --> G[CUDA active tiles]
  C --> P[Effective physical solvers]
  G --> P
  P --> L[Conservation and uncertainty ledger]
  L --> W
  W --> V[HTML / WebGL cockpit]
  V -. request analysis or refinement .-> Q
  L --> T[TRUTH: independent observations]
  T --> F[FAFO: D6 hypothesis genealogy]
  F -. new model version / frozen experiment .-> P
```

## Read in this order

| Document | Purpose |
|---|---|
| [AGENTS.md](AGENTS.md) | Rules and reproducible agent workflow |
| [HYPOTHESIS.md](HYPOTHESIS.md) | Claims, competing models and falsifiers |
| [MASTER_SPEC.md](docs/MASTER_SPEC.md) | Scope, scientific requirements and architecture |
| [STATE_8D.md](docs/STATE_8D.md) | Eight typed domains and units |
| [SCALE_BRIDGES.md](docs/SCALE_BRIDGES.md) | Physics ladder, restriction/prolongation and closures |
| [ENGINE.md](docs/ENGINE.md) | C++/CUDA, addressing, memory, integration and scheduler |
| [TIME_GEOMETRY.md](docs/TIME_GEOMETRY.md) | Physical time, scale, phase and MIDDLE GROUND |
| [COCKPIT.md](docs/COCKPIT.md) | Real-scale 3D user interface and protocol |
| [RESEARCH_PROTOCOL.md](docs/RESEARCH_PROTOCOL.md) | Controls, falsification, statistical and evidence rules |
| [GRAPH_PLAN.md](docs/GRAPH_PLAN.md) | D6 mutable research graph |
| [graph.json](research/graph.json) | Machine-readable genealogy |
| [graph-plan.json](graph-plan.json) | Granular engineering assignments and dependencies |
| [MASTERPROMPT_GRAPH_PLAN.md](MASTERPROMPT_GRAPH_PLAN.md) | How agents claim, execute and review assignments |
| [ROADMAP.md](docs/ROADMAP.md) | Engineering acceptance gates P00–P12 |
| [BENCHMARKS.md](docs/BENCHMARKS.md) | CPU/GPU and physical correctness campaigns |
| [SUBMODULES.md](docs/SUBMODULES.md) | Exact pins and upstream responsibilities |
| [LITERATURE.md](docs/LITERATURE.md) | Reference ledger, reading status |
| [R00/PLAN.md](experiments/R00/PLAN.md) | First executable work package (draft, to freeze) |
| [STATUS.md](STATUS.md) | What exists and what remains |

## Target workstation

16 CPU cores, 128 GB host RAM, NVIDIA GeForce RTX 3070 Ti (8 GB nominal VRAM, compute capability 8.6). CPU-only fallback required. Capacity and throughput must be measured, not inferred from record size. Prefer Linux/WSL2 for the first scientific integration; Windows native remains a separate build target.

## Starting commands

```sh
git clone https://github.com/clickbytes/FRACTALS.git
cd FRACTALS
python tools/validate_graph.py
python graph_task.py --list-ready
# Claim one ready assignment and print its bounded task packet:
python graph_task.py --claim P00.01.1.spec
# Import only the modules needed by the current question:
git submodule update --init --depth 1 -- related/BABE related/MATTER
```

The engine build will be added in P00/P01. Do not initialize submodules recursively: related projects can reference each other. Do not alter another repository from this one.


## Cross-programme research checkpoint

[Material Time — current research handoff](docs/material-time.md): scoped findings, limitations, local next steps and upstream revision.
