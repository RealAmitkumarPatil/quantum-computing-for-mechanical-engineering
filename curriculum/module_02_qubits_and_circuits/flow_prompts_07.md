# Google Flow Video Prompts — Module 2, Lesson 3

> **GLOBAL CONCEPTUAL VISUALIZATION DISCLAIMER**  
> Every video prompt below produces a **Conceptual Visualization** intended solely to build geometric intuition at visual bottlenecks in `lesson_03_noise_decoherence_and_nisq.md`. These 6–10 second clips are **not** quantitative quantum simulators. Inspect `web/lesson_07.html` for exact density-matrix purity and depth-decay calculations.

---

## Clip 15: T1 Energy Relaxation vs T2 Phase Scrambling

- **Matching Lecture Tag (Section 1.1):**  
  `<!-- FLOW_VISUAL: T1 Energy Relaxation vs T2 Phase Scrambling | Duration: 8s | Conceptual visualization contrasting T1 vertical collapse of the Bloch vector toward North Pole |0> (energy loss like viscous damping) against T2 equatorial disk contraction toward the noisy center axis -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Decoherence Channels (See Lesson 2.3 Worked Example 1 for Exact Purity)"*

### Google Flow Cinematic Prompt
> Clean dual-panel 3D scientific animation on a bright pale slate backdrop. Left panel: inside a translucent crystal Bloch sphere, an arrow starting at South Pole drifts steadily upward along a warm spiral path back to North Pole (T1 energy relaxation), while a nearby mechanical dashpot gently damps out. Right panel: inside an identical Bloch sphere, a sharp arrow pointing along the equator gets jittered sideways by tiny shimmering thermal ripples, shrinking inward horizontally straight toward the dead center axis (T2 dephasing) as off-diagonal brightness fades. Studio CAD lighting, zero distorted labels, 60fps fluid motion.

### Matching Voiceover Narration Script (8 seconds, ~27 words)
> "T-one leaks energy vertically back to zero like a structural damper! Meanwhile, T-two scrambles clock phases, shrinking the equator straight into a classical coin flip!"

### Exact Physics Note
- **What this clip captures:** $T_1$ relaxes state weights toward $\vert 0\rangle$, while $T_2$ shrinks equatorial radius $(x, y) \propto e^{-t/T_2}$ and reduces purity $\text{Tr}(\rho^2)$.
- **Where the visual simplifies:** Dephasing is a statistical ensemble average over random frequency detunings rather than literal physical ripples.

---

## Clip 16: NISQ Circuit Depth Decay vs QEC Overhead

- **Matching Lecture Tag (Section 2.1):**  
  `<!-- FLOW_VISUAL: NISQ Circuit Depth Decay vs QEC Overhead | Duration: 9s | Conceptual visualization contrasting raw NISQ circuit fidelity exponentially decaying with depth D against a fault-tolerant surface-code patch bundling hundreds of physical qubits into one protected logical qubit -->`
- **Duration:** 9 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Hardware Error Budget vs. QEC Overhead"*

### Google Flow Cinematic Prompt
> Clean split architectural 3D animation on a matte off-white engineering grid. Top track: a single luminous cobalt quantum signal passes through layer after layer of noisy glowing gate columns—at layer 10 it looks bright, by layer 200 it flickers dimly, and by layer 1000 it dissolves completely into static amber noise while a fidelity bar drops to zero. Bottom track: a crisp tiled grid of many interconnected blue data and teal syndrome qubits forms a glowing protective mosaic dome over one bright golden logical qubit core, neutralizing incoming red error sparks cleanly. High-precision scientific graphic, zero garbled text.

### Matching Voiceover Narration Script (9 seconds, ~27 words)
> "Unprotected NISQ circuits drown exponentially in gate noise after hundreds of layers! Quantum error correction stops noise by teaming hundreds of physical qubits per logical bit!"

### Exact Physics Note
- **What this clip captures:** Exponential fidelity loss $F \approx (1 - p)^D$ vs. large physical-to-logical surface-code redundancy.
- **Where the visual simplifies:** Real surface codes detect $X/Z$ syndromes via interleaved CNOT rounds and classical minimum-weight matching decoders.
