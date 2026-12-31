---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 5, Lesson 5.6 (Course Finale): Quantum Lattice Boltzmann & CFD Limits
### Nonlinear Fluid Convection vs. Linear Unitary Quantum Mechanics

- **Big Idea:** CFD convection $(\mathbf{u}\cdot\nabla)\mathbf{u}$ (*fluid carrying its own momentum $\propto u^2$*) is **nonlinear**, while quantum gates obey **strict linearity** ($U$).
- **Quantum Bridge:** **Carleman Linearization** lifts quadratic ODEs onto multi-copy tensor ladders $[u, u^2, \dots, u^K]^T$ (classical dim $\sum_{k=1}^K N^k = O(N^K)$; quantum address register $\approx K\log_2 N$ qubits).
- **Engineering Synthesis:** Learn exactly where $R u_0 \ge 1$ breaks Carleman and how to audit quantum CFD/FEA claims rigorously!

---

## Slide 2: Classical D2Q9 Lattice Boltzmann — Moments & Viscosity

On a 2D 9-velocity lattice ($\Delta x = \Delta t = 1$, weights $w_0=\frac{4}{9}$, $w_{1..4}=\frac{1}{9}$, $w_{5..8}=\frac{1}{36}$, $c_s^2 = \frac{1}{3}$):

$$\rho = \sum_{i=0}^8 f_i, \qquad \rho\mathbf{u} = \sum_{i=0}^8 f_i\mathbf{c}_i, \qquad \nu = c_s^2\!\left(\tau - \frac{1}{2}\right)\Delta t$$

- At relaxation $\tau = 0.56$ on a $100\times 100$ lid cavity ($U_{\text{lid}} = 0.08$): $\nu = 0.020 \implies Re = \mathbf{400}$!

---

## Slide 3: Streaming (Linear Permutation) vs. BGK Collision (Quadratic $u^2$)

1. **Streaming Step:** $f_i(\mathbf{x} + \mathbf{c}_i\Delta t, t + \Delta t) = f_i^*(\mathbf{x}, t)$ (**100% linear + reversible**—directly maps to unitary permutation!).
2. **BGK Collision Step:** Relaxes toward equilibrium $f_i^{\text{eq}}(\rho, \mathbf{u})$ containing **$w_i\rho\frac{(\mathbf{c}_i\cdot\mathbf{u})^2}{2c_s^4}$**!
- Because $\mathbf{u}$ sums $f_i$, collision multiplies amplitudes quadratically ($\propto f_i f_j$).

---

## Slide 4: Why Unitary Quantum Gates Forbid Direct Quadratic Collision

- **Nonlinear CFD requirement:** Doubling speed $u \to 2u$ scales inertia $(2u)^2 = \mathbf{4} u^2$ ($4\times$ larger!).
- **Quantum unitary axiom:** $U(2\vert\psi\rangle) = \mathbf{2}\,U\vert\psi\rangle$ ($2\times$ larger!).
- Just like the **No-Cloning Theorem**, a single coherent copy $\vert f\rangle$ cannot square itself inside closed unitary evolution $U$.

---

## Slide 5: Why Hybrid Measure–Collide–Reload Loops Fail at $O(N/\epsilon^2)$

- Could a processor run streaming on qubits, measure $f_i$ on a CPU every step, collide classically, and reload $\vert f\rangle$?
- Reading $N$ cell speeds to precision $\epsilon$ via projective tomography costs **$O(N/\epsilon^2)$ shots every single tick** plus $O(N)$ circuit reloads!
- Result: **dramatically slower** than running native classical LBM directly on one modern GPU!

---

## Slide 6: Carleman Linearization — Classical Dimension Ladder

<!-- FLOW_VISUAL: LBM Streaming Collision vs Carleman Linearization | Duration: 8s | Conceptual visualization showing linear LBM streaming vs quadratic collision coupling collapsing into expanding Carleman tensor ladder blocks bounded by Reynolds number Re -->

Lift $\frac{du}{dt} = -u + R\,u^2$ into linear monomial vector $\mathbf{y} = [u, u^2, \dots, u^K]^T$ via the product rule:

$$\frac{d(u^k)}{dt} = k u^{k-1}(-u + R u^2) = -k y_k + k R\, y_{k+1}$$

- Quantum state encodes tensor copies $\vert f\rangle \oplus \vert f\rangle^{\otimes 2} \oplus \dots \oplus \vert f\rangle^{\otimes K}$ (classical dim $O(N^K)$, quantum register $\approx K\log_2 N$ qubits).
- *Liu et al. (PNAS 2021, arXiv:2011.03185)* analyze dissipative quadratic ODEs & 1D viscous Burgers (not Navier–Stokes/LBM).

---

## Slide 7: Hand Check — Exact $2\times 2$ Carleman Matrix & Analytical Solution

For order $K = 2$ ($R = 0.4, u_0 = 0.5$):
$$\mathbf{A}_2 = \begin{bmatrix} -1 & 0.4 \\ 0 & -2 \end{bmatrix}, \qquad \mathbf{y}(0) = \begin{bmatrix} 0.50 \\ 0.25 \end{bmatrix}$$
- Bottom row solves first ($y_2 = 0.25 e^{-2t}$), yielding exact top row $y_1^{(2)}(t) = 0.60 e^{-t} - 0.10 e^{-2t}$.
- At $t = 1.0$: $y_1^{(2)} = \mathbf{0.20719}$ vs. exact analytical $u(1.0) = \mathbf{0.21056}$ ($1.6\%$ error!).

---

## Slide 8: Exact Bernoulli Law & $R u_0 < 1$ Convergence Threshold

Scalar convective-damping ODE $\frac{du}{dt} = -u + R u^2$ has exact closed-form solution:

$$u_{\text{exact}}(t) = \frac{u_0}{R\,u_0 + (1 - R\,u_0) e^t}$$

- **$R u_0 < 1$ (Laminar):** Damping dominates; neglected tail $(R u_0)^K$ shrinks geometrically!
- **$R u_0 > 1$ (High-$Re$):** Inertia overpowers viscosity, hitting finite-time blowup at $t_* = \ln\!\left(\frac{R u_0}{R u_0 - 1}\right)$—while all negative Carleman eigenvalues ($\lambda_k = -k$) decay toward $0$!

---

## Slide 9: Worked Benchmark — Laminar $R = 0.4$ vs. High-$Re$ $R = 2.5$

Compare exact **RK4** against truncated Carleman ($u_0 = 0.5$):
- **Laminar ($R = 0.4 \implies R u_0 = 0.20 < 1$):** At $t = 1.0$, exact $= 0.21056$ vs. $K = 4$ Carleman $= \mathbf{0.21051}$ (tracks to $0.02\%$!).
- **High-$Re$ ($R = 2.5 \implies R u_0 = 1.25 > 1$):** Exact climbs to **$0.87653$** ($t=1.0$, blowup $t_* = 1.609$), while $K = 4$ Carleman drops backward to **$0.53486$**!

---

## Slide 10: Classical $O(N^K)$ Dimension, $K\log_2 N$ Qubits & Growing $K$

<!-- FLOW_VISUAL: Laminar Cavity Vortex vs Carleman Tensor Dimension Growth | Duration: 9s | Conceptual visualization contrasting a smooth swirling 2D lid-driven cavity fluid eddy running cleanly on classical grids against a glowing Carleman tensor tower overflowing as classical O(N^K) dimension and truncation error grow -->

- On $N = 5 \times 10^5$ cells at $R u_0 = 0.90$, exact error $[R u_0(1 - e^{-t})]^K$ gives **$K = 4$** ($N^4 = 6.25\times 10^{22}$ classical coords, **76 qubits**) = **$10.5\%$ err at $t=1$** ($36.7\%$ at $t=2$)!
- **For $\le 1\%$ error:** needs **$K=9$** at $t=1$ ($1.95\times 10^{51}$, 171 qubits), **$K=19$** at $t=2$ ($1.91\times 10^{108}$, 360 qubits), **$K=30$** at $t=3$, and **$K=44$** as $t\to\infty$.
- Real quantum bottlenecks: growing $K$, norm/sparsity/conditioning, decay factor $q$, state prep & readout — e.g. *Itani & Succi 2022* (Carleman LBM) and *Itani, Sreenivasan & Succi QALB 2024* (bosonic/Kowalski embedding); *Sanavio & Succi 2024* report $Re\sim 10\text{–}100$, 2nd-order truncation, and $\sim 10^4\text{–}10^5$ (tens of thousands) collision gates — all with no demonstrated advantage.

---

## Slide 11: Course-Wide Engineering Solver Decision Matrix

| Engineering Problem | Classical Champion | Candidate Quantum | Governing Reality |
| :--- | :--- | :--- | :--- |
| Static FEA ($Ku = f$) | `AMG-PCG` / `CHOLMOD` | **HHL** | Scalar straw, $\kappa^2$, QRAM, QEC |
| Modal / Min $\Pi$ | Lanczos / `CG` | **VQE / VQLS** | $O(1/\epsilon^2)$ shots & $2^{-n}$ plateaus |
| Truss Catalog Sizing | **MILP Branch-and-Bound** | **QAOA** | `SWAP` depth & soft penalty leakage |
| High-$Re$ CFD | **Multi-GPU LBM / FVM** | **Carleman Q-LBM** | $R u_0 < 1$ wall, classical $O(N^K)$ ($K\log_2 N$ qubits), $K$/cond./decay $q$/readout |

---

## Slide 12: Where Quantum Computing Truly Shines (Zero Hype!)

- Quantum processors are **NOT** general-purpose speed boosters for classical parabolic diffusion or nonlinear turbulence PDEs.
- True long-term quantum advantage targets **native exponential Hilbert problems**: molecular catalysis, battery chemistry, strongly correlated materials, and fault-tolerant linear primitives + quantum-walk algorithms ($O(\sqrt{N})$ spatial search: $d>2$ discrete/Dirac, $d>4$ continuous-time; $\Theta(N^{2/3})$ element distinctness)!

---

## Slide 13: Capstone Quiz 12, Interactive Carleman Lab & Socratic Course Tutor

- Launch the **Lab & Quiz 12** tab to sweep $R$ and truncation order $K$ live against exact analytical trajectories, pass Final Quiz 12, and query our grounded **Course RAG Tutor** across all 24 lessons!
