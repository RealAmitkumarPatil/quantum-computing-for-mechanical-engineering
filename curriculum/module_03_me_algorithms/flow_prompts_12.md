# Google Flow Video Prompts — Module 3, Lesson 4

> **GLOBAL CONCEPTUAL VISUALIZATION DISCLAIMER**  
> Every video prompt below produces a **Conceptual Visualization** intended solely to build geometric intuition at visual bottlenecks in `lesson_04_qlbm_cfd_overview.md`. These 6–10 second clips are **not** quantitative CFD solvers. See `web/lesson_12.html` for exact Carleman vs. RK4 ODE benchmarks.

---

## Clip 25: LBM Streaming Collision vs Carleman Linearization

- **Matching Lecture Tag (Section 1.1):**  
  `<!-- FLOW_VISUAL: LBM Streaming Collision vs Carleman Linearization | Duration: 8s | Conceptual visualization showing linear LBM neighbor streaming vs quadratic collision coupling collapsing into expanding Carleman tensor ladder blocks bounded by Reynolds number Re -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — LBM Nonlinearity vs. Carleman Tensor Ladder"*

### Google Flow Cinematic Prompt
> Clean isometric 3D scientific flowchart animation on a matte off-white engineering grid. Top track: glowing cobalt particles hop cleanly between neighboring square lattice cells along straight diagonal arrows (linear streaming), then swirl smoothly together into warm amber nonlinear collision vortices inside one cell. Bottom track: an expanding crystalline staircase of stacked block matrices (1 copy, 2 tensor copies, 3 tensor copies) unwinds that nonlinear swirl into flat linear steps, shrinking nicely when flow is calm. Studio vector aesthetic, 60fps smooth motion, zero distorted text.

### Matching Voiceover Narration Script (8 seconds, ~27 words)
> "Lattice Boltzmann streaming is cleanly linear, but particle collision squares velocities! Carleman linearization unfolds that nonlinearity into stacked tensor copies, provided flow stays gently laminar!"

### Exact Physics Note
- **What this clip captures:** Separation of linear D2Q9 streaming from quadratic BGK collision ($\propto u^2$), unfolded via tensor-product embedding $y = [f, f^{\otimes 2}, \dots, f^{\otimes K}]^T$.
- **Where the visual simplifies:** Illustrates tensor truncation qualitatively; real Carleman QPE/QLSA steps add dissipation & condition-number constraints.

---

## Clip 26: Laminar Cavity Vortex vs Carleman Tensor Dimension Growth

- **Matching Lecture Tag (Section 2):**  
  `<!-- FLOW_VISUAL: Laminar Cavity Vortex vs Carleman Tensor Dimension Growth | Duration: 9s | Conceptual visualization contrasting a smooth swirling 2D lid-driven cavity fluid eddy running cleanly on classical grids against a glowing Carleman tensor tower overflowing as classical O(N^K) dimension and truncation error grow -->`
- **Duration:** 9 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — High-Re CFD Limits & Classical GPU Advantage"*

### Google Flow Cinematic Prompt
> Clean split 3D scientific visualization on a pale slate studio background. Left panel: a crisp square 2D lid-driven cavity cross-section with a sliding top plate drives a silky luminous teal swirling vortex smoothly inside a classical parallel grid of blue compute tiles. Right panel: as vortex speed increases into chaotic turbulent curls, stacked purple Carleman tensor blocks multiply exponentially upward and spill red warning sparks cleanly out the top frame. Crisp technical CAD lighting, 60fps smooth animation, zero garbled text.

### Matching Voiceover Narration Script (9 seconds, ~27 words)
> "Raise Reynolds number toward turbulence, and Carleman error explodes exponentially! That is why classical GPUs still dominate Navier-Stokes CFD—and why engineering judgment matters most!"

### Exact Physics Note
- **What this clip captures:** Breakdown of finite-order Carleman linearization beyond stability threshold $R_c$ vs. mature parallel GPU LBM scalability.
- **Where the visual simplifies:** Stylized overflowing tower represents classical Carleman state dimension $O(N^K)$ and truncation error growth (whereas quantum address registers scale as $\approx K\log_2 N$ qubits, with real quantum costs driven by growing $K$, conditioning, solution decay $q$, state prep, and readout).
