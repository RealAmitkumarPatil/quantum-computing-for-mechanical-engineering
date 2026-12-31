---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 2, Lesson 1: Wave–Particle Duality & Double-Slit Interference
### From Shankar Yale PHYS 201 (Lectures 19–20) to Continuum Wave Physics

- **Big Idea:** Light arrives as quantized energy–momentum packets ($E_\gamma = hf$, $p_\gamma = h/\lambda$), while electrons and neutrons diffract and interfere as complex waves ($\lambda_{\text{dB}} = h/p$).
- **ME Bridge:** Coherent acoustic pressure summation ($\lvert p_1 + p_2\rvert^2$), modal FFT time–frequency trade-off ($\Delta t\,\Delta\omega \ge 1/2$), and Euler–Bernoulli flexural wave dispersion ($\omega \propto k^2$).

---

## Slide 2: Complex Phasor & Wave Addition Recap
- Traveling wave kinematics: $v_p = f\lambda = \omega/k$ (wavenumber $k = 2\pi/\lambda$).
- Classical acoustics adds amplitudes **before** squaring power:
  $$\langle (p_1 + p_2)^2\rangle = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\Delta\phi$$
- Quantum mechanics promotes complex phasors $\psi_j = A_j e^{i\phi_j}$ to fundamental reality: $P = \lvert\psi_1 + \psi_2\rvert^2$.

---

## Slide 3: Einstein's Photoelectric Threshold ($K_{\max} = hf - \phi$)
- Classical wave theory failed completely: blinding red floodlights never boil electrons out after any warm-up delay below $f_0 = \phi/h$.
- **Relief-Valve Analogy:** Single photon packet $E_\gamma = hf$ cracks the latch $\phi$ instantaneously or transfers zero net ejection!
- **Worked Potassium ($\phi = 2.0\text{ eV}$):**
  - **Red ($1.8\text{ eV}$):** $1.8 - 2.0 < 0 \implies K_{\max} = \mathbf{0\text{ eV}}$ ($0$ photocurrent).
  - **Violet ($3.1\text{ eV}$):** $3.1 - 2.0 = \mathbf{1.1\text{ eV}}$ ($V_s = 1.10\text{ V}$, $v_{\max} \approx 6.22 \times 10^5\text{ m/s}$).

---

## Slide 4: Compton Scattering — Proof of Photon Momentum
- **Compton (1923)** scattered molybdenum $K_\alpha$ X-rays ($\lambda_0 = 0.0709\text{ nm} \approx 17.5\text{ keV}$) off graphite and saw a shifted peak ($\Delta\lambda \approx 0.00243\text{ nm}$ at $90^\circ$) plus an unmodified peak at $\lambda_0$ from tightly bound inner electrons (whole-atom recoil):
  $$\Delta\lambda = \lambda' - \lambda_0 = \frac{h}{m_e c}(1 - \cos\theta), \qquad \lambda_C \approx 2.426\text{ pm}$$
- **Hypothetical $100\text{ keV}$ Backscatter ($\theta = 180^\circ$):** $\Delta\lambda = 2\lambda_C \approx 0.00485\text{ nm} \implies E'_\gamma \approx \mathbf{71.9\text{ keV}}$, imparting $\mathbf{28.1\text{ keV}}$ recoil kinetic energy identically to 2-body elastic billiards!

---

## Slide 5: de Broglie Matter Waves ($\lambda_{\text{dB}} = h/p$) & Bragg Diffraction

`<!-- FLOW_VISUAL: Photoelectric Threshold vs Single-Electron Double-Slit | Duration: 8s | Conceptual visualization contrasting sub-threshold red wave rejection vs violet photon electron ejection alongside single-electron interference build-up through a double slit -->`

Every moving mass carries wavelength $\lambda_{\text{dB}} = h/(mv)$:
- **Baseball ($0.145\text{ kg}$ at $40\text{ m/s}$):** $\lambda_{\text{dB}} \approx 1.14 \times 10^{-34}\text{ m}$ ($19$ orders smaller than a nucleus!).
- **Davisson–Germer $54\text{ V}$ Electron:** $\lambda_{\text{dB}} \approx \mathbf{0.167\text{ nm}}$ — matching crystalline nickel atomic planes ($D_{\text{lat}}\sin 50^\circ \approx 0.165\text{ nm}$)!
- **$100\text{ kV}$ TEM Electron Beam:** $\lambda_{\text{dB}} < 4\text{ pm}$ resolves single crystal dislocations!

---

## Slide 6: Single-Electron Double-Slit Interference & Fringe Pitch
- Electrons fired **one at a time** arrive as quantized dots, yet $10{,}000$ dots build alternating bright fringes & dark dead bands:
  $$P_{12}(y) = \lvert\psi_1 + \psi_2\rvert^2 = 2 I_0\bigl(1 + \cos\Delta\phi(y)\bigr), \qquad \Delta y = \frac{\lambda_{\text{dB}} D}{d}$$
- **Worked ($54\text{ V}$, $d = 200\text{ nm}$, $D = 1.0\text{ m}$):** $\Delta y = 0.167\text{ nm}\times 1.0 / 200\text{ nm} = \mathbf{0.835\text{ mm}}$ camera spacing!

---

## Slide 7: Constructive Peaks, Dark Nulls & Asymmetric Slits
- Balanced slits ($\lvert\psi_1\rvert = \lvert\psi_2\rvert = 0.5$, classical $P_1+P_2 = 0.50$):
  - **Constructive peak ($\Delta\phi=0$):** $\lvert 0.5 + 0.5\rvert^2 = \mathbf{1.00}$ ($2\times$ classical sum!).
  - **Destructive null ($\Delta\phi=\pi$):** $\lvert 0.5 - 0.5\rvert^2 = \mathbf{0.00}$ (strictly zero!).
- Unbalanced slits ($P_1 = 0.36, P_2 = 0.04$): $P_{\max} = 0.64$, $P_{\min} = 0.16$, capping fringe visibility $V = \frac{0.64-0.16}{0.64+0.16} = \mathbf{60\%}$.

---

## Slide 8: Which-Way Observation & Bohr Complementarity

`<!-- FLOW_VISUAL: Which-Way Detector Destroying Electron Interference | Duration: 8s | Conceptual visualization showing crisp bright and dark electron interference fringes dissolving into two classical single-slit mounds the instant a glowing laser sensor tags Slit 1 -->`

- Coupling Slit 1 to orthogonal detector states $\lvert\text{det}_1\rangle \perp \lvert\text{det}_2\rangle$ zeroes the cross-term $2\,\text{Re}(\psi_1^*\psi_2\langle\text{det}_1\vert\text{det}_2\rangle) = 0$.
- Screen snaps back to classical sum **$P_1 + P_2$** even if humans never inspect the detector file!
- General trade-off ($D_{\text{which}}$ = distinguishability, $V$ = fringe visibility): **$D_{\text{which}}^2 + V^2 \le 1$**.

---

## Slide 9: Gaussian Fourier Transform Proof ($\Delta x\,\Delta p = \hbar/2$)

`<!-- FLOW_VISUAL: Fourier Wave-Packet Position Momentum Trade-Off | Duration: 8s | Conceptual visualization pairing a crisp narrow localized wave pulse with a broad spread of constituent Fourier wavelength ripples alongside a sharp pure sine wave spread across all space -->`

- Exact Fourier transform of $\psi(x) \propto e^{-x^2/(4\Delta x^2) + ik_0 x}$ gives Gaussian spectrum $\tilde{\psi}(k) \propto e^{-(k-k_0)^2\Delta x^2}$.
- Matching Gaussian widths forces $\Delta k = \frac{1}{2\,\Delta x} \implies \Delta x\cdot\Delta k = \frac{1}{2}$.
- Multiply by $\hbar$ ($p = \hbar k$): **$\Delta x\,\Delta p \ge \frac{\hbar}{2}$** — identical to Gabor hammer-impact FFT theorem ($\Delta t\,\Delta\omega \ge 1/2$)!

---

## Slide 10: Group Velocity vs. Free Wavepacket Dispersion
- Non-relativistic dispersion $\omega(k) = \frac{\hbar k^2}{2m}$ gives $v_p = \frac{\omega}{k} = \frac{v_{\text{class}}}{2}$ vs. packet envelope group speed **$v_g = \frac{d\omega}{dk} = \frac{p}{m} = v_{\text{class}}$**.
- Flexural beam twin ($\omega \propto k^2$): free Gaussian spot widens inexorably as:
  $$\Delta x(t) = \sigma_0\sqrt{1 + \left(\frac{\hbar t}{2m\sigma_0^2}\right)^2}$$
- **$5\text{ nm}$ Electron vs. $\text{Ga}^+$ Ion ($10\text{ ps}$ flight):** Electron blasts out from $5\text{ nm}$ to $\mathbf{115.9\text{ nm}}$, while heavy $\text{Ga}^+$ stays **$5.0000001\text{ nm}$**!

---

## Slide 11: Physics Integrity — Conceptual Video vs. Exact Solver
- **Google Flow Clips (`media/flow_videos/`):** Stylized visual analogies illustrate thresholds, slit collapse, and wave packets—not raw PDE grids.
- **Exact NumPy / FFT Lab (`web/lesson_qm_01.html`):** Computes exact $\lvert\psi_1+\psi_2\rvert^2$ visibility sweeps and discrete FFT packet normalization $\int\lvert\psi\rvert^2 dx = 1$.

---

## Slide 12: Common Pitfalls & Quick-Reference Summary
- **Cutoff fallacy:** Higher sub-cutoff wattage still releases $0$ electrons.
- **Observer myth:** Physical environmental entanglement ($\langle\text{det}_1\vert\text{det}_2\rangle = 0$), not human minds, kills fringes.
- **Recoil myth:** Uncertainty $\Delta x\,\Delta p \ge \hbar/2$ is wave kinematics inside the state itself *before* any measurement.

---

## Slide 13: Practice & Bridge to Lesson 2.2 (Stern–Gerlach Spin-1/2)
- **Self-Check Mastery (`lesson_01_wave_particle_duality_double_slit.md`):** Cesium UV stopping voltage, thermal-neutron steel Bragg diffractometer, unbalanced slits, and $10\text{ ps}$ e-beam dispersion.
- **Next Lesson (`lesson_qm_02.html`):** Enter Leonard Susskind and Allan Adams's **Stern–Gerlach discrete spin-1/2 laboratory**—the physical two-state basis of every quantum bit!
