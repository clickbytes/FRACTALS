# Real-scale Universe Explorer — UI specification

The prior abstract fractal visualization is a mathematical demonstrator only. The new cockpit should always answer: what object/region, what extent, what resolution, what simulated time, which physics, and how certain?

## Layout
Header: run ID, status (reference/synthetic/speculative), coordinate simulation age, achieved and requested timescale, selected local proper-time estimate or N/A, FPS separate from steps/s, CPU/GPU/RAM.
Center: camera-relative 3D scene, physical ruler (m/nm/au/pc/ly), grid or particles, optional density and velocity overlay. Level breadcrumb galaxy -> cloud -> core -> local sample -> molecular ensemble; selected region lock and camera tracking. Zoom is logarithmic over 10^-9 to 10^21 m; scene explicitly switches representation and displays transition.
Left: hierarchy tree, lineage and region IDs, solver selection (not forced), field layer and units, raw vs reconstructed toggle.
Right: eight domain cards; show typed values, uncertainties, availability, closure validity, represented mass, particle/cell count, residuals and provenance. No meaningless 0–100 "matter score".
Bottom: pause/play, step, reset seed, timescale in physical units (fs/s through Myr/s when appropriate), timeline events, physical timestep, checkpoint selector, history plot, scale profile and tests.
Diagnostics: mass/energy/charge ledgers, boundary flux, error maps, resolution, VRAM, RSS, transfer/step/render timings, convergence and model comparisons.

## Interactions
Camera-only zoom cannot affect physics in a frozen run. User may explicitly request adaptive refinement; scheduler assesses error/budget, logs an event and preserves ownership. Label every stochastic sample "conditional reconstruction". Seed changes require new run ID. Pause does not interrupt a half-written state. UI may render at 60 FPS while solver advances separately. Never fabricate exact micro-history during zoom. A galaxy snapshot does not contain its molecules.

## Planned protocol
Local read-only snapshot API plus explicit command endpoint; bind localhost, validate schema and bounds, no arbitrary code execution. WebSocket or binary stream for decimated SoA positions/scalars with version, frame origin, scale, epoch, region id, solver id and provenance. JSON metadata and checksummed binary arrays. Sequence numbers and bounded queue; discard stale render packets, not simulation events. Offline recorded playback works without engine. Browser WebGL2; no required CDN for reproducibility; optional native Vulkan/OpenGL later. C++ computes physics. Export PNG, CSV/JSON diagnostics and HDF5 checkpoint references.

## UI gates
Readability at galaxy and nm scales; ruler accurate after zoom/recenter; user can distinguish camera zoom and resolution; 1x vs 100x presentation same physical trajectory at equal simulated t; no change in run hash from camera-only replay; sample vs measured status always visible; FPS decoupled from solver; selected region lock follows split/merge through lineage. Demonstration data marked synthetic. Record screenshots and interaction test results.
