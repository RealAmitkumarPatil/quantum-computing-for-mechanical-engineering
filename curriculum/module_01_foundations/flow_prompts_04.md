# Google Flow Video Prompts — Module 1, Lesson 4

> **GLOBAL CONCEPTUAL VISUALIZATION DISCLAIMER**  
> Every video prompt below produces a **Conceptual Visualization** intended solely to build geometric intuition at visual bottlenecks in `lesson_04_measurement_and_no_cloning.md`. These 6–10 second clips are **not** quantitative physics or FEA simulations. For exact projective updates, shot-noise bounds, and Qiskit verification, inspect `web/lesson_04.html`.

---

## Clip 9: Measurement Collapse and Disturbance

- **Matching Lecture Tag (Section 2.1):**  
  `<!-- FLOW_VISUAL: Measurement Collapse and Disturbance | Duration: 8s | Conceptual visualization contrasting repeatable Z -> Z measurements preserving |0> against an inserted diagonal X filter collapsing the state to |+>/|-> and scrambling the final Z probability to 50/50 -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Projective Measurement Analogy (See Lesson 1.4 Worked Example 1 for Exact Odds)"*

### Google Flow Cinematic Prompt
> Clean top-down split-lane scientific animation on a matte white optical table background. Upper lane: a crisp cobalt spherical wave packet passes sequentially through two identical upright vertical polarizing frames—emerging unchanged both times directly into a bright 100-percent detector bin. Lower lane: an identical upright wave packet enters the first vertical frame, then hits an inserted 45-degree diagonal amber frame in the middle—instantly snapping into a diagonal state—before reaching the second upright frame, where outcomes scatter unpredictably 50-50 across both upper and lower bins. Precision laboratory optical aesthetic, smooth 60fps light rays, zero garbled text.

### Matching Voiceover Narration Script (8 seconds, ~26 words)
> "Repeat the same filter twice, and every pulse stays locked! Slip a diagonal check in between, and measurement disturbance scrambles the final readout fifty-fifty!"

### Exact Physics Note
- **What this clip captures:** Repeatability $P_0^2 = P_0$ ($Z \to Z$ stays $100\% \vert 0\rangle$) contrasted with $Z \to X \to Z$ disturbance jumping $P(1)$ from $0\%$ to $50\%$ because $[X, Z] \neq 0$.
- **Where the visual simplifies:** Optical wave packets represent qubit eigenstates geometrically; full quantum collapse updates vectors in $\mathbb{C}^2$ via $P_m\vert\psi\rangle / \sqrt{\langle\psi\vert P_m\vert\psi\rangle}$.

---

## Clip 10: Why Linear Quantum Gates Cannot Clone Superpositions

- **Matching Lecture Tag (Section 4.1):**  
  `<!-- FLOW_VISUAL: Why Linear Quantum Gates Cannot Clone Superpositions | Duration: 9s | Conceptual visualization showing a CNOT fan-out copier succeeding on discrete |0> and |1> basis bits, yet outputting linked Bell pairs |00> + |11> instead of two independent clones |+>|+> on a superposition input -->`
- **Duration:** 9 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — No-Cloning Linearity Proof (See Lesson 1.4 Worked Example 3 for Exact Algebra)"*

### Google Flow Cinematic Prompt
> Minimalist 3D technical schematic animation on a clean pale slate canvas. Upper track: a sharp glass CNOT prism cleanly duplicates a solid navy sphere into two separate identical navy spheres, and duplicates an amber cube into two separate amber cubes. Lower track: a glowing swirling half-navy-half-amber superposition orb enters the exact same prism alongside a blank sphere—instead of two independent identical glowing orbs separating cleanly, a luminous glowing tether locks both spheres together into one linked entangled pair flickering in unison, while an independent two-orb blueprint fades with a subtle red cross. Crisp CAD scientific lighting, 60fps fluid motion, zero distorted text.

### Matching Voiceover Narration Script (9 seconds, ~27 words)
> "Quantum copiers nail ordinary zero and one bits cleanly! Feed in a blended superposition, and linearity welds both qubits into one linked pair instead of two clones!"

### Exact Physics Note
- **What this clip captures:** $U_{\text{clone}}(\vert +\rangle\vert 0\rangle) = \frac{1}{\sqrt{2}}(\vert 00\rangle + \vert 11\rangle) \neq \vert +\rangle\vert +\rangle = \frac{1}{2}(\vert 00\rangle + \vert 01\rangle + \vert 10\rangle + \vert 11\rangle)$.
- **Where the visual simplifies:** A glowing tether symbolizes bipartite entanglement qualitatively; actual multi-qubit non-separability lives in $\mathbb{C}^4$.
