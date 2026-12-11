# Research and validation protocol

## Separate claims
Engineering (runtime/error/memory), mathematical (derivation under assumptions), empirical (observations), and hypothesis (not validated) each have independent status. A simulated galaxy that looks realistic is not a scientific result. Never label the success of the validator as support for H1–H4.

## Experiment lifecycle
Read upstream sources, identify redundancy, record provenance and possible shared data; formulate question, hypotheses and falsifiers; fix model/domain/observables/precision/error norm/budget/seeds/split; commit frozen manifest; run reference independent of candidate; run candidate with raw logs; test convergence and error, compare controls, report failed and missing cases; independently review; assign status (supported within scope, refuted within scope, unresolved, known equivalence); record next mutation. No selective seed or post hoc thresholds. Exploratory analyses labeled exploratory; confirmation uses fresh data/splits.

## Physics gates
- U: dimensions, frame, normalization, conservation ownership.
- N: numerical convergence under dt/mesh refinement and cross-backend checks.
- B: independent physical benchmark and applicability.
- S: cross-scale closure and uncertainty, boundary flux, no loss claimed away.
- F: fair null and multiple-comparison correction.
- O: observational identifiability and independent calibration.
A failure blocks dependent scientific claims; engine may still be useful in other regimes.

## Fractal tests
Measure mass profile D_M = d ln M(r)/d ln r; correlation integral C(r) and slope D2; box count and q-moments only over declared finite scale ranges. Compare to smooth radial profiles, Poisson or inhomogeneous samples, clustered nonfractal controls, resolution-matched synthetic objects and known constructed fractals. Correct window, selection, finite-size, noise and resolution effects. Bootstrap independent structures, not correlated particles as IID. Log-periodic fits require preregistered frequency band, null distribution with search included and held-out replication; do not treat repeated morphology as common origin. Hausdorff-like mass dimension, spectral dimension from diffusion return probability, and topology are different observables; report definitions and range. BABE Q-0006 previously did not distinguish its tested correlation structure from a density-matched null; import that negative result, not a claim of fractality.

## Causality and relativity
Standard local dynamics is the null. Test actual characteristics, front response, no-signalling and dimensional invariants, not group-delay peaks. Composite matter and radiation are essential probes. Compare alternatives against independent sector-specific bounds; don't use a global universal numerical limit from one experiment. GR tests must respect boundary and gauge conditions. If a conformal change reproduces all observables classify representation equivalence, not new physics.

## Statistical and model selection
Whiten residuals with covariance, report effective rank and sensitivity to priors. Compare total description length including decoder, discrete charges, initial/boundary conditions and closure tables. Prefer matched-error runtime/cost and Pareto curves, not a hand-tuned composite score. Freeze holdout by independent source lineage. Log all evaluated hypotheses and adjustment attempts. Unidentifiable parameters remain unresolved. No untested extra particle to rescue failed gate.

## Manifest minimum
run_id, git_sha, question/node id, parent model hash, config hash, dependency pins, source hashes and licenses, hardware/driver/toolchain, seed/counter policy, dt/resolution, reference algorithm, tolerances, resource cap, expected direction/falsifier, split, commands, wall time, RSS, VRAM, transfers, output hashes, failures. Save immutable run files separately from generated plots.
