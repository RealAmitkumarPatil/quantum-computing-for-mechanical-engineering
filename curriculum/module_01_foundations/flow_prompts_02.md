# Google Flow Video Prompts — Module 1, Lesson 2

> **GLOBAL CONCEPTUAL VISUALIZATION DISCLAIMER**  
> Every video prompt below produces a **Conceptual Visualization** intended solely to build geometric intuition at visual bottlenecks in `lesson_02_hermitian_operators_and_observables.md`. These 6–10 second clips are **not** quantitative physics or FEA simulations. For exact matrix/circuit calculations and conservation checks, inspect the verification plots and interactive Qiskit lab in `web/lesson_02.html`.

---

## Clip 4: Hermitian Adjoint Mirror-Flip and Real Eigenvalue Spectrum

- **Matching Lecture Tag (Section 1.2):**  
  `<!-- FLOW_VISUAL: Hermitian Adjoint Mirror-Flip and Real Eigenvalue Spectrum | Duration: 8s | Conceptual visualization showing mirror-and-conjugate symmetry A = A^dagger collapsing complex off-diagonal phase twists so all eigenvalues sit strictly on the real measurement axis, paralleling symmetric stiffness and stress matrices -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Geometric Intuition Only (Not a Quantitative FEA or Quantum Solver)"*

### Google Flow Cinematic Prompt
> Clean studio-lit minimalist 3D scientific animation on a bright matte pale slate background. On a crisp glass grid plate, a glowing 2x2 matrix structure displays two off-diagonal glowing phase arrows pointing asymmetrically. Between seconds 0 and 4, a crisp mirror plane slices diagonally across the matrix while the upper-right and lower-left complex arrows reflect and conjugate-flip into exact opposite-phase balance, snapping the two floating eigenvalue dots from off-axis complex positions cleanly down onto a horizontal teal real-number ruler with notches at +1 and -1. Between seconds 4 and 8, perpendicular gold and blue principal axis beams lock cleanly outward at 90 degrees, echoing a symmetric stress tensor. Sharp technical CAD aesthetic, zero distorted text labels, fluid 60fps camera glide.

### Matching Voiceover Narration Script (8 seconds, ~27 words)
> "Mirror across the diagonal and flip plus-i to minus-i! When both sides balance out, every reading snaps cleanly onto the real axis—zero imaginary meters needed!"

### Exact Physics Note
- **What this clip captures:** The Hermitian self-adjoint symmetry $A = A^\dagger$ forcing diagonal entries real and constraining eigenvalues $a_j \in \mathbb{R}$ with orthogonal eigenvectors $\langle a_j \vert a_k \rangle = \delta_{jk}$.
- **Where the visual simplifies:** Complex matrices live in $\mathbb{C}^{d \times d}$ rather than physical 3D glass tiles; exact diagonalization is computed numerically by linear algebra / eigensolvers.

---

## Clip 5: Expectation Value Sandwich vs. Single-Shot Collapse

- **Matching Lecture Tag (Section 3.2):**  
  `<!-- FLOW_VISUAL: Expectation Value Sandwich vs Single-Shot Collapse | Duration: 8s | Conceptual visualization contrasting deterministic continuum normal traction sigma_nn = n^T sigma n against repeated binary Pauli shots collapsing to +1 or -1 whose sample mean converges to <Z> = -0.28 -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Illustrative Statistics Analogy (See Lesson 1.2 Lab for Exact Qiskit Shots)"*

### Google Flow Cinematic Prompt
> Clean split-screen scientific motion graphic on a crisp white technical drafting background. Left panel: a translucent steel plate block with an angled cross-section plane smoothly outputs a single steady blue pressure gauge needle locked deterministically at a single mark. Right panel: a glowing qubit orb triggers rapid discrete measurement flashes; each pulse drops either a crisp navy tile into a +1 bin or a crisp teal tile into a -1 bin (roughly one-third left, two-thirds right), while a sliding amber marker bar between the bins smoothly drifts and settles slightly left of zero as more tiles stack up—never landing on a tile itself. Clean flat-3D vector style, gentle depth of field, no illegible text.

### Matching Voiceover Narration Script (8 seconds, ~27 words)
> "Steel stress gives one steady reading right away! A qubit only clicks plus-one or minus-one per shot—yet watch the sliding average marker settle smoothly between them!"

### Exact Physics Note
- **What this clip captures:** Why $\langle Z \rangle = \langle \psi \vert Z \vert \psi \rangle = (+1)P(0) + (-1)P(1) = -0.28$ lies between eigenvalues $+1$ and $-1$ without ever appearing as a single-shot eigenvalue.
- **Where the visual simplifies:** Tile counts illustrate Born sampling qualitatively; real shot convergence fluctuates as $O(1/\sqrt{N_{\text{shots}}})$ and is simulated quantitatively via Qiskit `StatevectorSampler`.

---

## Clip 6: Non-Commuting 3D Rotations and Quantum Uncertainty Trade-Off

- **Matching Lecture Tag (Section 4.2):**  
  `<!-- FLOW_VISUAL: Non-Commuting 3D Rotations and Quantum Uncertainty Trade-Off | Duration: 9s | Conceptual visualization pairing non-commuting 90-degree 3D rigid-body rotations (Rz Rx != Rx Rz) with the inverse spread trade-off between Pauli X and Z histograms -->`
- **Duration:** 9 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Non-Commuting Geometry (See Lesson 1.2 Worked Example 4 for Exact Bounds)"*

### Google Flow Cinematic Prompt
> Studio minimalist technical 3D comparison on a soft off-white background. On the upper half, two identical machined aluminum engineering blocks with a red dot on their top face start identically oriented: the left block pitches forward 90 degrees then yaws right 90 degrees; the right block yaws right 90 degrees first then pitches forward 90 degrees—ending in dramatically different orientations to show order matters. On the lower half, two glowing probability bar pairs labeled softly by blue and amber tones act like a mechanical seesaw: as the right histogram squeezes tightly into a single crisp tall bar (narrow spread), the left histogram spreads evenly into two equal 50-50 bars. Crisp studio lighting, 60fps smooth motion, zero gibberish text.

### Matching Voiceover Narration Script (9 seconds, ~28 words)
> "Order matters in 3D space—pitch then yaw beats yaw then pitch! Because X and Z fail to commute, squeezing one reading razor-sharp automatically widens its partner!"

### Exact Physics Note
- **What this clip captures:** The non-commuting algebra $[X, Z] = XZ - ZX = -2iY \neq 0$ and the Robertson–Heisenberg inequality $\Delta X \cdot \Delta Z \ge \lvert \langle Y \rangle \rvert$.
- **Where the visual simplifies:** 3D rigid-body $SO(3)$ rotations provide geometric intuition for non-commutativity, whereas Pauli observables live in $SU(2)$ Hilbert space with projective measurement collapse.
