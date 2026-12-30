# Google Flow Video Prompts — Module 2, Lesson 3

> **GLOBAL ANIMATION & VISUALIZATION NOTE**  
> Following the Adversarial Physics Audit, all three Lesson 2.3 clips (`clip_31`, `clip_32`, `clip_37`) were upgraded to **Exact Programmatic Physics Animations** (`1280×720 · 30fps`, backed by exact Project 1B `solve_1d_tise_fd` eigenmodes and continuity equation $\partial_t\rho + \partial_x J = 0$ + Kokoro-82M narration). See `projects/project_01b_quantum_mechanics_waves_and_spin/` and `web/lesson_qm_03.html` for exact solver outputs and interactive wave explorers.

---

## Clip 31: Infinite Square Well Modes vs Vibrating String

- **Matching Lecture Tag (Section 3):**  
  `<!-- FLOW_VISUAL: Infinite Square Well Modes vs Vibrating String | Duration: 8s | Conceptual visualization pairing a pinned mechanical string in harmonics n=1, 2, 3 beside an infinite potential well showing standing wavefunctions phi_n, nodes, and quadratic 1:4:9 energy rungs -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Pinned Beam Harmonics vs Quantum Box Eigenmodes"*

### Google Flow Cinematic Prompt
> Clean studio 3D side-by-side physics animation on bright off-white drafting background. Left panel: a taut bronze mechanical string clamped between two rigid steel blocks vibrates cleanly through harmonics `n=1`, `n=2`, `n=3`. Right panel: an infinite-height glass quantum potential box shows glowing indigo standing wavefunctions `phi_1`, `phi_2`, `phi_3` pinned at zero on both walls alongside glowing center-peaked probability clouds and discrete energy rungs climbing quadratically `1 : 4 : 9`. Zero speech, crisp minimalist aesthetic.

### Matching Voiceover Narration Script (8 seconds, ~27 words)
> "Just like a pinned violin string, rigid box walls trap standing waves! Only integer half-wavelengths survive—locking quantum energies into a steep one-four-nine quadratic ladder!"

### Exact Physics Note
- **What this clip captures:** Boundary conditions $\phi(0)=\phi(L)=0$ quantizing $\phi_n=\sqrt{2/L}\sin(n\pi x/L)$ and $E_n = n^2 E_1$.
- **Where the visual simplifies:** Displays real spatial mode amplitude $\phi_n(x)$ rather than rotating complex phase $e^{-iE_n t/\hbar}$.

---

## Clip 32: Finite Well Evanescent Tails Inside Walls

- **Matching Lecture Tag (Section 4):**  
  `<!-- FLOW_VISUAL: Finite Well Evanescent Tails Inside Walls | Duration: 8s | Conceptual visualization contrasting a pinned zero-at-wall infinite box wavefunction against a finite well where exponential evanescent tails bleed softly into both shaded potential walls -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Classically Forbidden Evanescent Penetration"*

### Google Flow Cinematic Prompt
> Clean studio 3D scientific animation of a finite-height translucent amber potential well (`E < V_0`) containing a luminous cyan standing quantum wave. Unlike a rigid infinite box where wave amplitude must pinch to zero at the wall boundary, the smooth wave enters both glowing amber barrier walls cleanly without a sharp kink—decaying smoothly as faint cyan exponential evanescent tails inside the solid forbidden walls. Sharp CAD lighting, zero garbled text.

### Matching Voiceover Narration Script (8 seconds, ~26 words)
> "Lower the potential walls to finite height, and quantum waves no longer stop dead! Smooth exponential tails bleed directly into classically forbidden barrier walls!"

### Exact Physics Note
- **What this clip captures:** Continuous $\phi, \phi'$ matching at $x = \pm a$ with real decaying exponent $\phi \propto e^{-\kappa|x|}$ inside $E < V_0$.
- **Where the visual simplifies:** Highlights ground-state penetration cleanly inside a symmetric square well.

---

## Clip 37: Probability Current and Two-Mode Quantum Sloshing

- **Matching Lecture Tag (Section 2):**  
  `<!-- FLOW_VISUAL: Probability Current and Two-Mode Quantum Sloshing | Duration: 8s | Conceptual visualization showing a frozen stationary n=1 probability density beside a superposed n=1+2 state sloshing back and forth at beat frequency (E2-E1)/hbar with flowing probability current arrows J -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Fluid Continuity Equation d(rho)/dt + dJ/dx = 0"*

### Google Flow Cinematic Prompt
> Clean split-screen 3D physics animation on pale blueprint grid. Top panel: single stationary `n=1` state inside a box—a serene unmoving cyan probability mound stays frozen at center with zero arrows (`J = 0`). Bottom panel: superposed `n=1 + n=2` wavefunction sloshes smoothly left and right inside the box like fluid in a tank while bright amber flow arrows (`J`) pulse in the direction of moving probability mass (`d(rho)/dt + dJ/dx = 0`). Crisp scientific clarity, zero speech.

### Matching Voiceover Narration Script (8 seconds, ~28 words)
> "A single eigenstate stays completely frozen! Only by mixing two modes do relative phases beat smoothly—sloshing probability back and forth like fluid mass current J!"

### Exact Physics Note
- **What this clip captures:** Frozen density for $\psi_1(x,t) = \phi_1 e^{-iE_1 t/\hbar}$ vs. oscillating cross-term $2\phi_1\phi_2\cos(\omega_{21}t)$ and continuity current $J$.
- **Where the visual simplifies:** Abstracts $E_2 - E_1$ beat rate to human animation timescale.
