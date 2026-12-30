---
marp: true
theme: default
paginate: true
math: katex
---

# Module 2, Lesson 2.6: Perturbation Theory, Coherent States & Bloch Bands
**Stanford EE 222 / EE 223 · MIT 8.04 / 8.05**
*Structural eigenvalue sensitivity, swinging Gaussians, and metamaterial band gaps*

---

## Slide 1: Basic Algebra Warm-Up — Real Imperfect Systems
- Textbook wells & harmonic chains rarely match perturbed real parts identically
- Rayleigh sensitivity $\delta \lambda_n \approx \boldsymbol{\phi}_n^T \delta\mathbf{K}\,\boldsymbol{\phi}_n$ updates eigenvalues without re-meshing!
- Superposing stationary Fock rungs yields a swinging classical-like wavepacket

---

## Slide 2: Worked Example 1 — 2-DOF Coupling & Level Repulsion
- $\hat{H}_0 = \text{diag}(1, 5)$, off-diagonal coupling $\hat{H}'_{12} = 0.4$
- $E_1^{(1)} = 0$; $E_1^{(2)} = \frac{0.4^2}{1 - 5} = \mathbf{-0.0400} \implies E_1^{\text{PT2}} = \mathbf{0.9600}$
- Exact eigenvalue: $3 - \sqrt{4.16} = \mathbf{0.96039}$ ($99.96\%$ accurate, negative level repulsion!)

---

## Slide 3: Rayleigh–Schrödinger Perturbation Equations
- First-order: $E_n^{(1)} = \langle n^{(0)}|\hat{H}'|n^{(0)}\rangle$
- Second-order: $E_n^{(2)} = \sum_{m\neq n} \frac{|\langle m^{(0)}|\hat{H}'|n^{(0)}\rangle|^2}{E_n^{(0)} - E_m^{(0)}}$
- Watch the denominator: degenerate $E_m^{(0)} = E_n^{(0)}$ requires subspace diagonalization!

---

## Slide 4: Worked Example 2 — Half-Well Step Barrier (Project 1B Check)
- Step barrier $V_0 = 0.4 E_1^{(0)}$ on $[0, L/2]$ shifts ground state by $E_1^{(1)} = +0.2000 E_1^{(0)}$
- 2nd-order mode tilt subtracts $-0.0100 \implies \mathbf{1.19000\,E_1^{(0)}}$
- Matches exact $30$-mode matrix diagonalization ($\mathbf{1.19003\,E_1^{(0)}}$) to $0.0024\%$!

---

## Slide 5: QHO Coherent States $\hat{a}|\alpha\rangle = \alpha|\alpha\rangle$
- Eigenstate of non-Hermitian lowering operator $\hat{a}$ for any $\alpha \in \mathbb{C}$
- Fock expansion: $|\alpha\rangle = e^{-|\alpha|^2/2}\sum_{n=0}^\infty \frac{\alpha^n}{\sqrt{n!}}|n\rangle$
- Energy occupancy follows exact Poisson odds $P(n) = e^{-|\alpha|^2}\frac{|\alpha|^{2n}}{n!}$

---

## Slide 6: Worked Example 3 — Classical Spring Limit ($\alpha = 2$)
- Mean excitation $\langle\hat{n}\rangle = |\alpha|^2 = \mathbf{4}$, spread $\Delta n = |\alpha| = \mathbf{2}$
- $P(0) = e^{-4} = \mathbf{1.83\%}$, $P(3) = P(4) = \mathbf{19.54\%}$
- Centroid $\langle\hat{x}(t)\rangle = \sqrt{\frac{2\hbar}{m\omega}}|\alpha|\cos(\omega t - \phi_0)$ with constant $\Delta x\Delta p = \hbar/2$!

---

## Slide 7: Periodic Potentials & Bloch's Theorem
- Lattice invariance $V(x + a) = V(x) \implies [\hat{H}, \hat{T}_a] = 0$
- Simultaneous eigenmodes obey $\psi_k(x + a) = e^{ika}\psi_k(x)$ ($\psi_k = e^{ikx}u_k(x)$)
- Spatial Floquet waves inside the First Brillouin Zone $k \in [-\pi/a, +\pi/a]$

---

## Slide 8: Origin of Band Gaps & Phononic Metamaterials
- At $k = \pm \pi/a$, Bragg reflection creates $\cos(\pi x/a)$ (low $E$) vs. $\sin(\pi x/a)$ (high $E$) standing waves
- Splitting $\Delta E_{\text{gap}} = 2|V_G|$ forbids propagation completely
- ME bridge: periodic alternating-stiffness spring chains creating vibration stop-bands!

---

## Slide 9: Worked Example 4 — Tight-Binding & Kronig–Penney Bands
- Tight-binding dispersion $E(k) = E_0 - 2t\cos(ka)$ ($E_0 = 5\,\text{eV}, t = 1.2\,\text{eV}$): spans $[2.6, 7.4]\,\text{eV}$, bandwidth $4t = \mathbf{4.8\,\text{eV}}$
- Effective mass $m^* = \hbar^2/(2ta^2)$ near $k = 0$
- Kronig–Penney ($P_0 = 2.5$) opens exact gap from $9.87$ to $17.76$ ($\Delta = \mathbf{7.89}$)

---

## Slide 10: Metals vs. Semiconductors vs. Insulators
- Combine **Pauli Exclusion ($2$ spins/state)** with **Bloch Bands**:
- Half-filled band $\implies$ Metal; Full valence band + small gap ($\sim 1.1\,\text{eV}$ Si) $\implies$ Semiconductor; Wide gap ($\gtrsim 4\,\text{eV}$) $\implies$ Insulator

---

## Slide 11: Live Coherent Wavepacket & Band-Gap Explorer
- Compare stationary Fock $|n\rangle$ vs. oscillating Coherent $|\alpha\rangle$ Gaussian packet
- Sweep lattice barrier strength $P_0$ in `web/lesson_qm_06.html` to watch the Bragg stop-band open!

---

## Slide 12: Pitfalls to Avoid
- Never divide by $E_n^{(0)} - E_m^{(0)} = 0$: diagonalize inside degenerate blocks first
- Stationary Fock $|n\rangle$ has $\langle x\rangle \equiv 0$; classical swinging comes from $|\alpha\rangle$
- Perfect crystals conduct freely—resistance comes from phonons and defects, not ion cores

---

## Slide 13: Module 2 Complete! Next: Module 3 (Qubits & Circuits)
- Module 2 spanned Double-Slit & Stern–Gerlach through Schrödinger, Hydrogen, Pauli & Solid Bands
- Next: Quiz 2.6, then Module 3 (`web/lesson_05.html`: Bloch Sphere, Entanglement, NISQ & Quantum Walks)!
