# Module 4, Lesson 4 (Course Finale): Quantum Lattice Boltzmann, Carleman Bounds & Solver Matrix

**Course Bridge:** Across Modules 1–4, we bridged linear algebra, real quantum wave experiments, Bloch spheres, noise channels, and discrete variational circuits straight to structural FEA (`HHL`, `VQE`, `QAOA`). Our course finale turns to **Computational Fluid Dynamics (CFD)**—where mechanical engineers simulate aerodynamics, pipe flow, and turbomachinery via the Navier–Stokes equations or the **Lattice Boltzmann Method (LBM)**.

Why is fluid mechanics famously harder for quantum computers than static structural elasticity ($\mathbf{K}\mathbf{u} = \mathbf{f}$)? One word: **nonlinearity**. When air or water accelerates around an airfoil, fluid carries its own momentum via convective inertia $(\mathbf{u}\cdot\nabla)\mathbf{u}$—doubling speed multiplies convective acceleration by **$2^2 = 4\times$**. Yet every single closed quantum gate $U$ in nature is **strictly linear** ($U(2\vert\psi\rangle) = 2\,U\vert\psi\rangle$, the same linearity behind No-Cloning!).

In this closing textbook chapter, you will walk through classical **D2Q9** Lattice Boltzmann streaming and collision, expose the exact unitary linearity barrier, derive **Carleman Linearization** up to order $K$ on nonlinear fluid equation $\frac{du}{dt} = -u + R\,u^2$, diagnose why high Reynolds numbers ($R u_0 \ge 1$) trigger truncation breakdown and $O(N^K)$ qubit blow-up, and assemble a complete **Course Synthesis Decision Matrix** uniting classical and quantum engineering tools honestly.

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. **Separate D2Q9 Lattice Boltzmann into linear streaming vs. quadratic collision**, computing discrete moments ($\rho, \rho\mathbf{u}$), speed of sound ($c_s^2 = 1/3$), and kinematic viscosity $\nu = c_s^2(\tau - \frac{1}{2})\Delta t$.
2. **Prove mathematically why closed quantum circuits forbid direct quadratic collision**, contrasting $U(c\vert\psi\rangle) = c\,U\vert\psi\rangle$ against $(\mathbf{u}\cdot\nabla)\mathbf{u} \propto u^2$ and explaining why measure-and-reload hybrid LBM costs $O(N/\epsilon^2)$ per time tick.
3. **Derive Carleman Linearization matrix hierarchies** ($\mathbf{y} = [u, u^2, \dots, u^K]^T$) on scalar convective model $\frac{du}{dt} = -u + R u^2$, computing exact trajectories against the Bernoulli analytical solution and 4th-order Runge–Kutta (**RK4**).
4. **Apply the $R u_0 < 1$ convergence threshold**, proving why finite-order Carleman tracks laminar flows ($R = 0.4$) tightly yet breaks down completely before finite-time convective blow-up ($R = 2.5$) while tensor memory explodes as $O(N^K)$.
5. **Select the optimal solver across an entire ME toolkit** using an honest benchmark matrix spanning static FEA, modal buckling, discrete sizing, CFD, and molecular quantum chemistry.

---

## 0. Warm-Up & Mechanical Engineering Bridge: Inside D2Q9 Lattice Boltzmann

Instead of solving Navier–Stokes velocity-pressure PDEs directly, the **D2Q9** (*2 dimensions, 9 discrete velocity directions*) Lattice Boltzmann Method evolves 9 non-negative directional fluid distribution functions $f_0, f_1, \dots, f_8$ at every mesh cell $\mathbf{x}$ across discrete time ticks $\Delta t = 1$:
- Rest particle ($i = 0$): $\mathbf{c}_0 = (0, 0)$, lattice weight $w_0 = \frac{4}{9}$.
- Orthogonal cardinal directions ($i = 1..4$): $\mathbf{c}_i = (\pm 1, 0), (0, \pm 1)$, weight $w_i = \frac{1}{9}$.
- Diagonal directions ($i = 5..8$): $\mathbf{c}_i = (\pm 1, \pm 1)$, weight $w_i = \frac{1}{36}$.

Notice normalization and lattice isotropy hold cleanly: $\sum_{i=0}^8 w_i = \frac{4}{9} + \frac{4}{9} + \frac{4}{36} = \mathbf{1.0}$, and evaluating the 2nd lattice moment $\sum_{i=0}^8 w_i c_{ix}^2 = 2\left(\frac{1}{9}\right) + 4\left(\frac{1}{36}\right) = \frac{1}{3}$ yields the exact **lattice speed of sound squared** $c_s^2 = \frac{1}{3}$ needed so discrete lattice stress matches isotropic Navier–Stokes pressure $p = \rho c_s^2$ ($\Delta x = \Delta t = 1$). Macroscopic fluid density and momentum sum linearly:
$$\rho(\mathbf{x}, t) = \sum_{i=0}^{8} f_i(\mathbf{x}, t), \qquad \rho\mathbf{u}(\mathbf{x}, t) = \sum_{i=0}^{8} f_i(\mathbf{x}, t)\,\mathbf{c}_i$$

Every LBM tick advances through two sharply contrasting operations:
1. **Streaming Step (100% Linear Reversible Permutation!):**  
   $$f_i(\mathbf{x} + \mathbf{c}_i\Delta t,\; t + \Delta t) = f_i^*(\mathbf{x}, t)$$
   Every cell simply passes its $f_i$ packet straight to neighbor $\mathbf{x} + \mathbf{c}_i$! Because shifting basis indices is a pure unitary permutation matrix (just like Module 3 Lesson 3.4's quantum walk shift $S_{\text{shift}}$!), quantum circuits execute LBM streaming cleanly!
2. **BGK Collision Step (*Bhatnagar–Gross–Krook* Single-Time Relaxation — Nonlinear Quadratic Coupling!):**  
   At each cell locally, weights relax toward local Maxwell–Boltzmann equilibrium $f_i^{\text{eq}}(\rho, \mathbf{u})$ with dimensionless relaxation time $\tau > \frac{1}{2}$ (which sets physical kinematic viscosity $\nu = c_s^2(\tau - \frac{1}{2})\Delta t$):
   $$f_i^*(\mathbf{x}, t) = f_i(\mathbf{x}, t) - \frac{1}{\tau}\Bigl(f_i(\mathbf{x}, t) - f_i^{\text{eq}}(\rho, \mathbf{u})\Bigr)$$
   Look inside that local equilibrium formula:
   $$f_i^{\text{eq}}(\rho, \mathbf{u}) = w_i \rho\left[1 + \frac{\mathbf{c}_i\cdot\mathbf{u}}{c_s^2} + \frac{(\mathbf{c}_i\cdot\mathbf{u})^2}{2 c_s^4} - \frac{\mathbf{u}\cdot\mathbf{u}}{2 c_s^2}\right]$$
   Because $\mathbf{u}$ itself sums amplitudes ($\sum f_i\mathbf{c}_i / \rho$), squaring velocity produces **quadratic terms $\propto f_i f_j$**! That quadratic collision term is literally how macroscopic Navier–Stokes convection $(\mathbf{u}\cdot\nabla)\mathbf{u}$ arises inside LBM!

### Worked Example 1 — D2Q9 Viscosity, Reynolds Scaling & The Unitary Linearity Wall
1. **D2Q9 Lid-Driven Cavity Setup:** Suppose a $100 \times 100$ cavity ($L = 100$ cells) runs at relaxation parameter $\tau = 0.56$ ($\Delta x = \Delta t = 1$, $c_s^2 = 1/3$) and top lid velocity $U_{\text{lid}} = 0.08$. Compute kinematic viscosity and Reynolds number $Re$:
   $$\nu = \frac{1}{3}(0.56 - 0.50) = \frac{0.06}{3} = \mathbf{0.020\text{ lattice units}}$$
   $$Re = \frac{U_{\text{lid}} L}{\nu} = \frac{0.08 \times 100}{0.020} = \mathbf{400}$$
   Lowering $\tau \to 0.506$ cuts viscosity $10\times$ ($\nu = 0.002$) and pushes $Re \to 4{,}000$, forcing stronger quadratic $(\mathbf{c}_i\cdot\mathbf{u})^2$ convective eddies!
2. **Proving why no unitary gate $U$ can compute quadratic collision directly:**  
   Suppose a state $\vert f\rangle$ encodes fluid speeds $u$. If a single quantum circuit $U_{\text{coll}}$ existed that mapped $\vert u\rangle \mapsto \vert u^2\rangle$ inside amplitudes, compare running it on $\vert u\rangle$ vs. scaled input $2\vert u\rangle$:
   - **Fluid physics requires:** output $\mapsto (2u)^2 = \mathbf{4} u^2$ ($4\times$ quadratic scaling!).
   - **Linear quantum mechanics enforces:** $U_{\text{coll}}(2\vert u\rangle) = \mathbf{2}\,U_{\text{coll}}\vert u\rangle$ ($2\times$ linear scaling!).
   Since $4 \neq 2$ (unless $u^2 = 0$), **no single-copy unitary evolution can compute nonlinear fluid collisions directly**!

---

## 1. Two Quantum Workarounds — And Why Both Hit Severe Bottlenecks

How can quantum algorithm designers attack a quadratic differential equation $\frac{du}{dt} = -u + R\,u^2$ when closed quantum gates are strictly linear? Two main strategies exist in the literature.

### Strategy A: Hybrid Measure–Collide–Reload Loop (Fails at $O(N/\epsilon^2)$ Per Tick)
Put only the linear **streaming** permutation onto qubits, then measure all $N$ cell amplitudes onto a classical CPU every single time tick, compute $f^{\text{eq}}$ classically, and re-initialize a fresh quantum circuit for tick $t + 1$.
**Fatal Flaw:** Measuring $N$ amplitudes to fluid precision $\epsilon$ via projective **state tomography** requires $O(N/\epsilon^2)$ quantum shots + $O(N)$ state-preparation circuits **every single time step**! You pay *more* work per tick than running LBM natively on one classical GPU!

### Strategy B: Carleman Linearization — Climbing the Exponential Tensor Ladder
Rather than stopping at each tick, **Carleman Linearization** (analyzed rigorously for fluid PDEs by *Liu et al., PNAS 2021*) embeds nonlinear quadratic dynamics into an **infinite linear system** tracking powers $y_1 = u,\; y_2 = u^2,\; y_3 = u^3,\; \dots,\; y_K = u^K$ simultaneously—represented physically across multi-copy tensor states $\vert f\rangle, \vert f\rangle^{\otimes 2}, \dots, \vert f\rangle^{\otimes K}$!

<!-- FLOW_VISUAL: LBM Streaming Collision vs Carleman Linearization | Duration: 8s | Conceptual visualization showing linear LBM streaming vs quadratic collision coupling collapsing into expanding Carleman tensor ladder blocks bounded by Reynolds number Re -->

### Worked Example 2 — Deriving the Exact $K \times K$ Carleman Linear Matrix
Start from the canonical dimensionless convective-damping ODE paired with `web/lesson_12.html`:
$$\frac{du}{dt} = -u + R\,u^2, \qquad u(0) = u_0$$
Here $-u$ models linear viscous diffusion damping, while $+R\,u^2$ models quadratic convective inertia scaled by dimensionless Reynolds-strength ratio $R > 0$. Define monomial state variables $y_k(t) \equiv u(t)^k$ for $k = 1, 2, \dots, K$, and differentiate $y_k$ using the ordinary calculus chain/product rule:
$$\frac{d(u^k)}{dt} = k\,u^{k-1}\frac{du}{dt} = k\,u^{k-1}(-u + R\,u^2) = -k\,u^k + kR\,u^{k+1} = \mathbf{-k\,y_k + kR\,y_{k+1}}$$
Truncate cleanly at order $K$ by dropping the $y_{K+1} = u^{K+1}$ tail term! For $K = 4$, our nonlinear scalar ODE transforms into a **100% linear** $4 \times 4$ upper-bidiagonal matrix ODE $\frac{d\mathbf{y}}{dt} = \mathbf{A}_K \mathbf{y}$:
$$\frac{d}{dt}\begin{bmatrix} y_1 \\ y_2 \\ y_3 \\ y_4 \end{bmatrix} = \begin{bmatrix} -1 & R & 0 & 0 \\ 0 & -2 & 2R & 0 \\ 0 & 0 & -3 & 3R \\ 0 & 0 & 0 & -4 \end{bmatrix}\begin{bmatrix} y_1 \\ y_2 \\ y_3 \\ y_4 \end{bmatrix}, \qquad \mathbf{y}(0) = \begin{bmatrix} u_0 \\ u_0^2 \\ u_0^3 \\ u_0^4 \end{bmatrix}$$
At this point a quantum linear ODE solver (using linear block matrices over $N + N^2 + \dots + N^K$ tensor dimensions) can integrate $\mathbf{y}(t) = e^{\mathbf{A}_K t}\mathbf{y}(0)$ unitarily—**but ONLY if truncation error stays bounded!**

---

## 2. Exact Reynolds Threshold ($R u_0 < 1$) & Why Turbulence Breaks Carleman

Notice the nonlinear Bernoulli ODE $\frac{du}{dt} = -u + R u^2$ with $u(0) = u_0$ actually admits an exact closed-form analytical solution for comparison against both 4th-order Runge–Kutta (**RK4**) and Carleman orders $K = 2, 3, 4$:
$$u_{\text{exact}}(t) = \frac{u_0}{R\,u_0 + (1 - R\,u_0)\,e^t}$$
Look immediately at the denominator sign governed by **nonlinearity ratio $R\,u_0$**:
- When **$R\,u_0 < 1$** (weak viscosity-dominated laminar regime): $1 - R u_0 > 0$, denominator grows exponentially with $e^t$, $u(t) \to 0$ smoothly, and neglected higher powers $u^{K+1} \sim (R u_0)^K$ decay geometrically!
- When **$R\,u_0 > 1$** (strong inertial regime): $1 - R u_0 < 0$, so denominator shrinks toward zero and **blows up to $+\infty$ at finite critical time** $t_* = \ln\!\left(\frac{R u_0}{R u_0 - 1}\right)$! Yet notice every eigenvalue of truncated matrix $\mathbf{A}_K$ sits cleanly along its main diagonal ($\lambda_k = -k < 0$), forcing **every truncated Carleman solution $y_1^{(K)}(t)$ to decay toward $0$ at large $t$**—diverging dramatically from true upward convective growth!

### Worked Example 3 — Quantitative Comparison at $u_0 = 0.5$: Laminar $R = 0.4$ vs. High-$Re$ $R = 2.5$
Check exact values at $t = 0.5$ and $t = 1.0$ (verified directly against SciPy matrix exponential `expm(A_K * t)` and **RK4** in `web/lesson_12.html`):

1. **Laminar Weak Convection ($R = 0.4 \implies R u_0 = 0.20 < 1$):**
   - Initial slope: $\frac{du}{dt}\big\vert_0 = -0.5 + 0.4(0.25) = \mathbf{-0.400 < 0}$ (damping dominates inertia!).
   - At $t = 0.5$: Exact $u(0.5) = \mathbf{0.32917}$, Carleman $K = 2$ yields $0.32713$ ($0.6\%$ err), $K = 4$ yields **$0.32916$** ($0.004\%$ error!).
   - At $t = 1.0$: Exact $u(1.0) = \mathbf{0.21056}$, $K = 4$ yields **$0.21051$**—truncated Carleman tracks exact RK4 tightly!
2. **Strong Convection / High-$Re$ ($R = 2.5 \implies R u_0 = 1.25 > 1$):**
   - Initial slope: $\frac{du}{dt}\big\vert_0 = -0.5 + 2.5(0.25) = \mathbf{+0.125 > 0}$ (quadratic inertia overpowers viscous damping!).
   - Finite-time analytical blowup sits at $t_* = \ln(1.25 / 0.25) = \ln(5) \approx \mathbf{1.6094}$.
   - At $t = 0.5$: Exact $u(0.5) = \mathbf{0.59679}$, whereas $K = 2$ predicts $0.45242$ and $K = 4$ predicts $0.56187$ (**already drooping downward in error!**).
   - At $t = 1.0$: Exact climbs steeply to **$0.87653$**, while Carleman $K = 2$ collapses to $0.32928$ and $K = 4$ collapses to $0.53486$ (**nearly $40\%$ error** and peeling straight toward zero while true flow surges upward!).
3. **Why Increasing $K$ on $N$-Cell Fluid Grids Explodes Memory:**  
   Even if you try adding higher truncation orders $K$ near moderate $R u_0 \approx 0.9$, a $10^6$-cell 2D cavity needs tensor blocks spanning dimension $O(N^K) = (10^6)^K$—for $K = 4$, $(10^6)^4 = 10^{24}$ matrix coordinates ($80$ logical tensor-index qubits plus exponential conditioning degradation across $e^{\mathbf{A}_K t}$)!

<!-- FLOW_VISUAL: Laminar Cavity Vortex vs Exponential Qubit Blowup | Duration: 9s | Conceptual visualization contrasting a smooth swirling 2D lid-driven cavity fluid eddy running cleanly on classical grids against a glowing quantum tensor tower overflowing when turbulence swirls upward -->

---

## 3. Course-Wide Synthesis: Honest ME Solver Decision Matrix

Congratulations on completing all 16 lessons across Modules 1–4! You now hold a rigorous dual foundation: both how quantum physics and quantum circuits work from first principles, *and* how to evaluate computational claims like a seasoned numerical engineer.

| Mechanical Engineering Problem | Best Mature Classical Solver | Candidate Quantum Algorithm | Dominant Practical Quantum Bottleneck | Recommended Workflow Today |
| :--- | :--- | :--- | :--- | :--- |
| **Static Elastic FEA ($\mathbf{K}\mathbf{u} = \mathbf{f}$)** | Sparse `CHOLMOD` / `AMG-PCG` ($O(N)$) | **HHL** (`Lesson 4.1`) | QRAM input loading, $\kappa^2 \propto h^{-4}$, QEC depth, scalar-only readout ("straw") | **Classical `AMG-PCG` / Sparse LU** |
| **Modal / Minimum Potential ($\min\Pi$)** | Lanczos / Shift-Invert / `CG` | **VQE / VQLS** (`Lesson 4.2`) | Measurement shots $O(1/\epsilon^2)$, Pauli decomposition cost, $O(2^{-n})$ Barren Plateaus | **Classical Lanczos** for FEA; VQE researched for chemistry/materials |
| **Discrete Bar Catalog Sizing** | Exact **MILP Branch-and-Bound** (`HiGHS`, `Gurobi`) | **QAOA** (`Lesson 4.3`) | Soft QUBO penalty leakage, planar `SWAP` depth, lack of dual optimality certificates | **Classical MILP** for trusses today |
| **Unsteady 2D/3D High-$Re$ CFD** | Multi-GPU **D2Q9 LBM** / FVM | **Carleman Q-LBM** (`Lesson 4.4`) | Unitary linearity vs. $u^2$, breakdown when $R u_0 \ge 1$, $O(N^K)$ state blow-up | **Classical Multi-GPU LBM / FVM** |
| **Graph Search / Coupled Wave Interference / Catalysis Chemistry** | Exact diagonalization hits $2^n$ RAM wall ($n \gtrsim 45$) | **Quantum Walks ($O(\sqrt{N})$)** & **QPE Chemistry** | QEC logical qubit scale & low two-qubit gate error | **Quantum simulation & QEC research frontier!** |

---

## 4. Formula Quick-Reference Cheat Sheet

| Concept | Exact Formula / Rule | Physical / Engineering Role |
| :--- | :--- | :--- |
| **D2Q9 Moments** | $\rho = \sum_{i=0}^8 f_i$, $\quad \rho\mathbf{u} = \sum_{i=0}^8 f_i\mathbf{c}_i$ | Recovers fluid density and velocity locally at each cell |
| **LBM Kinematic Viscosity** | $\nu = c_s^2\!\left(\tau - \frac{1}{2}\right)\Delta t$, $\quad c_s^2 = \frac{1}{3}$ | Positive viscosity demands BGK relaxation time $\tau > 0.5$ |
| **Unitary Linearity Wall** | $U(2\vert\psi\rangle) = 2\,U\vert\psi\rangle$ vs. $(\mathbf{u}\cdot\nabla)\mathbf{u} \propto u^2$ | Closed quantum gates scale $2\times$, never $4\times$ |
| **Carleman Row-$k$ Equation** | $\frac{d(u^k)}{dt} = -k u^k + k R u^{k+1}$ | Converts polynomial ODEs into linear upper-bidiagonal blocks |
| **Laminar Convergence Gate** | $R\,u_0 < 1$ (truncation tail $\sim (R u_0)^K$) | Above $R u_0 \ge 1$, inertia dominates damping & finite-$K$ Carleman fails |
| **Tensor Dimension Cost** | $\text{dim}(\mathbf{y}_K) = \sum_{k=1}^K N^k = O(N^K)$ | Multi-copy tensor state size scales as power $K$ of grid cells $N$ |

---

## 5. Common Misconceptions & Pitfalls

| Misconception | Reality Check (Why It Breaks) |
| :--- | :--- |
| **"LBM streaming & collision are linear particle rules, so Q-LBM works directly on any Reynolds number."** | Streaming IS linear permutation, **but equilibrium $f_i^{\text{eq}}$ hides quadratic $(\mathbf{c}_i\cdot\mathbf{u})^2$ collision**—making high-$Re$ LBM just as nonlinear as Navier–Stokes! |
| **"Just measure LBM qubit speeds on a CPU every step, update collision, and reload."** | State tomography costs $O(N/\epsilon^2)$ shots *every* tick plus $O(N)$ circuit reloading, running dramatically slower than native classical GPUs. |
| **"Increasing Carleman order $K$ always stabilizes high-$Re$ turbulence on quantum hardware."** | Even for scalar $\frac{du}{dt} = -u + R u^2$, eigenvalues of $\mathbf{A}_K$ stay strictly negative ($\lambda_k = -k$), guaranteeing wrong decay once true flow diverges ($R u_0 > 1$), while memory explodes as $O(N^K)$! |
| **"Learning quantum mechanics and Qiskit was pointless if classical FEA/CFD still wins today."** | Understanding linear Hilbert spaces, spectral inversion, decoherence limits, and Carleman bounds equips you to **audit vendor quantum hype**, exploit genuine chemistry/materials simulations, and master fault-tolerant primitives as hardware matures! |

---

## 6. Self-Check Practice Problems

### Problem 1 — D2Q9 Macroscopic Density, Velocity & BGK Viscosity
At one interior lattice node of a D2Q9 channel simulation ($\Delta x = \Delta t = 1$, $c_s^2 = 1/3$, $\tau = 0.65$), the 9 particle weights read:
$f_0 = 0.40$, $f_1(+x) = 0.18$, $f_3(-x) = 0.08$, $f_2(+y) = f_4(-y) = 0.11$, and all four diagonals $f_5 = f_6 = f_7 = f_8 = 0.03$.  
(a) Compute exact macroscopic density $\rho$, horizontal momentum $\rho u_x$, and velocity components $(u_x, u_y)$.  
(b) Compute kinematic viscosity $\nu$ and check the BGK stability limit ($\tau > 0.5$).

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Macroscopic density & velocity:**
   $$\rho = 0.40 + 0.18 + 0.08 + 2(0.11) + 4(0.03) = 0.40 + 0.26 + 0.22 + 0.12 = \mathbf{1.00}$$
   Horizontal momentum ($\mathbf{c}_1=(+1,0), \mathbf{c}_3=(-1,0)$, $\mathbf{c}_{5,8}=(+1,\pm 1)$, $\mathbf{c}_{6,7}=(-1,\pm 1)$):
   $$\rho u_x = (+1)(0.18) + (-1)(0.08) + (+1)(0.03+0.03) + (-1)(0.03+0.03) = 0.10 + 0 = \mathbf{0.10} \implies u_x = \mathbf{0.10}$$
   Vertical momentum cancels identically by $y$-symmetry: $u_y = \mathbf{0.00}$. Notice $f^{\text{eq}}$ now computes $(0.10)^2 = 0.01$ quadratically!
2. **BGK viscosity:**
   $$\nu = c_s^2\!\left(\tau - \frac{1}{2}\right) = \frac{1}{3}(0.65 - 0.50) = \frac{0.15}{3} = \mathbf{0.050}$$
   Since $\tau = 0.65 > 0.50$, $\nu > 0$ and the explicit BGK collision stays linearly stable.

</details>

### Problem 2 — Building & Solving Order-$K = 2$ Carleman Linear Matrix by Hand
For weak laminar regime $R = 0.4$, $u_0 = 0.5$ on $\frac{du}{dt} = -u + 0.4 u^2$:  
(a) Write out the $2 \times 2$ truncated Carleman linear matrix $\mathbf{A}_2$ and initial vector $\mathbf{y}(0) = [u_0, u_0^2]^T$.  
(b) Solve the coupled upper-triangular system $\frac{d y_2}{dt} = -2 y_2$, $\frac{d y_1}{dt} = -y_1 + 0.4 y_2$ **analytically** for $y_1^{(2)}(t)$, and evaluate at $t = 1.0$ to compare with exact $u(1.0) = 0.21056$!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Order-$2$ Carleman matrix & initial condition:**
   $$\mathbf{A}_2 = \begin{bmatrix} -1 & 0.4 \\ 0 & -2 \end{bmatrix}, \qquad \mathbf{y}(0) = \begin{bmatrix} 0.50 \\ 0.25 \end{bmatrix}$$
2. **Exact analytical solution (solve bottom row upward!):**
   - Bottom row: $\frac{dy_2}{dt} = -2 y_2 \implies y_2(t) = 0.25\,e^{-2t}$.
   - Top row: $\frac{dy_1}{dt} + y_1 = 0.4(0.25\,e^{-2t}) = 0.10\,e^{-2t}$. Multiplying by integrating factor $e^t$ collapses the left side directly via the product rule $\frac{d}{dt}(e^t y_1) = e^t\left(\frac{dy_1}{dt} + y_1\right)$:
     $$\frac{d}{dt}(e^t y_1) = 0.10\,e^{-t} \implies e^t y_1(t) - 0.50 = 0.10\bigl(1 - e^{-t}\bigr) \implies y_1^{(2)}(t) = 0.60\,e^{-t} - 0.10\,e^{-2t}$$
   - Check $t = 0$: $0.60 - 0.10 = 0.50\;\checkmark$.
   - Evaluate at $t = 1.0$: $0.60(0.367879) - 0.10(0.135335) = 0.220728 - 0.013534 = \mathbf{0.20719}$ (within $1.6\%$ of exact $0.21056$ using just $K=2$ linear equations!).

</details>

### Problem 3 — Critical Reynolds Ratio $R_{\text{crit}}$ & Tensor Memory Explosion
Suppose an aerodynamics team simulates a 3D pipe bend discretized into **$N = 500{,}000$ ($5 \times 10^5$) lattice cells** using Carleman linearization with dimensionless initial disturbance $u_0 = 0.25$.  
(a) What maximum nonlinearity parameter $R_{\text{crit}}$ can sustain Carleman convergence ($R u_0 < 1$)? What happens physically if actual flow inertia pushes $R = 5.0$?  
(b) Suppose to salvage accuracy near $R = 3.6$ ($R u_0 = 0.90$), the team needs truncation order $K = 4$. How many scalar entries sit inside the order-$4$ tensor block $N^4$, and how many qubits ($\log_2(N^4)$) encode just its address space (ignoring ancillas and condition-number depth)?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Convergence threshold ($R u_0 < 1$):**
   $$R_{\text{crit}} = \frac{1}{u_0} = \frac{1}{0.25} = \mathbf{4.0}$$
   At $R = 5.0$, $R u_0 = 1.25 > 1$: quadratic convection exceeds damping ($\frac{du}{dt}\big\vert_0 > 0$), causing exact solutions to surge upward while all negative eigenvalues ($\lambda_k = -k$) of truncated Carleman matrices decay wrongly toward zero!
2. **Tensor block size at $K = 4$:**
   $$N^4 = (5 \times 10^5)^4 = 625 \times 10^{20} = \mathbf{6.25 \times 10^{22}\text{ variables}}$$
   While logarithmically this fits in $\lceil\log_2(6.25\times 10^{22})\rceil \approx \mathbf{76\text{ logical system qubits}}$, conditioning of the $6.25\times 10^{22}$-dimensional matrix plus $R u_0 = 0.90$ precision requirements still runs cleanly slower/harder than mature classical multi-GPU LBM solvers executing $500{,}000$ cells natively at $100+$ timesteps/second!

</details>

### Problem 4 — Engineering Executive Audit (Course Capstone Decision Scenario)
An aerospace startup pitches a press release claiming: *"Our 50-qubit noisy quantum processor will run 10-million-cell turbulent airfoil CFD ($Re = 2 \times 10^6$) and full structural wing FEA ($N = 10^7$ stress nodes) 1,000,000$\times$ faster than classical supercomputers next year."*  
Using exact concepts from Lessons 4.1–4.4 and Module 3, write a **four-bullet technical rebuttal** citing the exact mathematical and hardware bottlenecks.

<details>
<summary>Show Step-by-Step Technical Rebuttal</summary>

1. **NISQ Coherence Ceiling (Lesson 3.3 & 4.1):** $50$ un-error-corrected physical qubits with $\sim 99.5\%$ 2-qubit CNOT fidelity sustain only $N_{\text{2Q}} \sim 10^2\text{–}10^3$ gates before $F \approx (1 - \epsilon_2)^{N_{\text{2Q}}} \to 0$; fault-tolerant HHL/Carleman algorithms require thousands of QEC logical qubits and millions of physical qubits.
2. **FEA Readout Straw & $\kappa^2$ Blow-Up (Lesson 4.1):** HHL cannot output $10^7$ wing nodal stresses in $\log N$ time (tomography forces $\Omega(N)$ runs), arbitrary mesh loading assumes unbuilt QRAM, and bending-plate stiffness $\kappa \propto h^{-4}$ crushes post-selection unless classically preconditioned.
3. **VQE / QAOA Noise & Barren Plateaus (Lessons 4.2 & 4.3):** Variational algorithms suffer $O(1/\epsilon^2)$ shot overhead, `SWAP` routing depth on non-planar trusses, and $O(2^{-n})$ flat gradients on unstructured $50$-qubit circuits ($2^{-50} \approx 10^{-15}$).
4. **Turbulent CFD Nonlinearity Wall (Lesson 4.4):** At $Re = 2 \times 10^6$, inertial convection $(\mathbf{u}\cdot\nabla)\mathbf{u}$ dominates viscous dissipation far beyond the $R u_0 < 1$ Carleman convergence threshold—so finite-order Carleman linearization breaks down mathematically while classical multi-GPU LBM/FVM solves the turbulent airfoil reliably today!

</details>

---

## Summary Checklist
- D2Q9 Lattice Boltzmann separates into **linear reversible streaming** and **quadratic BGK equilibrium collision** ($\nu = c_s^2(\tau - 1/2)\Delta t$, $c_s^2 = 1/3$).
- Because quantum gates obey **strict linearity** ($U(2\vert\psi\rangle) = 2 U\vert\psi\rangle$), quadratic convection requires $O(N/\epsilon^2)$ measure-reload cycles or **Carleman tensor linearization** ($O(N^K)$ dimensions).
- Truncated Carleman ($K = 2, 4$) tracks weak laminar flow ($R u_0 = 0.20 < 1$) accurately, but fails when high convective inertia ($R u_0 = 1.25 > 1$) dominates viscosity.
- True engineering mastery pairs classical GPU/FEA/MILP workhorses with realistic, hype-free evaluation of fault-tolerant quantum primitives.
