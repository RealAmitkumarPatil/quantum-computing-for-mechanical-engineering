---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 5, Lesson 5.4: VQE & Minimum Total Potential Energy ($\min\Pi$)
### Paired with Project 3 Part B — Variational Quantum Rayleigh–Ritz

- **Big Idea:** Static equilibrium minimizes potential energy $\Pi(\mathbf{u})$, while buckling/vibration lowest modes minimize the Rayleigh quotient $R(\mathbf{u})$.
- **Quantum Bridge:** Shallow parameterized **VQE** circuits tune angle knobs $\theta$ via classical optimizers to minimize $E(\theta) = \langle\psi(\theta)\vert\mathbf{K}\vert\psi(\theta)\rangle \ge \lambda_{\min}$.
- **Engineering Discipline:** Shallow depth fits NISQ chips—yet hits **$O(1/\epsilon^2)$ shot walls** and **$O(2^{-n})$ Barren Plateaus**.

---

## Slide 2: Classical Principle of Minimum Potential Energy ($\min \Pi$)

For Project 3's 2-bar truss ($\mathbf{K} = \begin{bmatrix} 3 & -1 \\ -1 & 3 \end{bmatrix}, \mathbf{f} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$):

$$\Pi(\mathbf{u}) = \frac{1}{2}\mathbf{u}^T\mathbf{K}\mathbf{u} - \mathbf{f}^T\mathbf{u}$$

- At exact equilibrium $\mathbf{u}^* = [3/8,\; 1/8]^T$: strain energy $+\frac{3}{16} = +0.1875$, load work $-\frac{3}{8} = -0.3750 \implies \mathbf{\Pi(\mathbf{u}^*) = -0.1875}$!
- Any guessed Rayleigh–Ritz trial shape ($\mathbf{u}_A = [0.5, 0]^T \to -0.1250$; $\mathbf{u}_B = [0.25, 0.25]^T \to -0.1250$) sits **strictly higher** in the convex quadratic bowl.

---

## Slide 3: Rayleigh Quotient = Normalized Quantum Expectation Value

- Classical mechanical Rayleigh bound for any trial vector $\mathbf{u} = \sum_j \alpha_j\mathbf{v}_j \ne \mathbf{0}$:
  $$R(\mathbf{u}) = \frac{\mathbf{u}^T\mathbf{K}\mathbf{u}}{\mathbf{u}^T\mathbf{u}} \ge \lambda_{\min}$$
- Quantum states automatically enforce $\langle\psi(\theta)\vert\psi(\theta)\rangle = 1$, eliminating the denominator:
  $$E(\theta) = \langle\psi(\theta)\vert\mathbf{K}\vert\psi(\theta)\rangle \ge \lambda_{\min}$$
- Lowering $E(\theta)$ locks $\vert\psi(\theta)\rangle$ onto the lowest eigenmode $\mathbf{v}_1$ (while **VQLS** adds scale $s = \lVert\mathbf{u}\rVert$ to solve static $\mathbf{K}\mathbf{u} = \mathbf{f}$!).

---

## Slide 4: Pauli Decomposition ($\mathbf{K} = 3I - X$) & Basis Rotation $H$

Quantum detectors natively read computational $Z$ (`0` $\to +1$, `1` $\to -1$). Measure off-diagonal stiffness couplings by splitting $\mathbf{K}$ into Pauli operators:

$$\mathbf{K} = \begin{bmatrix} 3 & -1 \\ -1 & 3 \end{bmatrix} = 3\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} - \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} = \mathbf{3I - X}$$

- Linearity gives $E(\theta) = 3 - \langle\psi(\theta)\vert X\vert\psi(\theta)\rangle$.
- Appending one **Hadamard gate $H$** before $Z$-readout uses $X = H Z H$ to yield $\langle X\rangle_{\text{est}} = (N_0 - N_1)/N_{\text{shots}}$!

---

## Slide 5: Hybrid QPU–CPU Loop ("Blindfolded Guitar Tuning")

<!-- FLOW_VISUAL: VQE Hybrid Rayleigh-Ritz Loop | Duration: 8s | Conceptual visualization showing a glowing quantum circuit preparation knob feeding X-basis shot histograms to a classical optimizer computer that nudges rotation angle theta down an energy bowl to the minimum ground mode -->

1. **QPU:** Prepares shallow ansatz $\vert\psi(\theta)\rangle = R_Y(\theta)\vert 0\rangle$, rotates via $H$, samples $N_{\text{shots}}$ bit clicks.
2. **Telemetry:** Computes one scalar $E(\theta) = 3 - \langle X\rangle$ cleanly on CPU.
3. **Classical Optimizer (`BFGS` / `COBYLA`):** Steps $\theta_{\text{new}}$ downhill until $\nabla E \to 0$.

---

## Slide 6: Exact Hand Algebra — Deriving $E(\theta) = 3 - \sin\theta$

On $\vert\psi(\theta)\rangle = [\cos(\theta/2),\; \sin(\theta/2)]^T$, multiplying $X$ swaps components:

$$\langle X\rangle = 2\sin\frac{\theta}{2}\cos\frac{\theta}{2} = \sin\theta \implies \mathbf{E(\theta) = 3 - \sin\theta}$$

- **$\theta = 0^\circ$ ($\vert 0\rangle$):** $E = 3.000 \quad$ | $\quad$ **$\theta = 30^\circ$:** $E = 2.500 \quad$ | $\quad$ **$\theta = 90^\circ$ ($\vert +\rangle = \mathbf{v}_1$):** **$E = 2.000 = \lambda_{\min}$**!
- Project 3 `BFGS` converges directly to $\theta^* = \pi/2 \approx 1.5708\text{ rad}$.

---

## Slide 7: Multi-Term Non-Commuting Pauli Splitting ($\mathbf{K}_b = 4I - 2X + Z$)

When $\mathbf{K}_b = \begin{bmatrix} 5 & -2 \\ -2 & 3 \end{bmatrix}$ mixes diagonal ($Z$) and off-diagonal ($X$) terms ($[X, Z] \ne 0$):
- Hardware runs **two separate circuit groups** per step: native $Z$ ($\langle Z\rangle = \cos\theta$) and $H$-rotated ($\langle X\rangle = \sin\theta$).
- CPU sums $E_b(\theta) = 4 - 2\sin\theta + \cos\theta \implies$ minimum hits $4 - \sqrt{5} \approx \mathbf{1.7639}$ cleanly at $\tan\theta^* = -2$!

---

## Slide 8: Exact Analytical Gradients — The Parameter-Shift Rule

Finite differences $\frac{E(\theta+\delta)-E(\theta)}{\delta}$ explode under shot noise $\epsilon/\delta$! Exploiting single-harmonic Pauli generators gives an **exact macro-step identity**:

$$\frac{\partial E}{\partial\theta} = \frac{1}{2}\left[E\!\left(\theta + \frac{\pi}{2}\right) - E\!\left(\theta - \frac{\pi}{2}\right)\right]$$

- Check $\theta = 30^\circ$ on $E = 3 - \sin\theta$: $\frac{1}{2}[(3 - \sin 120^\circ) - (3 - \sin(-60^\circ))] = -\frac{\sqrt{3}}{2} = -\cos 30^\circ\;\checkmark$ (**zero truncation bias!**).

---

## Slide 9: Static Load Extension — VQLS Recovering $\mathbf{u}^* = [0.375, 0.125]^T$

Combine classical magnitude $s = \lVert\mathbf{u}\rVert$ with normalized trial state $\vert\psi(\theta)\rangle$ to solve static $\mathbf{K}\mathbf{u} = \mathbf{f}$ variationally:

$$\Pi(\theta, s) = \frac{1}{2} s^2(3 - \sin\theta) - s\cos\!\left(\frac{\theta}{2}\right)$$

- At $\theta^* = 2\arctan(1/3) \approx 36.87^\circ$ and $s^* = \sqrt{10}/8 \approx 0.3953$:
  recovers exact $\mathbf{u}^* = [0.375, 0.125]^T$ and $\Pi^* = \mathbf{-0.1875}$ (verified in Project 3 `solve_truss_vqls`)!

---

## Slide 10: NISQ Wall 1 — Measurement Shot Overhead ($O(1/\epsilon^2)$)

- Because bit counts give average $\pm 1$ sample estimates, standard error scales as $\epsilon \sim \sigma / \sqrt{N_{\text{shots}}}$.
- Cutting stress/energy tolerance by **$10\times$** demands **$100\times$ more circuit shots** at *every* optimizer iteration!
- General $2^n \times 2^n$ dense operators can split into $O(4^n)$ Pauli strings unless carefully grouped.

---

## Slide 11: NISQ Wall 2 — Exponential Barren Plateaus ($O(2^{-n})$ Gradients)

<!-- FLOW_VISUAL: Barren Plateau Flat Desert vs Guided Basin | Duration: 9s | Conceptual visualization contrasting a curved accessible valley on a small 2-knob landscape against a vast nearly dead-flat desert plateau at higher qubit count where shot-noise bumps drown out true slope -->

- Deep unstructured random circuits scramble states uniformly across Hilbert space:
  $$\text{Var}\!\left(\frac{\partial E}{\partial\theta}\right) \propto \mathbf{2^{-n}}$$
- On $n = 20$ qubits ($2^{-20} \approx 9.5\times 10^{-7}$), resolving a gradient slope demands $> 10^6$ shots per term—trapping optimizers on a flat desert!

---

## Slide 12: Physics Integrity Check — Classical `PCG`/Lanczos vs. VQE

- **Classical Structural FEA:** Preconditioned `CG` and Lanczos solve sparse $10^7$-DOF elastic meshes deterministically to double precision ($10^{-15}$).
- **Real VQE Frontier:** Problem-inspired symmetry-preserving ansätze for **quantum chemistry & battery materials**, where exponential electron correlation breaks classical memory.

---

## Slide 13: Project 3 Part B Verification, Quiz 10 & Interactive VQE Lab

- Verify `E(θ) = 3 − sin θ` and VQLS convergence (`Π* = −0.1875`) directly against `simulation.py`, take Quiz 10, and inspect live Parameter-Shift tangent slopes + Barren Plateau scaling in our Lab tab!
