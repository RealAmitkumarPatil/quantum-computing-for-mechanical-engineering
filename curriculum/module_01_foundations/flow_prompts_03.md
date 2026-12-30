# Google Flow Video Prompts — Module 1, Lesson 3

> **GLOBAL CONCEPTUAL VISUALIZATION DISCLAIMER**  
> Every video prompt below produces a **Conceptual Visualization** intended solely to build geometric intuition at visual bottlenecks in `lesson_03_unitary_evolution_and_schrodinger.md`. These 6–10 second clips are **not** quantitative physics or FEA simulations. For exact numerical unitary propagation and Qiskit verification, inspect the plots and interactive lab in `web/lesson_03.html`.

---

## Clip 7: Unitary Preservation vs Non-Unitary Damping

- **Matching Lecture Tag (Section 1.2):**  
  `<!-- FLOW_VISUAL: Unitary Preservation vs Non-Unitary Damping | Duration: 8s | Conceptual visualization contrasting a length-preserving unitary rotation on the unit probability circle against a non-unitary damping contraction spiraling inward toward lost amplitude -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Geometric Intuition Only (Not a Quantitative FEA or Quantum Solver)"*

### Google Flow Cinematic Prompt
> Clean studio-lit minimalist 3D scientific comparison on a bright matte off-white background. Left panel: a crisp glowing navy state arrow sits inside a translucent circle of exact unit radius 1.00; as time advances smoothly, the arrow sweeps gracefully around the circular perimeter, maintaining identical 1.00 length and casting exact 100-percent total height on an adjacent emerald conservation gauge. Right panel: a warm amber damped arrow starts on an identical circle of radius 1.00, then spirals steadily inward along a viscous damping envelope while its companion bar gauge drains down from 100 percent toward zero. Crisp CAD vector lighting, zero distorted text labels, fluid 60fps camera glide.

### Matching Voiceover Narration Script (8 seconds, ~26 words)
> "Unitary gates only spin—never shrink! Like lossless steel springs, squared probability stays locked at one hundred percent, whereas damping drains both energy and norm!"

### Exact Physics Note
- **What this clip captures:** Unitarity $U^\dagger U = I$ guarantees $\langle \psi' \vert \psi' \rangle = 1$ (reversible), whereas non-unitary contraction $D = \text{diag}(1, 0.5)$ shrinks norm like viscous structural damping.
- **Where the visual simplifies:** A 2D real circle omits complex relative phases; full single-qubit unitary evolution takes place in $\mathbb{C}^2$.

---

## Clip 8: Schrodinger Phase Beating on Eigenstate vs Superposition

- **Matching Lecture Tag (Section 3.2):**  
  `<!-- FLOW_VISUAL: Schrodinger Phase Beating on Eigenstate vs Superposition | Duration: 9s | Conceptual visualization contrasting a stationary energy eigenstate spinning only a single global clock against a two-mode superposition accumulating relative phase e^{i*omega*t} to beat cleanly from |+> to |-> -->`
- **Duration:** 9 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Time-Evolution Analogy (See Lesson 1.3 Interactive Lab for Exact Probabilities)"*

### Google Flow Cinematic Prompt
> Clean split-screen scientific 3D motion graphic on a crisp pale slate drafting background. Left panel: a single glowing cobalt circular phase clock rotates steadily while a bar gauge below labeled softly by a calm blue indicator remains completely motionless at 100 percent height—depicting a stationary energy eigenstate. Right panel: two side-by-side phase clocks rotate at noticeably different speeds (slow top clock, opposite-spinning bottom clock); as their relative angle reaches 180 degrees and returns, two coupled teal and amber probability bars smoothly oscillate up and down between 100 percent and 0 percent in exact cosine-squared beats. Crisp modern textbook style, gentle depth of field, zero cluttered labels.

### Matching Voiceover Narration Script (9 seconds, ~26 words)
> "A single energy mode spins in place, changing zero odds! Combine two energies with different clock speeds, and watch relative phase drive pure smooth beats!"

### Exact Physics Note
- **What this clip captures:** Under $\hat{H} = \frac{\hbar\omega}{2}Z$, $\vert 0\rangle$ picks up only global phase $e^{-i\omega t/2}$, while $\vert +\rangle$ develops relative phase $e^{i\omega t}$ producing $P(+; t) = \cos^2(\omega t/2)$.
- **Where the visual simplifies:** Clock hands represent complex amplitude phases schematically; exact expectation values require Born squaring of summed complex amplitudes.
