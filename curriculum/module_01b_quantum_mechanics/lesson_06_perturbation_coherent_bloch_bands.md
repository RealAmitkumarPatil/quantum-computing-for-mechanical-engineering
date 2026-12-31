# Module 2, Lesson 6: Perturbation Theory, Coherent States & Periodic Bloch Bands

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 2 — Quantum Mechanics Core (Experiments, Spin-1/2, Schrödinger, 3D Atoms & Solids)  
**Estimated Reading & Problem Time:** 75–90 minutes  
**University Alignment:** Stanford EE 222 & EE 223 (David A.B. Miller), MIT 8.04 & 8.05 (Zwiebach)  
**Paired Interactive Lab:** `web/lesson_qm_06.html` (`Coherent State Wavepacket & Bloch Band-Gap Lab`)

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Derive **non-degenerate Rayleigh–Schrödinger time-independent perturbation theory** to first and second order ($E_n^{(1)} = \langle n^{(0)}\rvert \hat{H}'\lvert n^{(0)}\rangle$, $E_n^{(2)} = \sum_{m\neq n} \frac{\lvert\langle m^{(0)}\rvert \hat{H}'\lvert n^{(0)}\rangle\rvert^2}{E_n^{(0)} - E_m^{(0)}}$), connecting both formulas directly to **structural stiffness eigenvalue sensitivity** ($\delta\mathbf{K}$) and noticing when degenerate perturbation theory is required.
2. Construct **Quantum Harmonic Oscillator Coherent States** ($\hat{a}\lvert\alpha\rangle = \alpha\lvert\alpha\rangle$), verify their **Poisson Fock-number statistics** $P(n) = e^{-\lvert\alpha\rvert^2}\lvert\alpha\rvert^{2n}/n!$, and show how coherent states recover a classical swinging pendulum's oscillating minimum-uncertainty wavepacket ($\Delta x\,\Delta p = \hbar/2$).
3. Prove **Bloch's Theorem** ($\psi_k(x + a) = e^{ika}\psi_k(x)$) for periodic crystal potentials $V(x + a) = V(x)$ using lattice translation operators that commute with $\hat{H}$.
4. Compute **periodic lattice band dispersion** in both the tight-binding limit ($E(k) = E_0 - 2t\cos(ka)$) and the Kronig–Penney periodic barrier model, bridging **Brillouin zone Bragg band gaps** directly to **1D phononic metamaterial stop-bands** and conductors vs. semiconductors vs. insulators.

---

## 0. Basic Algebra Warm-Up: Slightly Asymmetric Springs & Periodic Bridges

Almost no real mechanical engineering system or quantum semiconductor has a pure textbook equation with an exact closed-form answer. Maybe a beam carries a tiny concentrated sensor mass $\delta m$ near midspan, or a crystal lattice has slight periodic corrugation $V_0 \cos(2\pi x / a)$ rather than a flat free space.

Notice two remarkably clean engineering tricks that run across both mechanical vibrations and **Stanford EE 222/223**:
1. **Sensitivity Expansion ($\delta \lambda = \boldsymbol{\phi}^T \delta\mathbf{K}\,\boldsymbol{\phi}$):** If you add a small stiffness perturbation $\delta\mathbf{K}$ to a normalized vibration mode $\boldsymbol{\phi}_n$, you do **not** have to re-assemble and factor the whole $10^6$-DOF finite element mesh just to estimate the new frequency! First-order Rayleigh sensitivity multiplies $\boldsymbol{\phi}_n^T\,\delta\mathbf{K}\,\boldsymbol{\phi}_n$ directly.
2. **Coherent Pendulums vs. Stationary Modes:** A pure quantum harmonic oscillator eigenstate $\lvert n\rangle$ has mean position $\langle x\rangle = 0$ forever—it never swings back and forth like a classical mass on a spring! Superposing Fock rungs with exact Poisson weights builds a **coherent state** $\lvert\alpha\rangle$ whose center oscillates at $x_0\cos(\omega t)$ cleanly at the Heisenberg floor.

### 0.1 Worked Example 1: Structural Stiffness Perturbation vs. Exact Diagonalization

Consider a simple 2-DOF vibration / two-state quantum system whose unperturbed diagonal Hamiltonian (in units of $E_0$) is $\hat{H}_0 = \begin{bmatrix} 1 & 0 \\ 0 & 5 \end{bmatrix}$ ($E_1^{(0)} = 1$, $E_2^{(0)} = 5$), perturbed by weak off-diagonal modal coupling $\hat{H}' = \begin{bmatrix} 0 & 0.4 \\ 0.4 & 0 \end{bmatrix}$. Compute the ground-state energy to 1st and 2nd order and compare with the exact $2\times 2$ eigenvalue:

1. **First-Order Shift ($E_1^{(1)} = \langle 1\rvert \hat{H}'\lvert 1\rangle$):**
   $$E_1^{(1)} = H'_{11} = \mathbf{0}$$
   *(Off-diagonal coupling produces zero first-order shift—just like symmetric cross-stiffness between orthogonal uncoupled modes!)*
2. **Second-Order Shift ($E_1^{(2)} = \frac{\lvert H'_{21}\rvert^2}{E_1^{(0)} - E_2^{(0)}}$):**
   $$E_1^{(2)} = \frac{(0.4)^2}{1 - 5} = \frac{0.16}{-4} = \mathbf{-0.0400} \implies E_1 \approx 1 + 0 - 0.0400 = \mathbf{0.9600}$$
3. **Exact $2\times 2$ Eigenvalue Check:** Solving $\det(\hat{H}_0 + \hat{H}' - \lambda I) = (1-\lambda)(5-\lambda) - 0.16 = 0$ yields $\lambda_- = 3 - \sqrt{4.16} \approx \mathbf{0.96039}$—2nd-order perturbation hits **99.96% accuracy** in two lines of arithmetic! Notice also that $E_1^{(2)}$ is **strictly negative** for any ground state: level repulsion pushes the lower level down and the upper level up!

---

## 1. Time-Independent Perturbation Theory (Rayleigh–Schrödinger)

Suppose we know the exact unperturbed orthonormal eigenmodes $\hat{H}_0\lvert n^{(0)}\rangle = E_n^{(0)}\lvert n^{(0)}\rangle$, and we switch on a small dimensionless expansion $\hat{H}(\lambda) = \hat{H}_0 + \lambda \hat{H}'$ with $\lambda \in [0, 1]$. Expand both eigenvalue and eigenstate in powers of $\lambda$:

$$E_n = E_n^{(0)} + \lambda E_n^{(1)} + \lambda^2 E_n^{(2)} + \dots, \qquad \lvert n\rangle = \lvert n^{(0)}\rangle + \lambda\lvert n^{(1)}\rangle + \lambda^2\lvert n^{(2)}\rangle + \dots$$

Substitute both series into $(\hat{H}_0 + \lambda \hat{H}')\lvert n\rangle = E_n\lvert n\rangle$ and collect powers of $\lambda^1$:

$$(\hat{H}_0 - E_n^{(0)})\lvert n^{(1)}\rangle + (\hat{H}' - E_n^{(1)})\lvert n^{(0)}\rangle = 0$$

Project onto $\langle n^{(0)}\rvert$ (where $\langle n^{(0)}\rvert(\hat{H}_0 - E_n^{(0)}) = 0$) to isolate $E_n^{(1)}$, and project onto $\langle m^{(0)}\rvert$ ($m \neq n$) to obtain the first-order mode mixing coefficients:

1. **At order $\lambda^1$ (First-Order Energy & Mode Mixing):**
   $$E_n^{(1)} = \langle n^{(0)}\rvert \hat{H}' \lvert n^{(0)}\rangle, \qquad \lvert n^{(1)}\rangle = \sum_{m \neq n}\frac{\langle m^{(0)}\rvert \hat{H}' \lvert n^{(0)}\rangle}{E_n^{(0)} - E_m^{(0)}}\lvert m^{(0)}\rangle$$
2. **At order $\lambda^2$ (Second-Order Level Repulsion):**
   $$E_n^{(2)} = \langle n^{(0)}\rvert \hat{H}' \lvert n^{(1)}\rangle = \sum_{m \neq n} \frac{\lvert\langle m^{(0)}\rvert \hat{H}' \lvert n^{(0)}\rangle\rvert^2}{E_n^{(0)} - E_m^{(0)}}$$

Look at **two crucial structural lessons** visible right inside those denominators $E_n^{(0)} - E_m^{(0)}$:
- **Level Repulsion:** Every state $m$ above $n$ ($E_m^{(0)} > E_n^{(0)}$) contributes a **negative** fraction, pushing $E_n$ downward, while every state below pushes $E_n$ upward. Neighboring energy eigenvalues *repel* when coupled!
- **When Non-Degenerate PT Breaks Down (Degenerate Splitting):** Look at $E_n^{(0)} - E_m^{(0)}$ in the denominator! If two unperturbed states share the same energy ($E_m^{(0)} = E_n^{(0)}$) AND $\langle m^{(0)}\rvert \hat{H}' \lvert n^{(0)}\rangle \neq 0$, the naive fraction divides by zero ($0/0$)! In that degenerate case (like $2s/2p$ Hydrogen Stark shift or symmetric 2-bar coupled beams), you **must first diagonalize the $2\times 2$ perturbation matrix $\hat{H}'$ directly inside the small degenerate subspace** before stepping outside it. For two equal unperturbed modes at energy $E_0$ coupled by off-diagonal stiffness $v$, the characteristic matrix $\begin{bmatrix} 0 & v \\ v & 0 \end{bmatrix}$ splits the degeneracy immediately into symmetric/antisymmetric eigenvalues $E_0 \pm v$ with stable eigenstates $\frac{1}{\sqrt{2}}(\lvert a\rangle \pm \lvert b\rangle)$—known across mechanical vibrations as **frequency veering and mode splitting** when two symmetric structural sub-assemblies couple weakly!

### 1.1 Worked Example 2: Half-Well Step Barrier in a 1D Quantum Wire (Verified in Project 1B)

Place a small constant step potential $V'(x) = V_0 = 0.4 E_1^{(0)}$ across the left half $x \in [0, L/2]$ of a 1D infinite square well ($E_n^{(0)} = n^2 E_1^{(0)}$):
- **First-Order Energy Shift:** By symmetry $\int_0^{L/2} \frac{2}{L}\sin^2(\pi x/L)\,dx = \frac{1}{2}$, half the $n=1$ probability sits on the step:
  $$E_1^{(1)} = 0.4 \times 0.5 = \mathbf{+0.2000\,E_1^{(0)}} \implies E_1^{(0)} + E_1^{(1)} = \mathbf{1.2000\,E_1^{(0)}}$$
- **Second-Order Shift:** Coupling from odd-to-even modes ($n=1 \to m = 2, 4, 6, \dots$) lowers the energy as the electron shifts slightly into the right-hand valley $[L/2, L]$! Check the dominant $m = 2$ matrix element directly by integration: $\langle 2\rvert V'\lvert 1\rangle = 2 V_0 \int_0^{1/2} \sin(2\pi x)\sin(\pi x)\,dx = \frac{4 V_0}{3\pi} \approx 0.1698\,E_1^{(0)}$, contributing $\frac{0.1698^2}{1 - 4} = -0.00961\,E_1^{(0)}$ (already $96\%$ of the full second-order shift!). Summing all terms in Python (`projects/project_01b_quantum_mechanics_waves_and_spin/university_extensions.py`) gives $E_1^{(2)} = \mathbf{-0.0100\,E_1^{(0)}}$, yielding:
  $$E_1^{\text{PT2}} = 1.2000 - 0.0100 = \mathbf{1.19000\,E_1^{(0)}} \quad\text{vs. exact matrix solve}\quad E_1^{\text{exact}} = \mathbf{1.19003\,E_1^{(0)}}$$

A discrepancy of just **$0.0024\%$**! Notice also how every term in second order automatically tilts the ground state $\psi_1(x)$ slightly away from the higher left-half barrier.

---

## 2. Quantum Harmonic Oscillator Coherent States $\lvert\alpha\rangle$: Bridging Back to Classical Springs

In Lesson 2.4, we solved the Quantum Harmonic Oscillator ($\hat{H} = \hbar\omega(\hat{a}^\dagger \hat{a} + \frac{1}{2})$) and saw that its stationary eigenstates $\lvert n\rangle$ stay fixed in shape with $\langle x\rangle = 0$ and $\langle p\rangle = 0$ forever—very unlike a macroscopic steel pendulum swinging smoothly side to side!

How does nature produce the classical swinging motion of a mechanical oscillator or laser beam from quantum mechanics? **Roy Glauber (Nobel Prize 2005)** and **Erwin Schrödinger** constructed **coherent states** $\lvert\alpha\rangle$—exact **right eigenstates of the non-Hermitian annihilation operator** $\hat{a}$:

$$\hat{a}\lvert\alpha\rangle = \alpha\lvert\alpha\rangle, \qquad \alpha = \lvert\alpha\rvert e^{i\phi_0} \in \mathbb{C}$$

Notice carefully: because $\hat{a}$ is **not** Hermitian ($\hat{a}^\dagger \neq \hat{a}$), its eigenvalue $\alpha$ can be **any complex number**! Expand $\lvert\alpha\rangle = \sum_{n=0}^\infty c_n \lvert n\rangle$ and apply $\hat{a}\lvert n\rangle = \sqrt{n}\lvert n-1\rangle$ cleanly:

$$\sum_{n=1}^\infty c_n \sqrt{n}\lvert n-1\rangle = \alpha \sum_{n=0}^\infty c_n \lvert n\rangle \implies c_n = \frac{\alpha}{\sqrt{n}}\,c_{n-1} = \frac{\alpha^n}{\sqrt{n!}}\,c_0$$

Enforcing $\sum_{n=0}^\infty \lvert c_n\rvert^2 = \lvert c_0\rvert^2 \sum_{n=0}^\infty \frac{\lvert\alpha\rvert^{2n}}{n!} = \lvert c_0\rvert^2 e^{\lvert\alpha\rvert^2} = 1$ yields Glauber's normalized expansion:

$$\lvert\alpha\rangle = e^{-\lvert\alpha\rvert^2 / 2}\sum_{n=0}^\infty \frac{\alpha^n}{\sqrt{n!}}\lvert n\rangle$$

### 2.1 Exact Physical Properties & Worked Example 3 ($\alpha = 2$)

Verify four astonishing properties of $\lvert\alpha\rangle$ immediately:
1. **Poisson Energy-Level Distribution:** Measuring Fock energy rung $n$ yields exact Poisson probabilities with mean rung $\langle\hat{n}\rangle = \langle\alpha\rvert \hat{a}^\dagger\hat{a}\lvert\alpha\rangle = \lvert\alpha\rvert^2$ and standard deviation $\Delta n = \lvert\alpha\rvert$:
   $$P(n) = \lvert c_n\rvert^2 = e^{-\lvert\alpha\rvert^2}\frac{\lvert\alpha\rvert^{2n}}{n!}$$
   Let us check **Worked Example 3** numerically for $\alpha = 2$ ($\langle\hat{n}\rangle = 4$):
   - $P(0) = e^{-4} \approx \mathbf{0.01832}$ ($1.83\%$ vacuum probability)
   - $P(3) = e^{-4}\frac{4^3}{6} = \frac{64}{6}e^{-4} \approx \mathbf{0.19537}$ ($19.54\%$)
   - $P(4) = e^{-4}\frac{4^4}{24} = \frac{256}{24}e^{-4} \approx \mathbf{0.19537}$ ($19.54\%$)! Notice how relative energy spread $\frac{\Delta E}{\langle E\rangle} = \frac{\lvert\alpha\rvert}{\lvert\alpha\rvert^2 + 1/2} \approx \frac{1}{\lvert\alpha\rvert} \to 0$ for $\lvert\alpha\rvert \gg 1$ as macroscopic amplitude grows ($\alpha = 10^{10}$ gives $10^{-10}$ relative jitter, i.e., $10^{-8}\% = 0.00000001\%$!).
2. **Time Evolution Preserves Coherence:** Multiplying each $\lvert n\rangle$ by $e^{-i(n + 1/2)\omega t}$ simply rotates $\alpha \mapsto \alpha(t) = \alpha e^{-i\omega t}$:
   $$\lvert\alpha(t)\rangle = e^{-i\omega t/2}\lvert \alpha e^{-i\omega t}\rangle$$
3. **Exact Classical Sinusoidal Motion:** Compute $\langle \hat{x}(t)\rangle = \sqrt{\frac{\hbar}{2m\omega}}\langle\alpha(t)\rvert(\hat{a} + \hat{a}^\dagger)\lvert\alpha(t)\rangle$ using $\langle\alpha(t)\rvert \hat{a} \lvert\alpha(t)\rangle = \alpha e^{-i\omega t}$ and $\langle\alpha(t)\rvert \hat{a}^\dagger \lvert\alpha(t)\rangle = \alpha^* e^{+i\omega t}$, whose sum equals $\alpha e^{-i\omega t} + \alpha^* e^{i\omega t} = 2\lvert\alpha\rvert\cos(\omega t - \phi_0)$:
   $$\langle\hat{x}(t)\rangle = \sqrt{\frac{2\hbar}{m\omega}}\,\lvert\alpha\rvert\cos(\omega t - \phi_0)$$
   The wavepacket centroid glides back and forth in the parabolic spring well **identically** to a classical spring-mass oscillator!
4. **Minimum Heisenberg Uncertainty at All Times:** $\Delta x(t)\Delta p(t) \equiv \frac{\hbar}{2}$—the Gaussian packet never spreads or disperses inside a harmonic well!

---

## 3. Periodic Potentials, Bloch's Theorem & Crystal Band Gaps

Why is copper an electrical conductor, silicon a semiconductor with a $1.1\,\text{eV}$ band gap, and diamond or quartz an insulator? **MIT 8.04** and **Stanford EE 223** derive the answer from the **1D periodic crystal lattice**: an array of atomic ion cores spaced by lattice constant $a$, creating a strictly periodic potential:

$$V(x + a) = V(x)$$

Define the discrete **lattice translation unitary operator** $\hat{T}_a$ shifting any wavefunction by one unit cell: $\hat{T}_a \psi(x) = \psi(x + a)$. Because $V(x + a) = V(x)$, shifting coordinates leaves $\hat{H}$ unchanged—meaning $[\hat{H}, \hat{T}_a] = 0$!

Just as in Lesson 1.5's CSCO theorem, commuting operators share simultaneous eigenstates! Since $\hat{T}_a$ is unitary, its eigenvalues must have unit modulus $e^{ika}$ for a real wavenumber $k$ (**crystal momentum**):

$$\psi_k(x + a) = e^{ika}\, \psi_k(x) \iff \psi_k(x) = e^{ikx}\, u_k(x), \qquad u_k(x + a) = u_k(x)$$

This is **Bloch's Theorem (1929)**—literally a spatial crystal version of **Floquet stability theory** in mechanical vibrations!

### 3.1 Physical Origins of Energy Band Gaps & ME Phononic Metamaterials

Watch what happens when an electron wave with wavenumber $k$ crosses a periodic chain of weak Bragg scattering barriers ($V(x) = V_0\cos(2\pi x / a)$):
- Inside the **First Brillouin Zone** $k \in [-\frac{\pi}{a}, +\frac{\pi}{a}]$, away from the zone edges, waves propagate freely.
- Right at the **Brillouin zone boundary** $k = \pm \frac{\pi}{a}$, the electron wavelength $\lambda = 2\pi/\lvert k\rvert = 2a$ satisfies the exact **Bragg reflection condition**: waves bouncing off successive lattice planes interfere **constructively backward**, forming two distinct standing waves:
  - $\cos(\pi x / a)$ piles probability **directly atop the attractive ion cores** (lower energy $E_-$).
  - $\sin(\pi x / a)$ piles probability **between the ion cores** (higher energy $E_+$).

The energy splitting $\Delta E_{\text{gap}} = E_+ - E_- = 2\lvert V_G\rvert$ between those two standing waves creates a **Forbidden Energy Band Gap** where **zero** propagating states exist!

**Mechanical Engineering Bridge (Phononic Crystals & Metamaterial Vibration Isolators):** Build an identical 1D periodic beam or spring-mass chain alternating stiffnesses $k_1 \neq k_2$ or masses $m_1 \neq m_2$ spaced every $a$. Acoustic waves obey the **exact same Bloch dispersion equation**, creating **phononic stop-bands** that block machinery vibration frequencies completely without heavy damping foam!

### 3.2 Worked Example 4: Tight-Binding Bloch Band & Kronig–Penney Band Gap

Write the nearest-neighbor **tight-binding Hamiltonian** along an infinite crystal chain of orbitals $\lvert j\rangle$ (site energy $E_0$, inter-site tunneling/hopping amplitude $-t < 0$):

$$\hat{H}\lvert j\rangle = E_0\lvert j\rangle - t\big(\lvert j - 1\rangle + \lvert j + 1\rangle\big)$$

Plug in the Bloch wave ansatz $\lvert\psi_k\rangle = \sum_j e^{ikja}\lvert j\rangle$:

$$\hat{H}\lvert\psi_k\rangle = \sum_j e^{ikja}\big[E_0 - t(e^{-ika} + e^{+ika})\big]\lvert j\rangle = \big[E_0 - 2t\cos(ka)\big]\lvert\psi_k\rangle, \qquad E(k) = E_0 - 2t\cos(ka)$$

Calculate the band parameters for $E_0 = 5.0\,\text{eV}$ and $t = 1.2\,\text{eV}$:
- **Band Bottom ($k = 0$):** $E(0) = 5.0 - 2(1.2)(1) = \mathbf{2.6\,\text{eV}}$.
- **Brillouin Zone Edge ($k = \pm \pi/a$):** $E(\pi/a) = 5.0 - 2(1.2)(-1) = \mathbf{7.4\,\text{eV}}$.
- **Total Allowed Bandwidth:** $W = 7.4 - 2.6 = 4t = \mathbf{4.8\,\text{eV}}$.
- **Effective Mass Near Band Minimum ($k \approx 0$):** Expand $\cos(ka) \approx 1 - \frac{1}{2}k^2 a^2$:
  $$E(k) \approx 2.6 + (t a^2) k^2 = E_{\min} + \frac{\hbar^2 k^2}{2 m^*} \implies m^* = \frac{\hbar^2}{2 t a^2}$$
  Stronger inter-atom overlap $t$ widens the bandwidth and gives conduction electrons a **lighter effective mass** $m^*$!

Now compare with our exact continuous **Kronig–Penney delta-comb solver** in `projects/project_01b_quantum_mechanics_waves_and_spin/university_extensions.py` ($\cos(ka) = \cos(\alpha a) + P_0 \frac{\sin(\alpha a)}{\alpha a}$ with $P_0 = 2.5$):
- **Band 1 (Valence):** Spans dimensionless energy $(\alpha a)^2 \in [3.43, \mathbf{9.8665}]$ (just below $\pi^2 = 9.8696$).
- **Band 2 (Conduction):** Starts at $(\alpha a)^2 = \mathbf{17.7559}$.
- **Forbidden Band Gap:** $\Delta((\alpha a)^2) = 17.7559 - 9.8665 = \mathbf{7.8895}$—no wave at any real crystal momentum $k$ can propagate inside that band gap!

Finally, combine **Pauli Exclusion (Lesson 2.5)** with **Bloch Bands**:
- If a crystal's highest occupied band is **partially filled** (like monovalent sodium or copper), electrons easily hop into infinitesimally higher $k$-states $\implies$ **Metal (Conductor)**.
- If bands are **completely filled** up to a large band gap ($\Delta E_{\text{gap}} \gtrsim 4\,\text{eV}$, like diamond/quartz) $\implies$ **Insulator**.
- If the band gap is modest ($\Delta E_{\text{gap}} \approx 0.7\text{–}1.5\,\text{eV}$, like silicon $1.12\,\text{eV}$ or GaAs $1.42\,\text{eV}$) $\implies$ **Semiconductor**, powering every transistor, solar cell, and cryogenic CMOS readout controller!

---

## 4. Chapter Cheat Sheet & Common Pitfalls

| Concept | Core Formula | Mechanical Engineering Meaning |
| :--- | :--- | :--- |
| **1st-Order PT** | $E_n^{(1)} = \langle n^{(0)}\rvert \hat{H}'\lvert n^{(0)}\rangle$ | Direct Rayleigh modal sensitivity $\boldsymbol{\phi}_n^T\delta\mathbf{K}\,\boldsymbol{\phi}_n$ |
| **2nd-Order PT** | $E_n^{(2)} = \sum_{m\neq n}\frac{\lvert\langle m^{(0)}\rvert \hat{H}'\lvert n^{(0)}\rangle\rvert^2}{E_n^{(0)}-E_m^{(0)}}$ | Off-diagonal mode coupling & eigenvalue repulsion |
| **Coherent State** | $\hat{a}\lvert\alpha\rangle = \alpha\lvert\alpha\rangle$, $P(n) = e^{-\lvert\alpha\rvert^2}\frac{\lvert\alpha\rvert^{2n}}{n!}$ | Minimum-uncertainty Gaussian packet swinging like a classical pendulum |
| **Bloch's Theorem** | $\psi_k(x+a) = e^{ika}\psi_k(x)$, $u_k(x+a)=u_k(x)$ | Spatial Floquet wave in a periodic lattice or metamaterial |
| **Tight-Binding Band** | $E(k) = E_0 - 2t\cos(ka)$, bandwidth $= 4t$ | Periodic mass-spring dispersion opening stop-band gaps |

| Common Misconception | Reality Check |
| :--- | :--- |
| *"Non-degenerate 2nd-order perturbation works for degenerate states too."* | Never! When $E_m^{(0)} = E_n^{(0)}$ with non-zero coupling, you must first diagonalize $\hat{H}'$ inside the degenerate subspace. |
| *"A single Fock state $\lvert n\rangle$ oscillates back and forth like a classical spring."* | False! Every $\lvert n\rangle$ is stationary ($\lvert\psi(t)\rvert^2$ is constant and $\langle x\rangle = 0$); classical oscillation requires coherent superposition $\lvert\alpha\rangle$. |
| *"In a periodic crystal, electrons scatter off every atom like billiard balls."* | No! Perfect periodic lattice scattering produces unobstructed Bloch waves; electrical resistance comes ONLY from lattice thermal vibrations (phonons) and defects! |
| *"Adding stronger lattice barriers always shrinks the band gap."* | Opposite! Increasing lattice contrast $P_0$ **widens** forbidden band gaps and **narrows** allowed conducting bands toward isolated well levels. |

---

## 5. Self-Check Practice Problems

**Problem 1 (Rayleigh–Schrödinger PT):** A two-level oscillator has $\hat{H}_0 = \text{diag}(2, 10)$ and perturbation $\hat{H}' = \begin{bmatrix} 0.3 & 0.8 \\ 0.8 & -0.3 \end{bmatrix}$. Calculate the approximate ground-state energy $E_1 \approx E_1^{(0)} + E_1^{(1)} + E_1^{(2)}$ and compare with the exact eigenvalue.

<details>
<summary>Show Step-by-Step Solution</summary>

1. $E_1^{(0)} = 2$. First-order shift: $E_1^{(1)} = H'_{11} = \mathbf{+0.3000}$.
2. Second-order shift: $E_1^{(2)} = \frac{\lvert 0.8\rvert^2}{2 - 10} = \frac{0.64}{-8} = \mathbf{-0.0800}$.
3. Total 2nd-order estimate: $E_1^{\text{PT2}} = 2 + 0.3 - 0.08 = \mathbf{2.2200}$. Exact check: eigenvalues of $\begin{bmatrix} 2.3 & 0.8 \\ 0.8 & 9.7 \end{bmatrix}$ satisfy $6 - \sqrt{(3.7)^2 + 0.64} = 6 - \sqrt{14.33} \approx \mathbf{2.2145}$ (error $0.25\%$).

</details>

**Problem 2 (Coherent State Statistics):** A laser mode in a cavity sits in coherent state $\lvert\alpha\rangle$ with mean photon count $\langle\hat{n}\rangle = \lvert\alpha\rvert^2 = 9$. What are the Fock photon standard deviation $\Delta n$ and the fractional uncertainty $\Delta n / \langle\hat{n}\rangle$, and what is $P(n=0)$?

<details>
<summary>Show Step-by-Step Solution</summary>

1. Because $P(n)$ is Poisson with mean $\lambda = \lvert\alpha\rvert^2 = 9$, variance equals mean: $\Delta n = \sqrt{9} = \mathbf{3}$.
2. Fractional spread $\Delta n / \langle\hat{n}\rangle = 3/9 = \mathbf{33.3\%}$ (shrinking as $1/\sqrt{\langle n\rangle}$). Vacuum probability $P(0) = e^{-9} \approx \mathbf{1.234\times 10^{-4}}$.

</details>

**Problem 3 (Bloch Crystal Translation):** A Bloch wavefunction $\psi_k(x)$ has wavevector $k = \frac{\pi}{2a}$ on a lattice of spacing $a = 0.4\,\text{nm}$. If $\psi_k(x_0) = 0.5 + 0.5i$, what is $\psi_k(x_0 + 2a)$?

<details>
<summary>Show Step-by-Step Solution</summary>

1. By Bloch's theorem applied twice: $\psi_k(x_0 + 2a) = e^{ik(2a)}\psi_k(x_0) = e^{i\pi}\psi_k(x_0) = -\psi_k(x_0) = \mathbf{-0.5 - 0.5i}$. Notice the probability density $\lvert\psi_k(x)\rvert^2$ remains strictly periodic with period $a$!

</details>

**Problem 4 (Tight-Binding Bandwidth & Insulator vs. Metal):** A 1D crystal has tight-binding dispersion $E(k) = 3.0 - 1.5\cos(ka)\,\text{eV}$. What is the full band width $W$, and if each unit cell donates **one** valence electron (with spin degeneracy $2$ per $k$-state), is the material a metal or an insulator?

<details>
<summary>Show Step-by-Step Solution</summary>

1. Matching $E(k) = E_0 - 2t\cos(ka)$ gives $E_0 = 3.0\,\text{eV}$ and $2t = 1.5\,\text{eV}$, so hopping is $t = 0.75\,\text{eV}$. Thus the band runs from $E(0) = 3.0 - 1.5 = 1.5\,\text{eV}$ to $E(\pi/a) = 3.0 + 1.5 = 4.5\,\text{eV}$, giving full bandwidth $W = 4t = \mathbf{3.0\,\text{eV}}$.
2. Because each spatial band state holds **2 spin states** ($\uparrow, \downarrow$), $N$ unit cells hold $2N$ total electrons, yet 1 electron/cell fills only $N$ slots (**50% full band**!). Within the independent-electron band picture, unoccupied states exist infinitesimally above the Fermi level, so this crystal is an electrical **metal**.

</details>
