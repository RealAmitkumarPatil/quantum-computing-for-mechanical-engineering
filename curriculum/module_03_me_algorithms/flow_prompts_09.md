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
> Clean studio minimalist 3D scientific flowchart animation on a bright pale slate grid. Left-to-right three glowing stages transform two modal bars of equal initial height: Stage 1 (QPE crystal prism) separates low-frequency blue mode and high-frequency teal mode; Stage 2 (rotary ancilla dial) tilts and scales the ancilla-one amplitudes inversely by stiffness into a 2-to-1 amplitude ratio (0.5 vs. 0.125 raw probability weights) while diverting the leftover stiff-mode component into a dim ancilla-zero side beam; Stage 3 (post-selection filter gate) keeps only the aligned amber ancilla-one beam and renormalizes it into the clean inverted solution state (80 percent soft-mode weight glow, 20 percent stiff-mode weight glow) at right. Sharp CAD vector lighting, 60fps fluid animation, zero distorted text.

### Matching Voiceover Narration Script (8 seconds, ~27 words)
> "HHL splits load into stiffness modes, tags eigenvalues in phase clocks, scales each weight by one over lambda, and post-selects to leave the inverted solution!"

### Exact Physics Note
- **What this clip captures:** Three HHL steps ($\vert f\rangle \xrightarrow{\text{QPE}} \sum \beta_j\vert v_j\rangle\vert\lambda_j\rangle \xrightarrow{\text{RY}} \sum \beta_j\frac{C}{\lambda_j}\vert v_j\rangle\vert 1\rangle \to \vert u\rangle$) transforming the $50\%/50\%$ load modal weights (equal $1/\sqrt{2}$ amplitudes in $\{\vert +\rangle, \vert -\rangle\}$) into $80\%/20\%$ displacement modal weights ($2{:}1$ amplitude ratio: $2/\sqrt{5}$ vs. $1/\sqrt{5}$ in the $\{\vert +\rangle, \vert -\rangle\}$ eigenbasis) on Project 3's truss. Note that $90\%/10\%$ applies only to the nodal Born probabilities $P(0), P(1)$ in the $\{\vert 0\rangle, \vert 1\rangle\}$ computational basis (nodal amplitudes $3/\sqrt{10}$ and $1/\sqrt{10}$), not to modal weights or amplitudes.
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
- **What this clip captures:** End-to-end caveats (full-field readout destroys $O(\log N)$ advantage; worst-case $P_{\text{succ}}$ drops as $O(1/\kappa^2)$; QRAM required for generic $\mathbf{f}$).
- **Where the visual simplifies:** Metaphorical reservoir illustrates quantum amplitude encoding $|u\rangle \in \mathbb{C}^N$ qualitatively.
