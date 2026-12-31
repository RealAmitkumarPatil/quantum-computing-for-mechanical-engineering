# Module 5, Lesson 5.5: QAOA for Discrete Truss Sizing — Binary Catalog Optimization vs. MILP

**Course Bridge:** In `Lesson 5.4`, displacements $u_i \in \mathbb{R}$ were continuous variables smoothly minimizing total potential energy $\Pi(\mathbf{u})$. Structural optimization, however, often jumps from smooth calculus to **combinatorial integer choices**: steel suppliers only stock discrete catalog bar sizes—say *Light I-beam* ($x_i = 0$) or *Heavy I-beam* ($x_i = 1$). Across $M$ structural members, that leaves $2^M$ discrete configurations! With $M = 100$ bars, brute-force enumeration requires $2^{100} \approx 1.27 \times 10^{30}$ FEA solves.

The **Quantum Approximate Optimization Algorithm (QAOA)**—paired directly with **Project 3 Part C** (`projects/project_03_truss_fea_hhl_qaoa/`)—translates discrete catalog choices (**QUBO**: *Quadratic Unconstrained Binary Optimization*) into diagonal Ising Pauli spin Hamiltonians ($H_C$) and alternates phase-tagging rotations with transverse quantum mixers to amplify low-cost structural designs through interference. Just as importantly, **engineering honesty** demands comparing QAOA step by step against industrial Mixed-Integer Linear Programming (**MILP** Branch-and-Bound) solvers and exposing two practical barriers: **soft-penalty constraint leakage** and planar **`SWAP` routing depth**.

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. **Formulate discrete structural sizing as a QUBO problem**, converting binary design variables $x_i \in \{0, 1\}$ and structural load-bearing constraints into quadratic penalty weights $P\bigl(\sum x_i - k\bigr)^2$ using binary idempotency $x_i^2 = x_i$.
2. **Map QUBO costs exactly into Pauli-$Z$ Ising spin Hamiltonians $H_C$** via $x_i = \frac{1 - Z_i}{2}$ and verify diagonal eigenvalues directly across all bitstrings.
3. **Synthesize QAOA circuits layer by layer**, deriving exact gate decompositions ($R_Z$ and $R_{ZZ} = \text{CNOT}\text{--}R_Z\text{--}\text{CNOT}$) for cost separator $U_C(\gamma) = e^{-i\gamma H_C}$ and transverse mixer $U_M(\beta) = e^{-i\beta\sum X_i}$.
4. **Compute and interpret QAOA interference amplitudes** across depths $p = 1$ ($81.0\%$) and $p = 2$ ($99.7\%$) on Project 3's 2-bar truss relative to the $25\%$ uniform random baseline.
5. **Audit QAOA realistically against Classical Branch-and-Bound MILP**, diagnosing penalty-tuning failures, hardware `SWAP` overhead on dense trusses, and variational parameter challenges.

---

## 0. Warm-Up & Mechanical Engineering Bridge: Binary Catalog Bars to QUBO

Consider choosing discrete steel cross-sections $x_1, x_2 \in \{0, 1\}$ for two candidate truss bars ($x_i = 1$ selects Bar $i$ / upgrades to the heavier section; $x_i = 0$ leaves it out / light):
- Bar 1 costs **$1$ mass unit** ($+x_1$).
- Bar 2 costs **$2$ mass units** ($+2x_2$).
- Engineering strength requirement: **exactly one bar must carry the load** ($x_1 + x_2 = 1$). Having $0$ bars triggers structural collapse, while purchasing both ($x_1 + x_2 = 2$) wastes excess steel.

Because quantum annealers and QAOA optimize **unconstrained** bitstrings, we fold the equality constraint into the objective as a **quadratic penalty** multiplied by penalty stiffness weight $P > 0$ (here $P = 4$):
$$C(x_1, x_2) = x_1 + 2x_2 + 4(x_1 + x_2 - 1)^2$$

### Worked Example 1 — QUBO Simplification ($x_i^2 = x_i$) & Exact Exhaustive Enumeration
Expand $(x_1 + x_2 - 1)^2$ algebraically:
$$(x_1 + x_2 - 1)^2 = x_1^2 + x_2^2 + 2x_1 x_2 - 2x_1 - 2x_2 + 1$$
Apply the fundamental **binary bit rule**: for $x_i \in \{0, 1\}$, $0^2 = 0$ and $1^2 = 1$, so **$x_i^2 = x_i$ always**! Replace $x_1^2 \to x_1$ and $x_2^2 \to x_2$:
$$(x_1 + x_2 - 1)^2 = -x_1 - x_2 + 2x_1 x_2 + 1$$
Multiply by $P = 4$ and add linear steel weights $x_1 + 2x_2$:
$$C(x_1, x_2) = x_1 + 2x_2 + 4(-x_1 - x_2 + 2x_1 x_2 + 1) = \boxed{4 - 3x_1 - 2x_2 + 8 x_1 x_2}$$

Evaluate all $2^2 = 4$ binary catalog combinations directly (verifying exact agreement with raw $x_1 + 2x_2 + 4(x_1 + x_2 - 1)^2$):

| Binary Design $(x_1, x_2)$ | Engineering Interpretation | Constraint $(x_1+x_2-1)^2$ | Raw Objective | QUBO Formula $4 - 3x_1 - 2x_2 + 8x_1 x_2$ |
| :--- | :--- | :--- | :--- | :--- |
| `(0, 0)` $\to \vert 00\rangle$ | **0 bars** (structural collapse!) | $1$ ($\times 4$) | $0 + 0 + 4 = \mathbf{4.0}$ | $4 - 0 - 0 + 0 = \mathbf{4.0}$ |
| **`(1, 0)` $\to \vert 10\rangle$** | **Bar 1 only (optimal light design)** | $0$ ($\times 4$) | $1 + 0 + 0 = \mathbf{1.0\;\star}$ | $4 - 3 - 0 + 0 = \mathbf{1.0\;\star}$ |
| `(0, 1)` $\to \vert 01\rangle$ | Bar 2 only (valid, heavier) | $0$ ($\times 4$) | $0 + 2 + 0 = \mathbf{2.0}$ | $4 - 0 - 2 + 0 = \mathbf{2.0}$ |
| `(1, 1)` $\to \vert 11\rangle$ | Both bars (redundant heavy) | $1$ ($\times 4$) | $1 + 2 + 4 = \mathbf{7.0}$ | $4 - 3 - 2 + 8 = \mathbf{7.0}$ |

Unique feasible minimum sits cleanly at **$(x_1, x_2) = (1, 0)$ ($\vert 10\rangle$)** with cost **$C = 1.0$**!

---

## 1. Exact QUBO-to-Ising Translation ($x_i = \frac{1 - Z_i}{2}$)

Quantum gates act natively on Pauli spin operators $Z_i = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ whose eigenvalues are $+1$ (on $\vert 0\rangle$) and $-1$ (on $\vert 1\rangle$), whereas classical engineering bits take values $0$ and $1$. Bridge them linearly:
$$x_i = \frac{1 - Z_i}{2} \implies \begin{cases} \text{state }\vert 0\rangle\,(Z_i = +1) \implies x_i = \frac{1 - 1}{2} = 0 \\ \text{state }\vert 1\rangle\,(Z_i = -1) \implies x_i = \frac{1 - (-1)}{2} = 1 \end{cases}$$

### Worked Example 2 — Translating Project 3's Truss to Ising Spin Hamiltonian $H_C$
Substitute $x_1 = \frac{1 - Z_1}{2}$ and $x_2 = \frac{1 - Z_2}{2}$ directly into $C(x_1, x_2) = 4 - 3x_1 - 2x_2 + 8 x_1 x_2$:
1. **Linear terms:**
   $$4 - \frac{3}{2}(1 - Z_1) - \frac{2}{2}(1 - Z_2) = 4 - 1.5 + 1.5 Z_1 - 1.0 + 1.0 Z_2 = 1.5\,I + 1.5 Z_1 + 1.0 Z_2$$
2. **Quadratic cross-coupling term ($8 x_1 x_2$):**
   $$8\left(\frac{1 - Z_1}{2}\right)\left(\frac{1 - Z_2}{2}\right) = 2(1 - Z_1 - Z_2 + Z_1 Z_2) = 2.0\,I - 2.0 Z_1 - 2.0 Z_2 + 2.0 Z_1 Z_2$$
3. **Sum both parts carefully:**
   $$\boxed{H_C = (1.5 + 2.0)I + (1.5 - 2.0)Z_1 + (1.0 - 2.0)Z_2 + 2.0 Z_1 Z_2 = 3.5\,I - 0.5\,Z_1 - 1.0\,Z_2 + 2.0\,Z_1 Z_2}$$

Verify all four diagonal energies of $H_C$ in Project 3 (`CANONICAL_H_C`):
- On $\vert 00\rangle$ ($Z_1=+1, Z_2=+1$): $3.5 - 0.5 - 1.0 + 2.0 = \mathbf{4.0}\;\checkmark$
- On $\vert 01\rangle$ ($Z_1=+1, Z_2=-1$): $3.5 - 0.5 + 1.0 - 2.0 = \mathbf{2.0}\;\checkmark$
- On $\vert 10\rangle$ ($Z_1=-1, Z_2=+1$): $3.5 + 0.5 - 1.0 - 2.0 = \mathbf{1.0}\;\checkmark$
- On $\vert 11\rangle$ ($Z_1=-1, Z_2=-1$): $3.5 + 0.5 + 1.0 + 2.0 = \mathbf{7.0}\;\checkmark$

---

## 2. Inside QAOA: Phase Separation, X-Mixer Interference & Circuit Synthesis

Notice a puzzle: because $H_C$ is purely diagonal, its time evolution $U_C(\gamma) = e^{-i\gamma H_C}$ only rotates complex phases without changing $\lvert\text{amplitude}\rvert^2$ at all! Why doesn't QAOA stay stuck at $25\% / 25\% / 25\% / 25\%$?

Because QAOA (invented by **Farhi, Goldstone, and Gutmann, 2014**) borrows an insight straight out of mechanical wave optics and discrete adiabatic evolution: **alternate phase tagging with bit-flip mixing**!

<!-- FLOW_VISUAL: QAOA Phase Separator and Mixer Interference | Duration: 8s | Conceptual visualization depicting four equal truss design bars accumulating phase rotations proportional to their structural cost C(x) before an X-mixer gate interferes phases constructively onto the minimum-cost bar |10> -->

Walk through the circuit recipe repeated for $p$ alternating layers (`gammas = [γ_1..γ_p]`, `betas = [β_1..β_p]`):
1. **Equal Superposition Initialization:** Apply Hadamards $H^{\otimes n}$ to $\vert 00\rangle \implies \vert +\rangle^{\otimes 2} = \frac{1}{2}(\vert 00\rangle + \vert 01\rangle + \vert 10\rangle + \vert 11\rangle)$, giving uniform $25\%$ random guessing baseline.
2. **Cost Phase Separator $U_C(\gamma) = e^{-i\gamma H_C}$:** Leaves bit probabilities untouched while imprinting cost-proportional clock phase $e^{-i\gamma C(x)}$ onto each basis design $\vert x\rangle$.  
   Ignoring unobservable global phase $e^{-i 3.5\gamma I}$, translate each Pauli term into exact hardware gates (recall Qiskit convention $R_Z(\alpha) = e^{-i\frac{\alpha}{2} Z}$, $R_{ZZ}(\alpha) = e^{-i\frac{\alpha}{2} Z\otimes Z}$):
   - $-0.5\gamma Z_1 \implies R_Z(-1.0\gamma)$ on Wire 1;
   - $-1.0\gamma Z_2 \implies R_Z(-2.0\gamma)$ on Wire 2;
   - $+2.0\gamma Z_1 Z_2 \implies R_{ZZ}(+4.0\gamma)$ synthesized explicitly as **`CNOT(1→2) — R_Z(4γ) on Wire 2 — CNOT(1→2)`**!
3. **Transverse Bit-Flip Mixer $U_M(\beta) = e^{-i\beta (X_1 + X_2)}$:** Executes parallel $R_X(2\beta)$ rotations simultaneously on every qubit (`rx(2*beta)` in Project 3 `simulation.py`), scrambling neighbors together so cost-tagged phases interfere constructively onto low-cost states and cancel high-cost states!

### Worked Example 3 — Exact Project 3 $p = 1$ vs. $p = 2$ QAOA Results & Penalty-Failure Trap
1. **Project 3 exact $p = 1$ and $p = 2$ truss optimization (`simulation.py`):**
   - **Baseline ($p = 0$):** Uniform $\vert +\rangle^{\otimes 2}$ guesses optimal $\vert 10\rangle$ only **$25.0\%$** of shots, expected cost $\langle H_C\rangle = \frac{4+2+1+7}{4} = \mathbf{3.500}$.
   - **Single QAOA round ($p = 1$, $\gamma_1 \approx 2.2045\text{ rad}$, $\beta_1 \approx 2.2261\text{ rad}$):**  
     Phase separator rotates basis states by angles $-8.818, -4.409, -2.2045, -15.4315\text{ rad}$; applying $R_X(2\beta_1) \otimes R_X(2\beta_1)$ channels amplitudes straight into optimal light design:
     $$P(\vert 10\rangle) = \mathbf{81.04\%}, \quad P(\vert 01\rangle) = 11.18\%, \quad P(\vert 00\rangle) = 6.84\%, \quad P(\vert 11\rangle) = 0.94\%, \quad \langle H_C\rangle = \mathbf{1.373}$$
   - **Two QAOA rounds ($p = 2$, BFGS-tuned angles):** Interference concentrates **$P(\vert 10\rangle) = \mathbf{99.66\%}$** ($\sim 99.7\%$ across $10{,}000$ Qiskit `StatevectorSampler` shots!), slashing invalid leakage below $0.4\%$!
2. **Constraint Leakage Pitfall — What Happens When Penalty Weight $P$ Is Too Small?**  
   Suppose an engineer carelessly picks penalty stiffness $P = 0.5$ instead of $P = 4$:
   $$C_{\text{bad}}(x_1, x_2) = x_1 + 2x_2 + 0.5(x_1 + x_2 - 1)^2$$
   Evaluate all four designs:
   - `(0, 0)` collapse: $0 + 0 + 0.5(1) = \mathbf{0.50}$!
   - `(1, 0)` valid bar 1: $1 + 0 + 0 = \mathbf{1.00}$.
   - `(0, 1)` valid bar 2: $0 + 2 + 0 = 2.00$.
   - `(1, 1)` redundant: $3 + 0.5(1) = 3.50$.
   Because **$0.50 < 1.00$**, even a **perfect quantum computer** finds `(0, 0)`—recommending total **structural collapse** just to save bar mass! You must set $P$ strictly larger than the maximum possible cost reduction across violated bars (here $P > 2$), yet not so huge ($P = 10{,}000$) that dynamic phase wrapping destroys optimizer smoothness!

---

## 3. Physics Integrity Check: QAOA vs. Classical MILP & Hardware Limits

<!-- FLOW_VISUAL: QAOA Barren Angles vs Classical Branch and Bound | Duration: 9s | Conceptual visualization contrasting QAOA variational wave amplification across a combinatorial rugged cost landscape against classical branch-and-bound pruning tree searching catalog truss cross-sections -->

Should structural optimization groups replace `Gurobi`, `HiGHS`, or `SCIP` Branch-and-Bound Mixed-Integer Linear Programming (**MILP**) solvers with shallow NISQ QAOA today? **Absolutely not—here is why:**

1. **Circuit Depth vs. Bar Connectivity (`SWAP` Overhead):**  
   In a planar finite-element bridge truss where Node 1 connects across long diagonal braces to Nodes 8, 12, and 25, every $Z_i Z_j$ coupling needs a 2-qubit $R_{ZZ}$ interaction. On 2D nearest-neighbor superconducting chips (`Lesson 3.3`), each non-adjacent bar coupling forces chains of **`SWAP` gates** ($1\text{ SWAP} = 3\text{ CNOTs}$!). By $M = 30\text{--}50$ coupled bars, two-qubit depth explodes far past NISQ $(1 - \epsilon_2)^{N_{\text{2Q}}}$ survival limits.
2. **Classical Branch-and-Bound Gives Certified Optimality Gaps:**  
   On linear or linearized formulations, LP relaxations and cutting planes prune suboptimal discrete branches rigorously and provide **certified global optimality gaps** (often fast on sparse instances, though discrete sizing is NP-hard and nonlinear truss constraints require linearization or MINLP; solve times are instance-dependent)—whereas NISQ QAOA is an **unproven variational heuristic** with no provable optimality guarantee at fixed finite $p$.
3. **Soft Constraints Leak Infeasible Designs:**  
   MILP enforces hard stress, buckling, and equilibrium constraints ($x_1 + x_2 = 1$) natively. QUBO penalties require delicate penalty scaling $P$ and still risk outputting collapsed `00` shots if hardware noise or insufficient depth blurs the wavepacket.
4. **Honest Research Frontier:** Where QAOA stays scientifically active involves dense spin-glass / MaxCut / non-convex graph topologies lacking tight linear relaxations, warm-started initial states, and high-connectivity neutral-atom / trapped-ion architectures—**always benchmarked fairly against classical Branch-and-Bound!**

| Comparison Criterion | Classical **MILP (Branch-and-Bound)** | Simulated Annealing (Classical) | Quantum **QAOA** |
| :--- | :--- | :--- | :--- |
| **Optimality Proof** | **Yes** (exact LP dual lower bound gap) | No (stochastic heuristic) | No (variational bound only) |
| **Equality Constraints** | Exact native linear inequalities | Soft penalties | Soft QUBO penalties ($P(\sum x - k)^2$) |
| **Hardest Bottleneck** | Exponential worst-case branching tree on dense coupled instances | Slow cooling across narrow barriers | Two-qubit `SWAP` depth, $T_2$ noise, outer $(\gamma, \beta)$ barren angles |
| **Current Engineering Use** | **Standard for truss catalog sizing today** | Quick metaheuristic prototyping | Small-scale research & benchmark algorithms |

---

## 4. Formula Quick-Reference Cheat Sheet

| Concept | Exact Formula / Gate | Physical / Structural Role |
| :--- | :--- | :--- |
| **Binary Idempotency** | $x_i^2 = x_i$ for $x_i \in \{0, 1\}$ | Collapses quadratic squares into linear terms inside QUBO |
| **Spin Mapping** | $x_i = \frac{1 - Z_i}{2}$ ($\vert 0\rangle\to 0$, $\vert 1\rangle\to 1$) | Translates binary bits into Pauli spin-$Z$ Hamiltonian $H_C$ |
| **2-Bar Truss Ising** | $H_C = 3.5I - 0.5Z_1 - 1.0Z_2 + 2.0Z_1 Z_2$ | Locks optimal light bar $\vert 10\rangle$ at lowest eigenvalue $1.0$ |
| **Phase Separator** | $U_C(\gamma) = e^{-i\gamma H_C}$ (`R_Z`, `CNOT–R_Z–CNOT`) | Tags each truss design with phase proportional to structural cost |
| **Transverse Mixer** | $U_M(\beta) = e^{-i\beta\sum X_i} = R_X(2\beta)^{\otimes n}$ | Drives bit-flip interference onto minimum-cost states |
| **Approximation Ratio** | $r_{\text{approx}} = \frac{C_{\max} - \langle H_C\rangle}{C_{\max} - C_{\min}}$ | Measures closeness to optimal design ($1.0 =$ perfect ground hit) |

---

## 5. Common Misconceptions & Pitfalls

| Misconception | Reality Check (Why It Breaks) |
| :--- | :--- |
| **"Phase separator $U_C(\gamma)$ alone changes measurement probabilities."** | Diagonal $Z$ gates only shift complex phases ($\lvert e^{-i\gamma E}\rvert^2 = 1$). Without transverse $X$-mixer $U_M(\beta)$, every outcome probability remains locked at uniform $25\%$! |
| **"Any positive penalty weight $P > 0$ enforces $x_1 + x_2 = 1$."** | If $P$ is too small (e.g., $P = 0.5 < c_{\min}$), violating the constraint (`00` collapse!) becomes cheaper than paying for a valid bar! Penalty $P$ must dominate objective savings. |
| **"Huge penalty weight $P = 10^6$ is always safer in QAOA."** | Extreme $P$ makes tiny angle steps $\Delta\gamma$ wrap phases $e^{-i\gamma P}$ violently through $2\pi$ while creating steep narrow energy cliffs that cripple classical optimizers. |
| **"QAOA automatically beats classical integer optimization on industrial trusses."** | On linearized formulations, MILP Branch-and-Bound with cutting planes provides certified optimality gaps (often fast on sparse instances, though runtime is instance-dependent and NP-hard), whereas dense `SWAP` chains and gate errors cap raw NISQ QAOA. |

---

## 6. Self-Check Practice Problems

### Problem 1 — 3-Bar Discrete Bridge Sizing QUBO to Ising Translation
Consider choosing **two active bars out of three candidates** ($x_1 + x_2 + x_3 = 2$, $x_i \in \{0, 1\}$) with individual catalog costs $c = (2, 3, 5)$ and penalty weight $P = 6$:
$$C(x_1, x_2, x_3) = 2x_1 + 3x_2 + 5x_3 + 6(x_1 + x_2 + x_3 - 2)^2$$
1. Expand $(x_1 + x_2 + x_3 - 2)^2$ using $x_i^2 = x_i$ to write $C$ in simplified QUBO polynomial form $c_0 + \sum a_i x_i + \sum_{i<j} b_{ij} x_i x_j$.
2. Substitute $x_i = \frac{1 - Z_i}{2}$ to derive exact Ising spin coefficients $H_C = h_0 I + h_1 Z_1 + h_2 Z_2 + h_3 Z_3 + J(Z_1 Z_2 + Z_1 Z_3 + Z_2 Z_3)$.
3. Identify the unique optimal bitstring $\vert x_1 x_2 x_3\rangle$ and verify its $H_C$ eigenvalue!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Simplified QUBO ($x_i^2 = x_i$):**
   $$(x_1+x_2+x_3-2)^2 = \sum x_i^2 + 2(x_1x_2 + x_1x_3 + x_2x_3) - 4\sum x_i + 4 = 4 - 3(x_1 + x_2 + x_3) + 2(x_1x_2 + x_1x_3 + x_2x_3)$$
   Multiply by $P = 6$ and add $2x_1 + 3x_2 + 5x_3$:
   $$C(x_1, x_2, x_3) = \mathbf{24 - 16x_1 - 15x_2 - 13x_3 + 12(x_1 x_2 + x_1 x_3 + x_2 x_3)}$$
2. **Exact Ising translation ($x_i = \frac{1-Z_i}{2}$, $x_i x_j = \frac{1 - Z_i - Z_j + Z_i Z_j}{4}$):**
   - Constant term $h_0$: $24 - \frac{16+15+13}{2} + 3\left(\frac{12}{4}\right) = 24 - 22 + 9 = \mathbf{11.0}$.
   - Single-qubit fields $Z_i$: notice $+12 x_i x_j = 3(1 - Z_i - Z_j + Z_i Z_j)$ contributes $-3 Z_i$ from each of Bar $i$'s **two** pairs ($\implies -6 Z_i$)! Combining with linear $-\frac{a_i}{2} Z_i = +\frac{16}{2}, \frac{15}{2}, \frac{13}{2}$:
     $h_1 = +8 - 6 = \mathbf{+2.0}$, $h_2 = +7.5 - 6 = \mathbf{+1.5}$, $h_3 = +6.5 - 6 = \mathbf{+0.5}$.
   - Pairwise couplings: $J = \frac{12}{4} = \mathbf{+3.0}$ on all three pairs!
   $$H_C = 11.0\,I + 2.0 Z_1 + 1.5 Z_2 + 0.5 Z_3 + 3.0(Z_1 Z_2 + Z_1 Z_3 + Z_2 Z_3)$$
3. **Optimal bitstring check:** Cheapest pair of 2 bars is Bar 1 + Bar 2 ($\vert 110\rangle$, meaning $Z_1 = -1, Z_2 = -1, Z_3 = +1$):
   $$H_C(\vert 110\rangle) = 11.0 + 2.0(-1) + 1.5(-1) + 0.5(+1) + 3.0(+1 - 1 - 1) = 11 - 2 - 1.5 + 0.5 - 3 = \mathbf{5.0}$$
   Matching $2(1) + 3(1) + 5(0) + 6(2-2)^2 = \mathbf{5.0}\;\checkmark$ (beats $\vert 101\rangle \to 7$, $\vert 011\rangle \to 8$, $\vert 100\rangle \to 8$, $\vert 111\rangle \to 16$, and $\vert 000\rangle \to 24$!).

</details>

### Problem 2 — Checking QAOA Gate Synthesis ($R_{ZZ} \to \text{CNOT}\text{--}R_Z\text{--}\text{CNOT}$)
Using our 1-indexed two-bar qubits $(q_1, q_2)$ matching Worked Example 2, prove by direct $4\times 4$ diagonal action on all four computational basis states $\vert 00\rangle, \vert 01\rangle, \vert 10\rangle, \vert 11\rangle$ that applying `CNOT(1→2)`, then $R_Z(4\gamma)$ on target qubit $q_2$, then `CNOT(1→2)` implements $e^{-i 2\gamma Z_1 Z_2}$ identically!

<details>
<summary>Show Step-by-Step Solution</summary>

Track how `CNOT(1→2)` computes classical parity $q_1 \oplus q_2$ onto Wire $q_2$ before $R_Z(4\gamma) = \text{diag}(e^{-i 2\gamma}, e^{+i 2\gamma})$ applies phase:
- $\vert 00\rangle \xrightarrow{\text{CNOT}} \vert 00\rangle \xrightarrow{I\otimes R_Z(4\gamma)} e^{-i 2\gamma}\vert 00\rangle \xrightarrow{\text{CNOT}} e^{-i 2\gamma}\vert 00\rangle$ (matches $Z_1 Z_2 = +1 \implies e^{-i2\gamma}\;\checkmark$).
- $\vert 01\rangle \xrightarrow{\text{CNOT}} \vert 01\rangle \xrightarrow{I\otimes R_Z(4\gamma)} e^{+i 2\gamma}\vert 01\rangle \xrightarrow{\text{CNOT}} e^{+i 2\gamma}\vert 01\rangle$ (matches $Z_1 Z_2 = -1 \implies e^{+i2\gamma}\;\checkmark$).
- $\vert 10\rangle \xrightarrow{\text{CNOT}} \vert 11\rangle \xrightarrow{I\otimes R_Z(4\gamma)} e^{+i 2\gamma}\vert 11\rangle \xrightarrow{\text{CNOT}} e^{+i 2\gamma}\vert 10\rangle$ (matches $Z_1 Z_2 = -1\;\checkmark$).
- $\vert 11\rangle \xrightarrow{\text{CNOT}} \vert 10\rangle \xrightarrow{I\otimes R_Z(4\gamma)} e^{-i 2\gamma}\vert 10\rangle \xrightarrow{\text{CNOT}} e^{-i 2\gamma}\vert 11\rangle$ (matches $Z_1 Z_2 = +1\;\checkmark$).

</details>

### Problem 3 — Diagnosing Optimal vs. Broken Penalty Scaling
Suppose you add an expensive third catalog option with weight $c_3 = 9$ into a sizing problem requiring $x_1 + x_2 + x_3 = 1$, using objective $C(x) = 1x_1 + 2x_2 + 9x_3 + P(x_1 + x_2 + x_3 - 1)^2$.  
(a) What happens if you choose $P = 0.8$? Compare collapse cost $C(0, 0, 0)$ vs. cheapest valid design $C(1, 0, 0)$.  
(b) Prove mathematically what minimum strict integer threshold $P_{\min}$ guarantees `(0, 0, 0)` can **never** beat even the worst valid single-bar option $x = (0, 0, 1)$? *(Check both $(0,0,0)$ vs. $(1,0,0)$ and $(0,0,1)$ carefully!)*

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Test $P = 0.8$:**
   - Invalid collapse `(0,0,0)`: $C = 0 + 0.8(0 - 1)^2 = \mathbf{0.80}$.
   - Cheapest valid `(1,0,0)`: $C = 1 + 0 = \mathbf{1.00}$.
   Because $0.80 < 1.00$, the optimizer picks collapse `(0,0,0)`!
2. **Exact safety threshold:**
   - Guaranteeing invalid `(0,0,0)` (`C = P`) cannot beat true optimum `(1,0,0)` (`C = 1`) requires **$P > 1$**.
   - Even stricter (often used cleanly in QUBO design so *no* invalid state undercuts any valid candidate up to max valid cost $c_{\max} = 9$): making $P > \max(c_i) = \mathbf{9}$ (e.g., $P = 10$) ensures **every** valid single-bar design (`cost ≤ 9`) strictly outranks **every** zero-bar or double-bar infeasible bitstring (`cost ≥ P = 10`)! Notice $P > c_1 = 1$ already prevents global optimum takeover, while $P > 9$ cleanly separates the feasible subspace below the infeasible ceiling.

</details>

### Problem 4 — Counting Hardware CNOTs & `SWAP` Overhead on a 10-Bar Truss
Suppose a 10-bar planar bridge truss couples every bar in an all-to-all $Z_i Z_j$ penalty constraint $\bigl(\sum_{i=1}^{10} x_i - 4\bigr)^2$ on a quantum chip whose physical qubits sit only in a 1D chain ($q_1\text{--}q_2\text{--}\dots\text{--}q_{10}$). Each logical $R_{ZZ}$ pair requires $2$ CNOTs, and routing all $\binom{10}{2} = 45$ pairs along a linear chain with a Swap network adds $\sim 45$ `SWAP` gates ($1\text{ SWAP} = 3\text{ CNOTs}$).  
Compute total 2-qubit CNOT count for a single $p = 3$ QAOA circuit, and estimate zero-error survival $F = (1 - \epsilon_2)^{N_{\text{2Q}}}$ with $\epsilon_2 = 0.005$ ($99.5\%$ CNOT fidelity). Compare briefly against classical Branch-and-Bound!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **CNOT count per $p = 1$ layer:**
   - Direct couplings: $45 \text{ pairs} \times 2\text{ CNOTs/pair} = 90\text{ CNOTs}$.
   - Swap-network routing (`45 SWAPs * 3 CNOTs`): $45 \times 3 = 135\text{ CNOTs}$.
   - Total per QAOA round: $90 + 135 = \mathbf{225\text{ CNOTs/layer}}$.
2. **Total 2-qubit gates for $p = 3$ layers & survival probability:**
   $$N_{\text{2Q}} = 3 \times 225 = \mathbf{675\text{ CNOTs}}$$
   $$F \approx (0.995)^{675} \approx e^{-3.383} \approx \mathbf{3.4\%}$$
   Even for a tiny **10-bar** truss, $>96\%$ of shots suffer at least one hardware error! Meanwhile a classical Branch-and-Bound MILP solver resolves a 10-bar discrete sizing problem in **under 1 millisecond** with a mathematical optimality proof.

</details>

---

## Summary Checklist
- Binary sizing $x_i \in \{0, 1\}$ simplifies via $x_i^2 = x_i$ into a quadratic QUBO polynomial and maps via $x_i = (1 - Z_i)/2$ cleanly to diagonal Pauli Hamiltonian $H_C$.
- Project 3's 2-bar truss QUBO $C = x_1 + 2x_2 + 4(x_1+x_2-1)^2$ yields exact $H_C = 3.5I - 0.5Z_1 - 1.0Z_2 + 2.0Z_1 Z_2$ with optimal bar $\vert 10\rangle$ at cost $1.0$.
- Alternating cost phases $e^{-i\gamma H_C}$ with $X$-mixers $e^{-i\beta\sum X_i}$ boosts $\vert 10\rangle$ probability from $25\%$ ($p=0$) to $81.0\%$ ($p=1$) and $99.7\%$ ($p=2$).
- Honest industrial benchmarking pairs QAOA strictly against **Branch-and-Bound MILP**, noting soft-penalty leakage and planar `SWAP` depth overhead.
