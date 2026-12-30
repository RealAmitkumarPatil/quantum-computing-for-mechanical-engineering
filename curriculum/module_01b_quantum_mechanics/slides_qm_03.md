---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 2, Lesson 3: The Schrödinger Equation & Potential Wells
### Shankar Yale PHYS 201 (Lectures 21–24) Mapped to Continuum Wave Mechanics

- **Big Idea:** Continuous wavefunctions $\psi(x,t)$ obey a lossless wave PDE—the **Time-Dependent Schrödinger Equation**—enforcing fluid continuity ($\partial_t\rho + \partial_x J = 0$), Ehrenfest's Newtonian average laws, and standing beam-like bound modes!
- **ME Bridge:** 1D fluid mass conservation, pinned taut strings & Euler–Bernoulli beams, 2D square Chladni plates, and compliant spring foundations.

---

## Slide 2: Continuous Space Bra-Kets & Hermitian Momentum Operator
- Normalization & inner product: $\int_{-\infty}^{+\infty}\lvert\psi(x,t)\rvert^2 dx = 1$, $\langle\phi\vert\psi\rangle = \int \phi^*(x)\psi(x)\,dx$.
- Spatial differential operators: $\hat{x}\psi = x\psi$, $\hat{p}\psi = -i\hbar\frac{\partial\psi}{\partial x}$.
- Check plane wave: $\hat{p}(e^{ikx}) = -i\hbar(ik e^{ikx}) = \hbar k\,e^{ikx}$; integration by parts confirms $\hat{p}^\dagger = \hat{p}$!

---

## Slide 3: Exact Three-Line Proof of $[\hat{x}, \hat{p}] = i\hbar$
Apply $(\hat{x}\hat{p} - \hat{p}\hat{x})\psi(x)$ cleanly via Leibniz product rule:
1. $\hat{x}\hat{p}\,\psi = -i\hbar x\psi'$
2. $\hat{p}\hat{x}\,\psi = -i\hbar(x\psi)' = -i\hbar\psi - i\hbar x\psi'$
3. **Subtract:** $[\hat{x}, \hat{p}]\psi = \mathbf{+i\hbar\,\psi} \implies \Delta x\,\Delta p \ge \frac{\hbar}{2}$ via Robertson inequality for *every* $\psi(x)$!

---

## Slide 4: TDSE & Fluid Mass Conservation Continuity ($\partial_t\rho + \partial_x J = 0$)
$$i\hbar\frac{\partial\psi(x,t)}{\partial t} = \left(-\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2} + V(x)\right)\psi(x,t) \implies \frac{\partial\rho}{\partial t} + \frac{\partial J}{\partial x} = 0$$
- Probability density $\rho = \lvert\psi\rvert^2$ and probability current $J = \frac{\hbar}{m}\,\text{Im}(\psi^*\frac{\partial\psi}{\partial x})$.
- **Continuum Twin:** 1D compressible fluid mass balance $\partial_t\rho + \partial_x(\rho u) = 0$ — unitary $e^{-iHt/\hbar}$ swaps heat diffusion's real decay constant for $i\hbar/(2m)$, conserving norm $1$ forever!
- **Traveling vs. Standing Check:** $A e^{i(kx-\omega t)} \implies J = \rho v_{\text{class}}$; $\cos(kx)e^{-i\omega t} \implies J \equiv 0$.

---

## Slide 5: Ehrenfest's Theorem — Recovering Newton's $F = m\ddot{x}$
Using Heisenberg's expectation rate $\frac{d}{dt}\langle\hat{A}\rangle = \frac{i}{\hbar}\langle[\hat{H}, \hat{A}]\rangle$:
$$\frac{d\langle\hat{x}\rangle}{dt} = \frac{\langle\hat{p}\rangle}{m}, \qquad \frac{d\langle\hat{p}\rangle}{dt} = \left\langle -\frac{dV(\hat{x})}{dx}\right\rangle = \langle F(\hat{x})\rangle$$
- Narrow macroscopic wavepacket centroids track exact Newtonian mechanics ($F = m\ddot{\langle x\rangle}$).
- Harmonic well $V = \frac{1}{2}m\omega^2 x^2$ obeys $\ddot{\langle x\rangle} = -\omega^2\langle x\rangle$ **EXACTLY** for every quantum state!

---

## Slide 6: Separation of Variables & Two-Mode Sloshing Current ($J \neq 0$)

`<!-- FLOW_VISUAL: Probability Current and Two-Mode Quantum Sloshing | Duration: 8s | Conceptual visualization showing a frozen stationary n=1 probability density beside a superposed n=1+2 state sloshing back and forth at beat frequency (E2-E1)/hbar with flowing probability current arrows J -->`

- **Stationary Eigenstate ($\phi_n(x)e^{-iE_n t/\hbar}$):** Density $\lvert\phi_n\rvert^2$ is static ($J = 0$).
- **Two-Mode Superposition ($\frac{1}{\sqrt{2}}(\phi_1 + \phi_2)$):** Cross-phase $e^{-i\omega_{21} t}$ sloshes centroid $\langle x(t)\rangle = \frac{L}{2} - \frac{16L}{9\pi^2}\cos(3E_1 t/\hbar)$ with center current $J(L/2, t) = \frac{2\pi\hbar}{mL^2}\sin(\omega_{21}t)$!

---

## Slide 7: 1D Infinite Square Well ($\phi_n, E_n$) vs. Pinned Beams & Strings

`<!-- FLOW_VISUAL: Infinite Square Well Modes vs Vibrating String | Duration: 8s | Conceptual visualization pairing a pinned mechanical string in harmonics n=1, 2, 3 beside an infinite potential well showing standing wavefunctions phi_n, nodes, and quadratic 1:4:9 energy rungs -->`

- Rigid boundary conditions $\phi(0)=\phi(L)=0$ enforce standing harmonics:
  $$\phi_n(x) = \sqrt{\frac{2}{L}}\sin\!\left(\frac{n\pi x}{L}\right), \qquad E_n = \frac{n^2\pi^2\hbar^2}{2mL^2} \quad (1 : 4 : 9 : 16)$$
- **Zero-point curvature ($E_1 > 0$):** $n=0$ yields $\phi_0 \equiv 0$ (unnormalizable), forcing irreducible motion!

---

## Slide 8: Ground-State Center Pinch ($81.83\%$) & 2D Membrane Degeneracy
- **1D Center Half $[L/4, 3L/4]$ ($n=1$):** $P = \frac{1}{2} + \frac{1}{\pi} \approx \mathbf{81.83\%}$ vs. uniform classical $50\%$ ($n\to\infty$ returns cleanly to $50\%$!).
- **2D Square Box / Pinned Plate $[0, L]^2$:** $E_{n_x, n_y} = E_1(n_x^2 + n_y^2)$:
  - Symmetry degeneracy at $(2,1)$ and $(1,2)$ ($E = 5E_1$), matching Chladni vibration patterns!
  - Accidental $3$-fold degeneracy at $(5,5), (7,1), (1,7)$ ($E = 50E_1$).

---

## Slide 9: Finite Potential Well — Evanescent Tails & Compliant Mounts

`<!-- FLOW_VISUAL: Finite Well Evanescent Tails Inside Walls | Duration: 8s | Conceptual visualization contrasting a pinned zero-at-wall infinite box wavefunction against a finite well where exponential evanescent tails bleed softly into both shaded potential walls -->`

- Inside finite walls ($\lvert x\rvert > a$, $V_0 > E$): curvature flips to $\phi'' = +\kappa^2\phi \implies \phi_{\text{wall}} \propto e^{-\kappa\lvert x\rvert}$.
- Continuity of BOTH $\phi$ and $\phi'$ lets amplitude bleed into walls, stretching effective wavelength and lowering $E_{1,\text{finite}} < E_{1,\text{inf}}$ (just like compliant spring mounts lower beam frequency!).

---

## Slide 10: Finite Well Transcendental Eigenvalue Solution ($z_0 = 2.0$ & GaAs Well)
Matching slope/value at $x = a$ gives even-mode root equation with well strength $z_0 = \frac{a}{\hbar}\sqrt{2mV_0}$ and $u = ka$:
$$u\tan(u) = \sqrt{z_0^2 - u^2}, \qquad N_{\text{bound}} = \left\lceil \frac{2 z_0}{\pi} \right\rceil$$
- **Worked $z_0 = 2.0$:** $N_{\text{bound}} = 2$ modes; ground root $u_1 \approx \mathbf{1.0299\text{ rad}} < \pi/2 \implies E_1/E_{1,\text{inf}} \approx \mathbf{43.0\%}$ ($1/\kappa \approx 0.58a$ penetration)!
- **GaAs/AlGaAs $10\text{ nm}$ Well ($V_0 = 0.30\text{ eV}$):** $z_0 \approx 3.63 \implies 3$ bound levels ($E_1 \approx 34.2\text{ meV}$, wall penetration $1/\kappa \approx 1.46\text{ nm}$).

---

## Slide 11: Physics Integrity — Stylized Animation vs. SciPy Eigen-Solver
- **Google Flow Clips (`media/flow_videos/`):** Illustrate stationary vs. sloshing probabilities, vibrating string modes, and wall bleed visually.
- **Exact SciPy Solver (`web/lesson_qm_03.html`):** Diagonalizes exact symmetric tridiagonal finite-difference Hamiltonians verifying $\int\lvert\phi_n\rvert^2 dx = 1$ and $\partial_t\rho + \partial_x J = 0$.

---

## Slide 12: Common Pitfalls & Quick-Reference Summary
- **Stationary $\neq$ Motionless:** $\lvert\psi_n\rvert^2$ is static ($J=0$), yet kinetic energy $E_n > 0$!
- **Finite Kink Myth:** Only infinite steps let $\phi'$ kink; finite steps preserve continuous $\phi$ and $\phi'$ with exponential tails.
- **Frequency Shift:** Compliant finite walls ALWAYS *lower* $E_1$ below the rigid infinite box floor.

---

## Slide 13: Practice & Bridge to Lesson 2.4 (Tunneling, QHO & Qubits)
- **Self-Check Mastery (`lesson_03_schrodinger_equation_and_wells.md`):** Traveling vs. standing $J$, two-mode slosh turnaround $t_{\text{rev}} = \pi\hbar/(3E_1)$, algebraic Ehrenfest proof, and GaAs quantum well solver.
- **Next Lesson (`lesson_qm_04.html`):** Shrink a finite wall until evanescent tails exit the far side (**Quantum Tunneling**), factor Dirac's **Harmonic Oscillator**, and build a real **Transmon Qubit**!
