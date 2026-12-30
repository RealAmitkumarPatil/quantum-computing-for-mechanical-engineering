# Google Flow Video Prompts — Module 3, Lesson 2

> **GLOBAL CONCEPTUAL VISUALIZATION DISCLAIMER**  
> Every video prompt below produces a **Conceptual Visualization** intended solely to build geometric intuition at visual bottlenecks in `lesson_02_vqe_minimum_potential_energy.md`. These 6–10 second clips are **not** quantitative solvers. See `projects/project_03_truss_fea_hhl_qaoa/` and `web/lesson_10.html` for exact Qiskit VQE energy traces.

---

## Clip 21: VQE Hybrid Rayleigh-Ritz Loop

- **Matching Lecture Tag (Section 1):**  
  `<!-- FLOW_VISUAL: VQE Hybrid Rayleigh-Ritz Loop | Duration: 8s | Conceptual visualization showing a glowing quantum circuit preparation knob feeding X-basis shot histograms to a classical optimizer computer that nudges rotation angle theta down an energy bowl to the minimum ground mode -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Hybrid VQE Feedback Loop (See Project 3 for Exact Trace)"*

### Google Flow Cinematic Prompt
> Clean isometric 3D engineering animation on a bright pale slate grid. Left side: a crisp crystal quantum circuit chip with a turning brass-and-cyan rotary dial fires tiny glowing measurement pulses into a smooth histogram gauge. Center: a clean translucent wire sends a scalar readout bubble up to a sleek metallic workstation icon on the right, which gently nudges the rotary dial step by step as a luminous dot slides smoothly down a smooth curved amber parabolic energy bowl right into the glowing bottom floor. Crisp studio CAD lighting, 60fps fluid motion, zero distorted text.

### Matching Voiceover Narration Script (8 seconds, ~26 words)
> "VQE acts like Rayleigh-Ritz! The noisy quantum chip tests a trial shape, and a classical optimizer gently turns the rotation knob straight down the energy bowl!"

### Exact Physics Note
- **What this clip captures:** Closed hybrid loop minimizing Rayleigh quotient $E(\theta) = \langle\psi(\theta)\vert \mathbf{K}\vert\psi(\theta)\rangle$ toward $\lambda_{\min} = 2$.
- **Where the visual simplifies:** Smooth parabolic path idealizes noisy finite-shot estimates across multiple Pauli measurement bases.

---

## Clip 22: Barren Plateau Flat Desert vs Guided Basin

- **Matching Lecture Tag (Section 2):**  
  `<!-- FLOW_VISUAL: Barren Plateau Flat Desert vs Guided Basin | Duration: 9s | Conceptual visualization contrasting a curved accessible valley on a small 2-knob landscape against a vast nearly dead-flat desert plateau at higher qubit count where shot-noise bumps drown out true slope -->`
- **Duration:** 9 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Barren Plateaus & Finite-Shot Limits"*

### Google Flow Cinematic Prompt
> Clean dual-panel 3D scientific terrain comparison on a matte off-white background. Left panel: a crisp curved blue canyon valley leads a glowing marble straight downward to a bright target well with clear slope arrows. Right panel: a vast endless pale gray completely flat desert landscape shimmers slightly with tiny random static ripples of measurement noise; a tiny marble wanders sideways aimlessly with zero discernible slope to follow. Clean technical 3D terrain render, crisp CAD aesthetic, zero distorted labels.

### Matching Voiceover Narration Script (9 seconds, ~26 words)
> "Deep unstructured quantum circuits hit barren plateaus! Slopes shrink exponentially with qubit count until random measurement shot noise drowns out every uphill and downhill direction!"

### Exact Physics Note
- **What this clip captures:** Gradient variance suppression $\text{Var}(\partial_\theta E) \sim O(2^{-n})$ on unstructured deep ansätze relative to finite-shot noise $O(1/\sqrt{N_{\text{shots}}})$.
- **Where the visual simplifies:** Visualizes high-dimensional $2^n$-state parameter concentration as a flat 2D desert plateau.
