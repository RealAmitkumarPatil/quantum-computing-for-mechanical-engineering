# Google Flow Video Prompts — Module 1, Lesson 1

> **GLOBAL CONCEPTUAL VISUALIZATION DISCLAIMER**  
> Every video prompt below produces a **Conceptual Visualization** intended solely to build geometric intuition at visual bottlenecks in `lesson_01_states_and_hilbert_space.md`. These 6–10 second clips are **not** quantitative physics simulations. For exact numerical solutions, conservation-law checks, and Qiskit circuit verification, use `projects/project_01_coupled_oscillator_vs_qubit/`.

---

## Clip 1: 3D Principal Stress Eigenvectors to Bra-Ket Projection

- **Matching Lecture Tag (Section 3.1):**  
  `<!-- FLOW_VISUAL: 3D Principal Stress Eigenvectors to Bra-Ket Projection | Duration: 8s | Conceptual visualization comparing Cauchy stress spectral decomposition (sum sigma_j n_j n_j^T) to Hilbert-space outer-product projectors (|n_j><n_j|); unlike deterministic stress tractions, quantum measurement collapses probabilistically by Born's rule -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Geometric Intuition Only (Not a Quantitative FEA or Quantum Solver)"*

### Google Flow Cinematic Prompt
> Studio-lit minimalist 3D engineering visualization against a clean pale slate background. A translucent machined steel stress cube sits at center frame with shear and normal traction arrows on its faces. Over seconds 0 to 4, the cube rotates smoothly into its principal orientation where shear arrows vanish, leaving three crisp, mutually perpendicular principal axis arrows in teal, steel blue, and amber projecting cleanly outward. Over seconds 4 to 8, the solid cube fades into a wireframe coordinate triad as a single glowing slate-violet state vector casts crisp perpendicular shadow lines onto each of the three orthogonal axes, illuminating their projected lengths like a textbook spectral decomposition diagram. Smooth orbital camera arc, sharp technical illustration style, no distorted text labels.

### Matching Voiceover Narration Script (8 seconds, ~26 words)
> "Watch what happens as this steel cube spins! All that messy sideways shear just melts away, leaving three crisp perpendicular axes—the exact visual secret behind quantum states!"

### Exact Physics Note
- **What this clip captures:** The spectral theorem $\boldsymbol{\sigma} = \sum_{j=1}^3 \sigma_j \mathbf{n}_j\mathbf{n}_j^T$ mirrored by Dirac outer-product projectors $\hat{A} = \sum_j a_j |a_j\rangle\langle a_j|$ and expectation value $\mathbf{v}^T\boldsymbol{\sigma}\mathbf{v} = \sum_j \sigma_j (\mathbf{n}_j^T \mathbf{v})^2$.
- **Where the visual simplifies:** Stress eigenvectors live in real 3D space $\mathbb{R}^3$ and yield deterministic tractions, whereas quantum states live in complex $\mathbb{C}^d$ and project probabilistically ($P_j = |\langle a_j | \psi \rangle|^2$) with state collapse upon measurement.

---

## Clip 2: Coupled 2-DOF Modal Superposition to Qubit State Space

- **Matching Lecture Tag (Section 4.1):**  
  `<!-- FLOW_VISUAL: Coupled 2-DOF Modal Superposition to Qubit State Space | Duration: 8s | Conceptual visualization linking real symmetric/antisymmetric vibration modes (phi_1, phi_2) to orthonormal basis states (|+>, |->); exact dynamics require solving M*x_ddot + K*x = 0 and U(t) = exp(-i*H*t) -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Illustrative Analogy (See Project 1 for Exact NumPy/Qiskit Simulation)"*

### Google Flow Cinematic Prompt
> Clean, minimalist technical engineering animation on a matte off-white studio drafting grid with subtle soft directional lighting. In the first 4 seconds, two sleek brushed-aluminum cubic masses connected to rigid walls by precision helical springs and linked by a thin central coupling spring oscillate smoothly: a split ghosted overlay highlights the in-phase symmetric mode (soft cobalt blue arrows moving together) and out-of-phase antisymmetric mode (warm amber arrows moving oppositely) combining so energy transfers cleanly from the left mass to the right mass. Between seconds 4 and 8, a smooth orthographic camera push seamlessly dissolves the two mechanical modes into two glowing orthogonal basis axes inside a translucent 2D vector plane, with a crisp rotating state arrow sweeping smoothly from vertical to horizontal. Precision CAD aesthetic, zero cluttered text, 60fps fluid motion, gentle depth of field.

### Matching Voiceover Narration Script (8 seconds, ~26 words)
> "Look at these two springy blocks! Their dance is just two simple patterns—moving together, and moving apart—which morph right into a qubit's two perpendicular directions!"

### Exact Physics Note
- **What this clip captures:** The algebraic equivalence between the mass-orthonormal modes $\boldsymbol{\phi}_1 = \frac{1}{\sqrt{2}}[1,1]^T$, $\boldsymbol{\phi}_2 = \frac{1}{\sqrt{2}}[1,-1]^T$ and the Hadamard basis $|+\rangle, |-\rangle$, and the resulting periodic energy/amplitude exchange.
- **Where the visual simplifies:** Real 2-DOF dynamics are second-order real ODEs ($\mathbf{M}\ddot{\mathbf{x}} + \mathbf{K}\mathbf{x} = \mathbf{0}$) with a fast carrier oscillation inside the beat envelope, whereas 1-qubit Rabi oscillation obeys a first-order complex Schrödinger equation $i\hbar\frac{d}{dt}|\psi\rangle = H|\psi\rangle$ and collapses probabilistically upon measurement.

---

## Clip 3: Relative Complex Phase Interference in Rotated Bases

- **Matching Lecture Tag (Section 4.3):**  
  `<!-- FLOW_VISUAL: Relative Complex Phase Interference in Rotated Bases | Duration: 9s | Conceptual visualization illustrating why two states with identical computational-basis magnitudes (|3/5|, |4/5|) yield different Hadamard-basis probabilities (0.50 vs 0.98) due to relative phase phi = pi/2 vs 0 -->`
- **Duration:** 9 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Complex Phase Intuition (See Lesson 1 Example 3 for Exact Amplitudes)"*

### Google Flow Cinematic Prompt
> Clean side-by-side split-screen scientific motion graphic on a bright technical white canvas with delicate grid lines. On both left and right panels, two glowing circular phase dials sit next to vertical bar gauges of identical heights (36 percent and 64 percent in cool navy and cyan). In the left panel, both phase dials point in the same horizontal direction (zero phase difference); when two wave-like ribbons merge into a diagonal detector beam between seconds 3 and 9, they add brightly into a tall luminous peak on the upper output gauge (nearly full) and almost vanish on the lower gauge. In the right panel, the second phase dial is rotated ninety degrees upward; when its ribbons merge into the same diagonal detector, they split symmetrically into two equal medium-height output bars. Crisp flat-3D scientific aesthetic, synchronized camera glide, zero gibberish text.

### Matching Voiceover Narration Script (9 seconds, ~26 words)
> "Crazy, right? Both sides start at thirty-six and sixty-four percent! Yet spinning one tiny phase dial ninety degrees turns a huge peak into an even fifty-fifty split!"

### Exact Physics Note
- **What this clip captures:** The exact contrast in Lesson 1 Worked Example 3 between $|\phi\rangle = \frac{3}{5}|0\rangle + \frac{4}{5}|1\rangle$ ($P(+) = 0.98, P(-) = 0.02$) and $|\psi\rangle = \frac{3}{5}|0\rangle + \frac{4i}{5}|1\rangle$ ($P(+) = 0.50, P(-) = 0.50$), despite identical computational probabilities $P(0) = 0.36$ and $P(1) = 0.64$.
- **Where the visual simplifies:** Phase dials depict complex amplitude arguments $\arg(\alpha), \arg(\beta)$ schematically as 2D clocks; exact interference follows linear addition of complex amplitudes before squaring via Born's rule.
