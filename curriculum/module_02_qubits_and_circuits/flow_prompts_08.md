# Google Flow Video Prompts — Module 2, Lesson 4

> **GLOBAL CONCEPTUAL VISUALIZATION DISCLAIMER**  
> Every video prompt below produces a **Conceptual Visualization** intended solely to build geometric intuition at visual bottlenecks in `lesson_04_quantum_walks_and_diffusion.md`. These 6–10 second clips are **not** quantitative PDE or quantum solvers. Use `projects/project_02_quantum_walk_heat_diffusion/` and `web/lesson_08.html` for exact numerical comparisons.

---

## Clip 17: Classical Heat Diffusion vs Quantum Galton Walk

- **Matching Lecture Tag (Section 1.2):**  
  `<!-- FLOW_VISUAL: Classical Heat Diffusion vs Quantum Galton Walk | Duration: 8s | Conceptual visualization contrasting a classical bell-shaped thermal pulse spreading slowly as sqrt(t) against a coherent quantum Galton wave shooting twin ballistic interference peaks outward as t -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Diffusive vs. Ballistic Spreading (See Project 2 for Exact Profiles)"*

### Google Flow Cinematic Prompt
> Clean side-by-side 3D scientific comparison on a bright off-white engineering grid. Left panel: a sharp hot amber thermal spike at the center of a 1D metal bar smoothly flattens into a calm central Gaussian bell curve spreading slowly outward (proportional to square root of time). Right panel: a coherent glowing cobalt-and-teal quantum wave splits through a crystalline pegboard, canceling in the middle and shooting two crisp luminous twin interference peaks rapidly outward toward the left and right edges (proportional to time). Clean technical vector style, 60fps fluid motion, zero distorted text.

### Matching Voiceover Narration Script (8 seconds, ~26 words)
> "Heat pulses spread lazily into a center bell curve like root-t! Coherent quantum walks cancel the middle and race twin interference peaks outward linearly with time!"

### Exact Physics Note
- **What this clip captures:** $\sigma_{\text{heat}}(t) = \sqrt{2rt} \propto t^{0.5}$ vs. Hadamard walk $\sigma_{\text{QW}}(t) \propto t^{1.0}$ from constructive/destructive interference.
- **Where the visual simplifies:** Pegboard schematic builds intuition; exact discrete distributions come from Project 2's unitary coin-shift solver.

---

## Clip 18: Decoherence Collapsing Ballistic Walk to Diffusive Spreading

- **Matching Lecture Tag (Section 2):**  
  `<!-- FLOW_VISUAL: Decoherence Collapsing Ballistic Walk to Diffusive Spreading | Duration: 9s | Conceptual visualization showing phase-scrambling noise erasing twin ballistic quantum walk horns and collapsing the spatial profile directly back into a smooth central Gaussian bell curve -->`
- **Duration:** 9 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Phase Decoherence Impact on Quantum Walks"*

### Google Flow Cinematic Prompt
> Clean minimalist 3D scientific transition on a matte pale slate studio canvas. Seconds 0 to 4: a glowing cobalt twin-horned quantum walk distribution moves sharply outward across a 1D numbered lattice axis. At second 4, subtle warm amber static sparkles of phase noise wash softly through the wave; over seconds 4 to 9, the sharp twin outer horns melt smoothly inward while the empty center fills back up, transforming seamlessly into an ordinary amber classical Gaussian bell curve. Crisp CAD scientific style, gentle depth of field, zero garbled labels.

### Matching Voiceover Narration Script (9 seconds, ~26 words)
> "Add phase noise along the lattice, and watch those crisp interference horns vanish! Without coherence, a quantum walk collapses right back into ordinary classical diffusion!"

### Exact Physics Note
- **What this clip captures:** Phase decoherence suppresses off-diagonal interference terms, lowering scaling from ballistic $t^1$ back to diffusive $t^{0.5}$.
- **Where the visual simplifies:** Sparkles illustrate stochastic $T_2$ dephasing qualitatively; quantitative mixed-state walks evolve via Kraus channels.
