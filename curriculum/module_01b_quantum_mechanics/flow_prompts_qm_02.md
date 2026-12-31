# Google Flow Video Prompts — Module 2, Lesson 2

> **GLOBAL ANIMATION & VISUALIZATION NOTE**  
> `clip_29_stern_gerlach_split.mp4` is a verified Google Flow 3D **Conceptual Visualization**; following the Adversarial Physics Audit, `clip_30_sequential_sg_chain.mp4` and `clip_36_larmor_precession_gyroscope.mp4` were upgraded to **Exact Programmatic Physics Animations** (`1280×720 · 30fps`, `NumPy`/Project 1B `simulation.py` + Kokoro-82M narration). See `projects/project_01b_quantum_mechanics_waves_and_spin/` and `web/lesson_qm_02.html` for exact calculations and interactive animations.

---

## Clip 29: Stern-Gerlach Silver Atom Two-Spot Splitting

- **Matching Lecture Tag (Section 0):**  
  `<!-- FLOW_VISUAL: Stern-Gerlach Silver Atom Two-Spot Splitting | Duration: 8s | Conceptual visualization contrasting a predicted continuous classical dipole smear against the sharp two-beam +hbar/2 and -hbar/2 silver-atom split inside an inhomogeneous magnet -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Stern-Gerlach Spin Quantization (See web/lesson_qm_02.html)"*

### Google Flow Cinematic Prompt
> Clean studio 3D scientific experiment animation on pale neutral grid: silver atoms stream from a warm furnace slit through a classic sharp-pointed North and grooved South inhomogeneous wedge magnet (`dB_z / dz`). Tiny glowing spin arrows enter at arbitrary angles yet cleanly bifurcate inside the magnetic gap into ONLY TWO crisp glowing trajectories (`+hbar/2` upper band and `-hbar/2` lower band) hitting a collector screen—zero continuous vertical smear. Sharp CAD lighting, zero garbled text.

### Matching Voiceover Narration Script (8 seconds, ~27 words)
> "Shoot randomly oriented silver atoms through a shaped magnetic wedge! Instead of a continuous classical smear, nature splits the beam into two narrow bands, later understood as spin one-half!"

### Exact Physics Note
- **What this clip captures:** Vertical gradient force $F_z = \mu_z \frac{\partial B_z}{\partial z}$ separating silver atoms into strictly two discrete spin-$1/2$ eigenvalues $\pm\hbar/2$.
- **Where the visual simplifies:** Draws classical-looking pre-aligned arrow icons exiting the magnet rather than entangled spatial–spin wavepackets.

---

## Clip 30: Sequential Stern-Gerlach Chain and Recombination

- **Matching Lecture Tag (Section 1):**  
  `<!-- FLOW_VISUAL: Sequential Stern-Gerlach Chain and Recombination | Duration: 8s | Conceptual visualization comparing SG_z->SG_x->SG_z filtering where blocking -x revives 50/50 +/-z spots against coherent +x/-x recombination restoring 100% +z -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Sequential Measurement & Recombination Paradox (Susskind / MIT 8.04)"*

### Google Flow Cinematic Prompt
> Clean isometric 3D physics animation showing three magnetic Stern–Gerlach boxes in sequence (`SG_z` -> `SG_x` -> `SG_z`) on bright minimalist drafting grid. First `SG_z` blocks lower `-z` beam, passing `100%` `+z` beam. Middle `SG_x` splits `+z` into two `50/50` branches (`+x` and `-x`); a mechanical shutter blocks `-x`, leaving `+x` to hit the final `SG_z` box where BOTH `+z` and the previously blocked `-z` beams glow brightly at `25%` each. Smooth minimalist style, zero distorted text.

### Matching Voiceover Narration Script (8 seconds, ~28 words)
> "Filter plus-Z, measure X, block minus-X, then check Z again: miraculously minus-Z comes back! Measuring X erased prior Z certainty because Z and X do not commute!"

### Exact Physics Note
- **What this clip captures:** Incompatible projections $\lvert +\!z\rangle \to \lvert +\!x\rangle \to \{\lvert +\!z\rangle, \lvert -\!z\rangle\}$ dropping surviving $-z$ probability to $0.5 \times 0.5 = 25\%$ (while MIT 8.04 recombination restores $100\% +\!z$).
- **Where the visual simplifies:** Draws classical mechanical shutter stops instead of full magnetic phase-preserving beam tubes.

---

## Clip 36: Larmor Spin Precession vs Mechanical Gyroscope

- **Matching Lecture Tag (Section 3):**  
  `<!-- FLOW_VISUAL: Larmor Spin Precession vs Mechanical Gyroscope | Duration: 8s | Conceptual visualization pairing a precessing mechanical flywheel gyroscope around vertical gravity with a quantum spin arrow rotating smoothly in the XY plane around a vertical uniform B_z field -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Larmor Torque & Gyroscopic Precession"*

### Google Flow Cinematic Prompt
> Clean split-screen 3D engineering animation on light matte studio grid. Left panel: a precision machined brass flywheel gyroscope tilted horizontally precesses smoothly in a horizontal circle around vertical gravity vectors. Right panel: inside a glowing vertical uniform magnetic field `B_z`, a bright cyan quantum spin vector starting along `+X` sweeps smoothly counter-clockwise in the horizontal `XY` plane at angular speed `omega_0` (`cos(omega_0*t)` along X, `sin(omega_0*t)` along Y) with zero upward or downward tilt. Crisp CAD style.

### Matching Voiceover Narration Script (8 seconds, ~27 words)
> "Inside a uniform magnetic field, quantum spin acts just like a brass gyroscope: expectation values sweep smoothly around Z at Larmor frequency omega zero!"

### Exact Physics Note
- **What this clip captures:** Exact expectation dynamics $\langle S_x(t)\rangle = \frac{\hbar}{2}\cos(\omega_0 t)$, $\langle S_y(t)\rangle = \frac{\hbar}{2}\sin(\omega_0 t)$, $\langle S_z(t)\rangle = 0$ under $H = \frac{\hbar\omega_0}{2}Z$.
- **Where the visual simplifies:** Animates expectation vector $\langle \hat{\mathbf{S}}(t)\rangle$ geometrically as a single solid arrow.
