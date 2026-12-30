# Google Flow Video Prompts — Module 2, Lesson 4

> **GLOBAL ANIMATION & VISUALIZATION NOTE**  
> Following the Adversarial Physics Audit, all three Lesson 2.4 clips (`clip_33`, `clip_34`, `clip_38`) were upgraded to **Exact Programmatic Physics Animations** (`1280×720 · 30fps`, backed by Project 1B Crank–Nicolson TDSE barrier scattering, `transmon_cosine_well_levels`, and exponential STM tunneling scaling + Kokoro-82M narration). See `projects/project_01b_quantum_mechanics_waves_and_spin/` and `web/lesson_qm_04.html` for full code and live explorers.

---

## Clip 33: Quantum Wavepacket Tunneling Across Thin Barrier

- **Matching Lecture Tag (Section 1):**  
  `<!-- FLOW_VISUAL: Quantum Wavepacket Tunneling Across Thin Barrier | Duration: 8s | Conceptual visualization showing an incoming cyan Gaussian wavepacket splitting at a thin amber barrier into a large reflected wave, exponentially decaying interior amplitude, and small transmitted wavepacket -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Quantum Barrier Tunneling (See web/lesson_qm_04.html for Exact TDSE)"*

### Google Flow Cinematic Prompt
> Clean studio 3D wavepacket simulation animation on bright pale grid. A luminous cyan Gaussian wavepacket glides from left to right and strikes a thin vertical semi-transparent amber potential wall (`E < V_0`). Part reflects back leftward as a rippled cyan wave, inside the thin amber wall the wave amplitude drops monotonically exponentially (`e^(-kappa*x)`), and a smaller intact cyan transmitted wavepacket emerges on the right moving rightward. Zero speech, crisp CAD vector clarity.

### Matching Voiceover Narration Script (8 seconds, ~27 words)
> "Classically, balls bounce off tall walls every time. Yet a quantum wavepacket leaks exponentially through thin barriers—splitting cleanly into reflected and transmitted probabilities summing to one!"

### Exact Physics Note
- **What this clip captures:** Time-dependent wavepacket splitting ($R + T = 1$) with non-oscillating exponential amplitude decay across $0 \le x \le a$.
- **Where the visual simplifies:** Exaggerates transmitted amplitude relative to deep thick barriers so tunneling wave is easy to inspect.

---

## Clip 38: STM Scanning Tunneling Microscope Gap Sensitivity

- **Matching Lecture Tag (Section 1.1):**  
  `<!-- FLOW_VISUAL: STM Scanning Tunneling Microscope Gap Sensitivity | Duration: 8s | Conceptual visualization showing an atomically sharp conductive tip scanning across crystal atoms where tiny angstrom gap changes amplify exponential electron tunneling current -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Exponential Tunneling in Scanning Tunneling Microscopy"*

### Google Flow Cinematic Prompt
> Clean macro 3D engineering animation on light matte studio background: an atomically sharp glowing metallic probe needle hovers nanometers above an ordered atomic crystal lattice surface. As the tip sweeps smoothly across atomic bumps, a luminous cyan tunneling current arc between tip and surface atom pulses brightly at high bumps and dims dramatically over deeper valleys (`I ~ e^(-2*kappa*a)`), tracing a clean topographic surface height curve above. Sharp scientific vector style.

### Matching Voiceover Narration Script (8 seconds, ~28 words)
> "Because tunneling drops exponentially with barrier width, lifting a microscope tip by one atomic radius cuts current roughly tenfold—letting engineers image single atoms effortlessly!"

### Exact Physics Note
- **What this clip captures:** Exponential gap scaling $I \propto e^{-2\kappa a}$ enabling sub-angstrom topographic feedback in STMs.
- **Where the visual simplifies:** Renders continuous cyan current arc instead of individual discrete electron tunneling events.

---

## Clip 34: Linear QHO vs Anharmonic Josephson Transmon Qubit

- **Matching Lecture Tag (Section 3):**  
  `<!-- FLOW_VISUAL: Linear QHO vs Anharmonic Josephson Transmon Qubit | Duration: 8s | Conceptual visualization contrasting equally spaced parabolic QHO rungs against an anharmonic Josephson cosine well with unequal 0->1 and 1->2 spacing isolating a superconducting qubit -->`
- **Duration:** 8 seconds
- **Disclaimer Overlay (Required on Video):** *"Conceptual Visualization — Anharmonicity Isolates a Physical Qubit"*

### Google Flow Cinematic Prompt
> Clean split-screen 3D physics animation on pale studio drafting background. Left panel: a glowing blue parabolic harmonic potential bowl with four **equally spaced** horizontal energy rungs (`0, 1, 2, 3`); an upward amber pulse arrow climbs uncontrollably up `0 -> 1 -> 2 -> 3`. Right panel: a softening cosine Josephson potential well with **unequally spaced** rungs (wide `0 -> 1` gap, visibly narrower `1 -> 2` gap); a matching amber frequency arrow drives ONLY `0 <-> 1` cleanly without reaching level 2. Zero speech, minimal crisp style.

### Matching Voiceover Narration Script (8 seconds, ~28 words)
> "A linear mass-spring has equal rungs, so pulses leak endlessly upward! Josephson junctions soften the potential into a cosine curve—giving unique zero-one spacing that isolates a qubit!"

### Exact Physics Note
- **What this clip captures:** Why linear harmonic oscillator spacing $\omega_{01}=\omega_{12}$ prevents qubit addressability vs. Josephson quartic softening ($\omega_{12} < \omega_{01}$).
- **Where the visual simplifies:** Draws classical-style rung arrows rather than rotating superconducting circuit phase Bloch vectors.
