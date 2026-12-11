# R00 — first workstation and reproducibility pilot (draft, not frozen)

Question: can a dimensioned CPU reference and optional CUDA kernel execute the same tiny, deterministic workload, with resource and numerical accounting? This is P00 only; no test of emergent gravity or fractality.

## Freeze before run
Record OS, actual CPU cores/RAM, GPU/VRAM, driver, CUDA toolkit and C++ compiler, CMake/Ninja versions; compiler flags, FP modes, input vector sizes, seed and output norms; commit manifest. Require CPU-only build when CUDA absent. Do not silently skip GPU and report pass. Use CPU serial reference implementation independent from GPU kernel.

## Work
1. Minimal CMake target with optional CUDA, tests and CLI device report. Probe free/total memory (host/device), sm_86 if present.
2. Seeded vector transform + reduction (small exact integer control, floating vectors). CPU reference and GPU results with fixed finite tolerances; measure wall time and transfers.
3. Sweep bounded allocation, transfer and reduction sizes; stop before cap. Warmup 5 and 20 measured runs proposed; choose exact sizes before run. Record failures and uncertainty.
4. Check deterministic config serialization, invalid unit rejection, unknown-vs-zero and time-scale independence in headless harness.
5. Write immutable report and next task for P01. No claim beyond tested hardware/configuration.

Proposed gates: CPU reference builds and passes, GPU correctness if available, explicit unsupported path otherwise, no cap violation, full manifest and raw logs. Independent reviewer checks outputs and hash. GPU access belongs to owner workstation; hosted CPU CI does not validate CUDA performance.

Commands will be established by the actual build implementation; currently only python tools/validate_graph.py is available. Suggested after implementation: cmake -S . -B build/cpu -G Ninja -DFRACTALS_ENABLE_CUDA=OFF; cmake --build build/cpu; ctest --test-dir build/cpu --output-on-failure. GPU analog uses ON and CMAKE_CUDA_ARCHITECTURES=86 if compatible. These are planned CLI contracts, not commands verified in this bootstrap.
