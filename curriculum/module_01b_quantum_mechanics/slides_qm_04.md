---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 2, Lesson 4: Tunneling, Harmonic Oscillator & Qubits
### Shankar Tunneling + Susskind Ladder Operators $\to$ Superconducting Transmons

- **Big Idea:** Finite-barrier evanescent tails leak across thin barriers via **quantum tunneling** ($T \propto e^{-2\kappa a}$), while adding Josephson junction nonlinearity to a **harmonic oscillator** builds controllable superconducting **transmon qubits**!
- **ME Bridge:** Lossless impedance wave scattering ($R+T=1$), linear $k = m\omega^2$ mass–spring oscillators, and softening Duffing springs ($kx - \beta x^3$).

---

## Slide 2: Rectangular Barrier Boundary Matching ($R + T = 1$)
For incident wave ($e^{ikx} + r e^{-ikx}$), interior barrier ($C e^{-\kappa x} + D e^{+\kappa x}$), and transmitted wave ($t e^{ikx}$), matching $\psi$ and $\psi'$ cleanly at $x = 0, a$ yields exact transmission:
$$T = \left[1 + \frac{V_0^2\sinh^2(\kappa a)}{4E(V_0 - E)}\right]^{-1} \;\xrightarrow{\kappa a \gg 1}\; \frac{16 E(V_0 - E)}{V_0^2}\, e^{-2\kappa a}$$
- Unitary Hermiticity preserves probability flux identically: **$R + T = \lvert r\rvert^2 + \lvert t\rvert^2 = 1$**!

---

## Slide 3: Wavepacket Tunneling & Exponential Thickness Cliff

`<!-- FLOW_VISUAL: Quantum Wavepacket Tunneling Across Thin Barrier | Duration: 8s | Conceptual visualization showing an incoming cyan Gaussian wavepacket splitting at a thin amber barrier into a large reflected wave, exponentially decaying interior amplitude, and small transmitted wavepacket -->`

- **Worked $V_0 = 2E \implies T = \text{sech}^2(\kappa a)$:**
  - $\kappa a = 2.0 \implies T \approx \mathbf{7.07\%}$ ($R \approx 92.93\%$).
  - Double width $\kappa a = 4.0 \implies T \approx \mathbf{0.134\%}$ ($>52\times$ transmission drop!).
- **$0.8\text{ nm}$ Al$_2$O$_3$ Gate ($E=1\text{ eV}, V_0=4\text{ eV}$):** $\kappa a \approx 7.10 \implies T_{\text{exact}} = 2.043 \times 10^{-6}$ (thick approximation agrees within $0.2\%$!).

---

## Slide 4: WKB Curved Barriers, Alpha Decay & Scanning Tunneling Microscopy

`<!-- FLOW_VISUAL: STM Scanning Tunneling Microscope Gap Sensitivity | Duration: 8s | Conceptual visualization showing an atomically sharp conductive tip scanning across crystal atoms where tiny angstrom gap changes amplify exponential electron tunneling current -->`

- Smooth barrier transmission: $T_{\text{WKB}} \approx \exp\!\left(-2\int_{x_1}^{x_2}\frac{\sqrt{2m(V(x)-E)}}{\hbar}\,dx\right)$.
- **STM Gap Sensitivity ($\phi = 4.5\text{ eV} \implies \kappa \approx 10.87\text{ nm}^{-1}$):**
  Shrinking tip-sample gap from $0.60\text{ nm}$ down by $1.5\text{ \AA}$ boosts tunneling current $I/I_0 = e^{+2(10.87)(0.15)} \approx \mathbf{26.1\times}$!

---

## Slide 5: Algebraic Harmonic Oscillator ($\hat{a}, \hat{a}^\dagger$ Factorization)
Rewrite mechanical spring $\hat{H} = \frac{\hat{p}^2}{2m} + \frac{1}{2}m\omega^2\hat{x}^2$ using dimensionless ladder operators ($\bigl[\hat{a}, \hat{a}^\dagger\bigr] = 1$):
$$\hat{a} = \sqrt{\frac{m\omega}{2\hbar}}\left(\hat{x} + \frac{i\hat{p}}{m\omega}\right), \qquad \hat{H} = \hbar\omega\left(\hat{a}^\dagger\hat{a} + \frac{1}{2}\right) \implies E_n = \hbar\omega\!\left(n + \frac{1}{2}\right)$$
- Positivity $\lVert\hat{a}\lvert n\rangle\rVert^2 = n \ge 0$ forces bottom rung $\hat{a}\lvert 0\rangle = 0$ ($E_0 = \frac{1}{2}\hbar\omega > 0$) and integer ladder $n = 0,1,2\dots$!

---

## Slide 6: Hermite Wavefunctions ($\psi_0, \psi_1, \psi_2$) & Virial Equipartition
- Solving $\hat{a}\psi_0 = 0$ yields Gaussian $\psi_0(x) = (\pi x_{\text{zpf}}^2)^{-1/4} e^{-x^2/(2x_{\text{zpf}}^2)}$ ($x_{\text{zpf}} = \sqrt{\hbar/(m\omega)}$).
- **Exact ladder spreads:** $\langle\hat{x}^2\rangle_n = \frac{\hbar}{2m\omega}(2n+1)$, $\langle\hat{p}^2\rangle_n = \frac{m\omega\hbar}{2}(2n+1) \implies$ **Virial $\langle K\rangle = \langle V\rangle = \frac{1}{2}E_n$**.
- Ground state **saturates Heisenberg equality**: $\Delta x_0\,\Delta p_0 = \frac{\hbar}{2}$; $\psi_2$ carries symmetric nodes at $\pm x_{\text{zpf}}/\sqrt{2}$!

---

## Slide 7: Ladder Coherent Sloshing & The Equal-Rung Qubit Trap
- **Superposition $\frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$:** Zero-integral ladder computation gives centroid $\langle\hat{x}(t)\rangle = \sqrt{\frac{\hbar}{2m\omega}}\cos(\omega t)$ oscillating cleanly at classical frequency $\omega$!
- **Why Linear Springs Fail as Qubits:** Rung gaps are identically $\hbar\omega$ everywhere ($\omega_{01} = \omega_{12} = \dots$). Any microwave drive at $\omega_{01}$ cascades uncontrollably $\lvert 0\rangle \to \lvert 1\rangle \to \lvert 2\rangle \to \lvert 3\rangle\dots$!

---

## Slide 8: Josephson Nonlinearity $\to$ Transmon Cosine Well & Anharmonicity

`<!-- FLOW_VISUAL: Linear QHO vs Anharmonic Josephson Transmon Qubit | Duration: 8s | Conceptual visualization contrasting equally spaced parabolic QHO rungs against an anharmonic Josephson cosine well with unequal 0->1 and 1->2 spacing isolating a superconducting qubit -->`

- Replace linear inductor with a superconducting **Josephson tunnel junction** ($E_J$, charging energy $E_C$, superconducting phase $\varphi$):
  $$V(\varphi) = -E_J\cos\varphi \approx -E_J + \frac{1}{2}E_J\varphi^2 - \frac{1}{24}E_J\varphi^4$$
- Quartic softening perturbation gives $\Delta E_n^{(1)} = -\frac{E_C}{12}(6n^2 + 6n + 3) \implies$ **$\alpha_{\text{anh}} = \hbar\omega_{12} - \hbar\omega_{01} \approx -E_C$**!

---

## Slide 9: Cryogenic Transmon Design Numbers & Fourier Pulse Speed Limit
- **Transmon Chip ($E_J/h = 15\text{ GHz}, E_C/h = 250\text{ MHz}$):**
  - Plasma $f_p \approx 5.477\text{ GHz}$, qubit $f_{01} = \mathbf{5.227\text{ GHz}}$, leaky $f_{12} = \mathbf{4.977\text{ GHz}}$ ($\alpha = -250\text{ MHz}$).
- **Why Dilution Fridges ($15\text{ mK}$ vs. $4.2\text{ K}$)?** At $T = 4.2\text{ K}$, $e^{-hf_{01}/(k_B T)} \approx 0.93$ (thermally scrambled!); at $T = 15\text{ mK}$, thermal excitation drops to **$1.9 \times 10^{-9}$**!
- **Fourier Gate Speed Wall:** A $1.5\text{ ns}$ pulse spans $\Delta f \sim 667\text{ MHz} > \lvert\alpha\rvert/h$, exciting $\lvert 2\rangle$! Real gates use $\sim 15\text{ ns}$ shaped DRAG pulses!

---

## Slide 10: Physics Integrity — Conceptual Video vs. Crank–Nicolson TDSE Solver
- **Google Flow Clips (`media/flow_videos/`):** Animate tunneling splitting, atomic STM tip current sensitivity, and parabolic-vs-cosine ladder softening conceptually.
- **Exact Integrators (`web/lesson_qm_04.html`):** Run live Crank–Nicolson TDSE packet tunneling + exact cosine matrix diagonalization verifying $R + T = 1$ and exact $E_1-E_0 \neq E_2-E_1$.

---

## Slide 11: Module 2 Complete — Core Equations Summary
- **Duality & Uncertainty:** $K_{\max} = hf - \phi$, $\Delta\lambda = \lambda_C(1-\cos\theta)$, $\lambda = h/p$, $\Delta x\,\Delta p \ge \hbar/2$.
- **Spin-1/2 & Schrödinger PDE:** $P(+,\theta) = \cos^2(\theta/2)$, $\omega_0 = \gamma B_0$, $\partial_t\rho + \partial_x J = 0$, $E_n^{\text{box}} \propto n^2$.
- **Tunneling & Qubit Hardware:** $T \approx \frac{16E(V_0-E)}{V_0^2}e^{-2\kappa a}$, $\hat{H}_{\text{QHO}} = \hbar\omega(\hat{a}^\dagger\hat{a} + \frac{1}{2})$, $\alpha_{\text{anh}} \approx -E_C$.

---

## Slide 12: Common Pitfalls Check
- **Negative-K Myth:** Tunneling particles never travel inside a barrier with measurable negative kinetic energy.
- **Linear-Drop Trap:** Doubling barrier width *squares* the small transmission factor rather than halving it.
- **QHO Qubit Trap:** Linear oscillators lack selectivity unless anharmonic nonlinearity detunes $\omega_{12}$ from $\omega_{01}$.

---

## Slide 13: Module 2 Complete — Proceed to Module 3 (`lesson_05.html`)!
- **Quiz & Project:** Complete `quiz_qm_04.json` and run `projects/project_01b_quantum_mechanics_waves_and_spin/` to generate exact Matplotlib & NumPy plots.
- **Onward to Module 3:** You now understand *physical* quantum mechanics from double slits to transmons — step into **Lesson 3.1 (`lesson_05.html`): The Bloch Sphere & Universal Quantum Gates**!
