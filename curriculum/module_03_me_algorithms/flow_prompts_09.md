# Google Flow Video Prompts — Module 3, Lesson 1

> **GLOBAL CONCEPTUAL VISUALIZATION DISCLAIMER**  
> Every video prompt below produces a **Conceptual Visualization** intended solely to build geometric intuition at visual bottlenecks in `lesson_01_hhl_linear_systems.md`. These 6–10 second clips are **not** quantitative quantum solvers. See `projects/project_03_truss_fea_hhl_qaoa/` and `web/lesson_09.html` for exact Qiskit HHL truss verification.

---

## Clip 19: HHL Three-Stage Eigenvalue Inversion

- **Matching Lecture Tag (Section 1.1):**  
  `<!-- FLOW_VISUAL: HHL Three-Stage Eigenvalue Inversion | Duration: 8s | Conceptual visualization illustrating QPE frequency tagging, controlled ancilla rotation scaling amplitudes by C/lambda_j, and post-selection isolating the inverted state |u> -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — HHL Circuit Flow (See Project 3 for Exact Qiskit Circuit)"*

### Google Flow Cinematic Prompt
> Clean studio minimalist 3D scientific flowchart animation on a bright pale slate grid. Left-to-right three glowing stages transform two modal bars of equal initial height: Stage 1 (QPE crystal prism) separates low-frequency blue mode and high-frequency teal mode; Stage 2 (rotary ancilla dial) tilts and scales amplitudes inversely by stiffness—tall low-stiffness mode stays dominant (90 percent glow) while stiff mode shrinks (10 percent glow); Stage 3 (post-selection filter gate) lets only the aligned amber ancilla-one beam pass into the clean inverted solution state at right. Sharp CAD vector lighting, 60fps fluid animation, zero distorted text.

### Matching Voiceover Narration Script (8 seconds, ~27 words)
> "HHL splits load into stiffness modes, tags eigenvalues in phase clocks, scales each weight by one over lambda, and post-selects to leave the inverted solution!"

### Exact Physics Note
- **What this clip captures:** Three HHL steps ($\vert f\rangle \xrightarrow{\text{QPE}} \sum \beta_j\vert v_j\rangle\vert\lambda_j\rangle \xrightarrow{\text{RY}} \sum \beta_j\frac{C}{\lambda_j}\vert v_j\rangle\vert 1\rangle \to \vert u\rangle$) converting $50/50$ load into $90/10$ displacement amplitudes on Project 3's truss.
- **Where the visual simplifies:** Hides multi-qubit controlled Hamiltonian simulation $e^{i\mathbf{K}t}$ Trotter steps required in real circuits.

---

## Clip 20: HHL Microscopic Straw Readout and Condition Number Caveats

- **Matching Lecture Tag (Section 2.1):**  
  `<!-- FLOW_VISUAL: HHL Microscopic Straw Readout and Condition Number Caveats | Duration: 9s | Conceptual visualization depicting an entire volumetric displacement field compressed inside quantum amplitudes while a narrow single-scalar straw extracts only one global expectation readout, bounded by high condition number kappa -->`
- **Duration:** 9 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Readout Bottleneck & Mesh Condition Limits"*

### Google Flow Cinematic Prompt
> Clean split 3D engineering metaphor animation on a matte off-white drafting background. Left panel: a glowing translucent reservoir sphere holds an intricate vibrating 3D truss displacement wave inside; instead of pouring the full 3D mesh out, a single needle-thin glass sampling straw dips into the sphere and draws up just one glowing scalar droplet gauge reading, illustrating why full nodal vectors cannot exit at exponential speed. Right panel: a red narrow funnel labeled only symbolically by a stretched skinny hourglass constricts flow sharply as condition ratio tightens. Clean scientific vector aesthetic, zero garbled text.

### Matching Voiceover Narration Script (9 seconds, ~27 words)
> "Beware the microscopic straw! HHL hides displacements inside amplitudes—reading every node kills the speedup, while stiff meshes choke success as condition number kappa grows!"

### Exact Physics Note
- **What this clip captures:** End-to-end caveats (full-field readout destroys $O(\log N)$ advantage; $P_{\text{succ}}$ drops as $O(1/\kappa^2)$; QRAM required for generic $\mathbf{f}$).
- **Where the visual simplifies:** Metaphorical reservoir illustrates quantum amplitude encoding $|u\rangle \in \mathbb{C}^N$ qualitatively.
