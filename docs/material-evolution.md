# What history survives a change of scale?

**Research proposal · 16 December 2026.** This note records a question and proposed checks. It does not change the active hypothesis, register an experiment, advance a milestone or certify a result. H1–H8 and R01–R15 below are local discussion labels. Existing project IDs retain their meanings.

Can coarse state predict the next resolved state without retaining every microscopic history? Treat hierarchy depth as representation metadata. No extra physical dimension is assumed.

## Model and inputs

Track material identity and local proper duration separately from grid time. Compare an average exposure, an ordered record and a weighted memory m. For dx/du = k − x with constant k over step h, m_next = exp(−h)m + (1 − exp(−h))k. With m₀=x₀ this suffices for the scalar example.

## Proposed checks

Coarsen [1,3] and [3,1] into the same mean. Each lasts two units. The exact final-state gap is 2(1−exp(−1))². Preserve the weighted memory and verify recovery. Split an interval at constant k to check composition. Repeat with nonlinear response to expose insufficient summaries.

## Decision and handoff

Compare observable error, memory, throughput, conserved quantities where applicable and refinement convergence. Establish a CPU reference before CUDA batching. A failure of coarse closure indicates information loss until stronger evidence exists.

Record the source revision, units, initial conditions, uncertainty, control outcomes and unresolved alternatives with any future run. Keep synthetic examples separate from measurements.

[Full derivation, H1–H8 and R01–R15](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/b6afc6585b7673bc3b98d76ac459cf52f4e7e346/docs/material-evolution.md) · [Integration review](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/15).
