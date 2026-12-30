# Google Flow Video Prompts — Module 2, Lesson 1

> **GLOBAL CONCEPTUAL VISUALIZATION DISCLAIMER**  
> Every video prompt below produces a **Conceptual Visualization** intended solely to build geometric intuition at visual bottlenecks in `lesson_01_bloch_sphere_and_gates.md`. These 6–10 second clips are **not** quantitative quantum simulators. Inspect `web/lesson_05.html` for exact Qiskit gate verification.

---

## Clip 11: Bloch Sphere Rotations vs 3D Euler Gimbal

- **Matching Lecture Tag (Section 1.1):**  
  `<!-- FLOW_VISUAL: Bloch Sphere Rotations vs 3D Euler Gimbal | Duration: 8s | Conceptual visualization comparing 3D rigid-body Euler rotations Ry followed by Rz against a qubit state arrow tilting down from North Pole |0> to latitude theta and swinging 90 degrees around Z onto the +Y hemisphere -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Single-Qubit Bloch Sphere Only (See Lesson 2.1 Lab for Exact SU(2) Matrices)"*

### Google Flow Cinematic Prompt
> Clean studio minimalist 3D scientific animation on a bright pale slate grid background. Center frame shows a crisp translucent glass unit sphere with delicate X, Y, and Z coordinate rings (subtle mechanical Euler gimbal aesthetic). Initially, a bold glowing navy state arrow points straight upward along +Z (North Pole). Over seconds 0 to 4, the arrow pivots smoothly downward by ~106 degrees along the front +X arc (Ry rotation). Over seconds 4 to 8, the equatorial Z-ring rotates smoothly 90 degrees counter-clockwise, carrying the glowing arrow into the right +Y hemisphere and casting crisp shadow dots onto the X, Y, and Z axes. Precision engineering aesthetic, fluid 60fps glide, zero garbled text.

### Matching Voiceover Narration Script (8 seconds, ~26 words)
> "Start at the North Pole! Tip the arrow south with R-y, then twist ninety degrees around Z with an S gate—you just steered straight to our state!"

### Exact Physics Note
- **What this clip captures:** Geometric mapping $S R_y(106.26^\circ)\vert 0\rangle = \frac{3}{5}\vert 0\rangle + \frac{4i}{5}\vert 1\rangle$ to Bloch vector $(0, 0.96, -0.28)$.
- **Where the visual simplifies:** Valid only for a single unentangled qubit; ignores global spinor sign $e^{i\alpha/2}$.

---

## Clip 12: Hadamard Axis Swap and S/T Quarter-Eighth Clocks

- **Matching Lecture Tag (Section 2.1):**  
  `<!-- FLOW_VISUAL: Hadamard Axis Swap and S/T Quarter-Eighth Clocks | Duration: 9s | Conceptual visualization showing Hadamard tilting 180 degrees around the diagonal X+Z bisector to exchange Z and X poles, paired with S stepping 90 degrees and T stepping 45 degrees around the equator -->`
- **Duration:** 9 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Gate Rotation Geometry (Not a Multi-Qubit Circuit)"*

### Google Flow Cinematic Prompt
> Clean dual-panel 3D technical scientific animation on an off-white studio drafting backdrop. Left panel: a crystal unit globe displays a glowing 45-degree diagonal dashed axis between +Z and +X; as the globe executes a smooth 180-degree rotation around that diagonal bisector, the vertical cobalt Z arrow lands cleanly along horizontal +X, swapping poles seamlessly. Right panel: looking down onto a glowing equatorial compass ring, a bright teal gate pulse steps an arrow smoothly 90 degrees (quarter turn), followed by a crisp amber pulse stepping 45 degrees (eighth turn). Clean CAD vector style, smooth 60fps lighting, zero distorted labels.

### Matching Voiceover Narration Script (9 seconds, ~27 words)
> "Hadamard flips one hundred eighty degrees along the diagonal to swap Z and X axes! Meanwhile, S turns a crisp quarter-circle, and T steps an eighth!"

### Exact Physics Note
- **What this clip captures:** $H\vert 0\rangle = \vert +\rangle$, $H Z H = X$, $S = R_z(\pi/2)$ (+90°), $T = R_z(\pi/4)$ (+45°).
- **Where the visual simplifies:** Multi-qubit gates ($CNOT$) leave the single-qubit Bloch picture entirely.
