# Module 5, Lesson 3: LCU, Block Encoding & Quantum Singular Value Transformation (QSVT)

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 5 — Scientific Computing & Mechanical Engineering Quantum Algorithms  
**Estimated Reading & Problem Time:** 75–90 minutes  
**University Alignment:** UC Berkeley Math 275 (Lin Lin), Caltech Ph 219, MIT 8.370  
**Paired Interactive Lab:** `web/lesson_sci_02.html` (`QSVT Chebyshev Matrix Inversion & Scaling Lab`)

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Contrast **HHL's $O(\kappa^2 / \epsilon)$ linear-solver bottleneck** against modern **post-HHL quantum linear algebra**, explaining how **Linear Combinations of Unitaries (`LCU`)** embeds non-unitary stiffness matrices $\mathbf{K} = \sum_j \alpha_j U_j$ into clean unitary circuits with 1-norm subnormalization $\alpha = \sum_j \lvert\alpha_j\rvert$.
2. Build an **explicit 2-qubit Block Encoding circuit** (`PREPARE` + `SELECT` + `PREPARE†`) for our toy 2-bar truss stiffness matrix $\mathbf{K} = 3I - X$ ($\alpha = 4$), proving $(\langle 0\rvert_a \otimes I) U_K (\lvert 0\rangle_a \otimes I) = \mathbf{K}/4$ identically to machine precision.
3. Explain **Quantum Signal Processing (QSP)** and **Quantum Singular Value Transformation (QSVT)**—applying odd Chebyshev polynomials $P_d(\mathbf{K}/\alpha) \approx c(\mathbf{K}/\alpha)^{-1}$ directly to matrix singular values using alternating signal rotations $W(x)$ and programmable phase angles $\Phi$.
4. Prove why QSVT achieves **exponentially faster precision convergence** ($O(\kappa \log(1/\epsilon))$ vs. HHL $O(\kappa^2/\epsilon)$), link it directly to **Chebyshev polynomial preconditioning in Conjugate Gradient FEA**, and still apply honest engineering caveats (subnormalization $\alpha$, post-selection amplitude amplification, and QRAM/readout straw limits).

---

## 0. Basic Algebra Warm-Up: Embedding a Non-Orthogonal Stiffness Matrix Inside a Bigger Unitary

Wait: quantum computers can ONLY run unitary gates ($U^\dagger U = I$, singular values strictly equal to $1$!). Yet our 2-bar truss FEA stiffness matrix $\mathbf{K} = \begin{bmatrix} 3 & -1 \\ -1 & 3 \end{bmatrix}$ has eigenvalues $\lambda_1 = 2, \lambda_2 = 4$—nowhere near unitary!

How do you feed a **non-unitary** stiffness matrix $\mathbf{K}$ into a unitary quantum chip without losing HHL's expensive $O(1/\epsilon)$ QPE clock circuit?

Look at a simple $2\times 2$ scalar warm-up (**Unitary Dilation**): pick any real scalar $x \in [-1, 1]$ (which is non-unitary whenever $\lvert x\rvert < 1$!). Embed $x$ into the **top-left corner** of a larger $2\times 2$ rotation matrix:

$$W(x) = \begin{bmatrix} x & -\sqrt{1 - x^2} \\ \sqrt{1 - x^2} & x \end{bmatrix} \implies W(x)^T W(x) = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I$$

Even though $x$ alone is non-unitary, **$W(x)$ is strictly unitary!** Whenever you start the auxiliary ancilla bit in $\lvert 0\rangle_a$ and measure $\lvert 0\rangle_a$ at the end (top-left block!), the matrix applied to your system is **literally $x$**!

Scaling up from a scalar $x$ to an $N\times N$ stiffness matrix $\mathbf{A}$ with operator norm scaled by factor $\alpha \ge \lVert \mathbf{A}\rVert_2$ yields a **Block Encoding** (**UC Berkeley Math 275**):

$$U_A = \begin{bmatrix} \mathbf{A}/\alpha & * \\ * & * \end{bmatrix} \iff (\langle 0\rvert_a \otimes I)\, U_A\, (\lvert 0\rangle_a \otimes I) = \frac{\mathbf{A}}{\alpha}$$

### 0.1 Worked Example 1: Explicit 2-Qubit LCU Block Encoding of Toy Truss $\mathbf{K} = 3I - X$

Look back at our famous 2-DOF symmetric bar truss stiffness matrix from Lesson 5.2 (HHL) and Lesson 5.4 (VQE):

$$\mathbf{K} = \begin{bmatrix} 3 & -1 \\ -1 & 3 \end{bmatrix} = 3 I + 1 (-X), \qquad \alpha = \lvert 3\rvert + \lvert 1\rvert = \mathbf{4}$$

Can we construct the **exact** 2-qubit unitary block encoding $U_K$ with $\mathbf{K}/4 = \begin{bmatrix} 3/4 & -1/4 \\ -1/4 & 3/4 \end{bmatrix}$ in the top-left $2\times 2$ block ($\lvert 0\rangle_a\langle 0\rvert_a$)? Let us build it explicitly using the **Linear Combination of Unitaries (`LCU`)** template (`PREPARE` + `SELECT` + `PREPARE†`):

1. **`PREPARE` Gate on Ancilla `|a>`:** Load square roots of normalized coefficients $\sqrt{3/4} = \frac{\sqrt{3}}{2}$ and $\sqrt{1/4} = \frac{1}{2}$ using a single rotation $R_y(\pi/3)\lvert 0\rangle_a$:
   $$R_y(\pi/3)\lvert 0\rangle_a = \cos\!\left(\frac{\pi}{6}\right)\lvert 0\rangle_a + \sin\!\left(\frac{\pi}{6}\right)\lvert 1\rangle_a = \frac{\sqrt{3}}{2}\lvert 0\rangle_a + \frac{1}{2}\lvert 1\rangle_a$$
2. **`SELECT` Controlled Unitary Gate:** If ancilla is $\lvert 0\rangle_a$, leave system $\lvert\psi\rangle$ untouched ($U_0 = I$); if ancilla is $\lvert 1\rangle_a$, apply $U_1 = -X$ (`CNOT` from ancilla to system + `Z` phase on ancilla):
   $$\text{SELECT}\!\left(\frac{\sqrt{3}}{2}\lvert 0\rangle_a + \frac{1}{2}\lvert 1\rangle_a\right)\lvert\psi\rangle = \frac{\sqrt{3}}{2}\lvert 0\rangle_a I\lvert\psi\rangle + \frac{1}{2}\lvert 1\rangle_a (-X)\lvert\psi\rangle$$
3. **Uncompute (`PREPARE†` = $R_y(-\pi/3)$) & Project on $\langle 0\rvert_a$:**
   Since the top row of $R_y(-\pi/3)$ is $\begin{bmatrix} \cos(-\pi/6) & -\sin(-\pi/6) \end{bmatrix} = \begin{bmatrix} \frac{\sqrt{3}}{2} & \frac{1}{2} \end{bmatrix}$, multiplying yields $\langle 0\rvert_a R_y(-\pi/3) = \big(R_y(\pi/3)\lvert 0\rangle_a\big)^\dagger = \frac{\sqrt{3}}{2}\langle 0\rvert_a + \frac{1}{2}\langle 1\rvert_a$ cleanly! Multiplying term-by-term gives:
   $$(\langle 0\rvert_a \otimes I) U_K (\lvert 0\rangle_a \otimes I)\lvert\psi\rangle = \left[\left(\frac{\sqrt{3}}{2}\right)^2 I + \left(\frac{1}{2}\right)^2 (-X)\right]\lvert\psi\rangle = \left(\frac{3}{4}I - \frac{1}{4}X\right)\lvert\psi\rangle = \mathbf{\frac{\mathbf{K}}{4}\lvert\psi\rangle}$$

Look at that result verified in Project 3B (`projects/project_03b_trotter_qsvt_scientific_computing/simulation.py`): just **4 elementary gates** (`RY(pi/3)`, `CX`, `Z`, `RY(-pi/3)`) embed $\mathbf{K}/4$ into Qiskit's $4\times 4$ `Operator` top-left block to **$1.11 \times 10^{-16}$ precision**!

Testing on load vector $\lvert f\rangle = \lvert +\rangle = \frac{1}{\sqrt{2}}[1, 1]^T$ (whose eigenvalue under $\mathbf{K}/4$ is $(3-1)/4 = 1/2$) leaves the ancilla in $\lvert 0\rangle_a$ with exact success probability $(1/2)^2 = \mathbf{0.2500}$!

---

## 1. General LCU Lemma: Subnormalization $\alpha$ & Success Probability

Suppose a large sparse finite-element matrix decomposes as $L$ unitaries (e.g., $L$ Pauli strings):

$$\mathbf{A} = \sum_{j=0}^{L-1} \alpha_j U_j, \qquad \alpha_j > 0, \qquad \alpha = \sum_{j=0}^{L-1} \alpha_j$$

*(Any negative or complex coefficient sign is absorbed directly inside unitary $U_j$!)* Using $\lceil \log_2 L\rceil$ ancilla qubits:
- **`PREPARE`:** $\lvert 0\rangle_a \mapsto \sum_j \sqrt{\alpha_j/\alpha}\,\lvert j\rangle_a$
- **`SELECT`:** $\sum_j \lvert j\rangle_a\langle j\rvert_a \otimes U_j$
- **`PREPARE†`:** Returns ancilla interference so $(\langle 0\rvert_a \otimes I) U_A (\lvert 0\rangle_a \otimes I) = \mathbf{A}/\alpha$.

**Watch the Subnormalization Penalty ($\alpha$):** Post-selecting ancilla $= \lvert 0\rangle_a$ succeeds with probability:

$$P(\text{ancilla} = 0) = \left\lVert \frac{\mathbf{A}\lvert\psi\rangle}{\alpha} \right\rVert^2$$

If $\alpha$ grows much larger than the actual target output norm $\lVert \mathbf{A}\lvert\psi\rangle\rVert$, post-selection success shrinks as $O(1/\alpha^2)$ (or $O(1/\alpha)$ with Grover **Amplitude Amplification**!). That is why keeping $\alpha$ as small as possible via tight Pauli decompositions is critical in scientific computing.

---

## 2. Quantum Signal Processing (QSP) & QSVT: Polynomials Without QPE!

Recall Lesson 5.2 (HHL): to invert $\mathbf{K}\mathbf{u} = \mathbf{f}$, HHL had to run **Quantum Phase Estimation (`QPE`)** (`e^{iKt}` $\to$ $m$ counting qubits $\to$ **inverse Quantum Fourier Transform (`QFT†`)** $\to$ controlled $C/\lambda_j$ rotations $\to$ uncompute QPE), incurring **$O(\kappa^2 / \epsilon)$** query scaling (even with amplitude amplification, precision $\epsilon$ still costs **$O(1/\epsilon)$** QPE depth!).

Can we bypass QPE's $O(1/\epsilon)$ phase-clock bottleneck **completely**? Yes! **Gilyén, Su, Low, and Wiebe (2019)** unified almost all known quantum algorithms—Grover, Hamiltonian Simulation, and Matrix Inversion—into **Quantum Singular Value Transformation (QSVT)**.

### 2.1 How Single-Qubit QSP Shapes Polynomials of $x$

Imagine multiplying alternating single-qubit rotations in 2D:
1. A fixed **signal operator** encoding $x \in [-1, 1]$:
   $$W(x) = \begin{bmatrix} x & i\sqrt{1-x^2} \\ i\sqrt{1-x^2} & x \end{bmatrix} = e^{i \arccos(x)\, X}$$
2. Programmable **signal-processing $Z$-phase twists** $\Phi = (\phi_0, \phi_1, \dots, \phi_d) \in \mathbb{R}^{d+1}$:
   $$e^{i\phi_k Z} = \begin{bmatrix} e^{i\phi_k} & 0 \\ 0 & e^{-i\phi_k} \end{bmatrix}$$

Multiply $d$ alternating layers $U_\Phi(x) = e^{i\phi_0 Z} W(x) e^{i\phi_1 Z} W(x) \cdots W(x) e^{i\phi_d Z}$. By pure trig/matrix induction (**Low–Chuang Theorem**), the top-left entry becomes a **degree-$d$ polynomial $P_d(x)$** obeying exact parity matching $d \pmod 2$ and bounded magnitude $\lvert P_d(x)\rvert \le 1$ on $[-1, 1]$:

$$U_\Phi(x) = \begin{bmatrix} P_d(x) & i Q_{d-1}(x)\sqrt{1-x^2} \\ i Q_{d-1}^*(x)\sqrt{1-x^2} & P_d^*(x) \end{bmatrix}$$

### 2.2 Lifting QSP to Full $N\times N$ Matrix Singular Values (QSVT)

Now replace that scalar 2D block $W(x)$ with our **Block Encoding unitary $U_A$** of an arbitrary matrix $\mathbf{A}/\alpha$, and replace $e^{i\phi_k Z}$ with $\Pi_{\phi_k}$—phase reflections acting purely on the ancilla $\lvert 0\rangle_a\langle 0\rvert_a$ subspace (`projector-controlled phase shifts` using just `CNOT`s + single $R_Z(2\phi_k)$)!

By **Jordan's Lemma**, every pair of singular vectors $(\lvert v_j\rangle, \lvert u_j\rangle)$ of $\mathbf{A}/\alpha$ with singular value $\sigma_j / \alpha$ lives inside an **independent $2\times 2$ invariant QSP plane**—so QSP transforms **ALL singular values $\sigma_j / \alpha \mapsto P_d(\sigma_j / \alpha)$ simultaneously** in a single coherent circuit without **ever** estimating a phase eigenvalue via QPE or $\text{QFT}^\dagger$!

### 2.3 Worked Example 2 & 3: Chebyshev Matrix Inversion $P_d(x) \approx c/x$ (Project 3B Check)

To solve $\mathbf{K}\mathbf{u} = \mathbf{f}$, we want an **odd** bounded polynomial $P_d(x)$ approximating the matrix inverse function $c / x$ across the nonzero singular-value band $x \in [-1, -1/\kappa] \cup [1/\kappa, 1]$ (where $\kappa = \sigma_{\max} / \sigma_{\min}$ is the stiffness condition number):

- Notice why $1/x$ must be **odd** ($P_d(-x) = -P_d(x)$) and clipped gracefully inside $(-1/\kappa, +1/\kappa)$ so $\lvert P_d(x)\rvert \le 1$ everywhere!
- How rapidly does the best **odd Chebyshev expansion** converge to $1/(\kappa x)$ on $[1/\kappa, 1]$? By classic Chebyshev approximation theory (**Lin Lin, UC Berkeley Math 275**), error shrinks **exponentially** in degree $d$:

$$\epsilon(d) \le O\!\left(e^{-c d / \kappa}\right) \implies d = \mathbf{O\!\left(\kappa \log\!\left(\frac{1}{\epsilon}\right)\right)}$$

Check exact numbers verified in Project 3B (`qsvt_chebyshev_inverse_fit` at $\kappa = 4$):
- **Degree $d = 5$:** coarse approximation (max error $= \mathbf{0.458}$ in Project 3B plot).
- **Degree $d = 9$:** max approximation error drops to **`0.20422`**.
- **Degree $d = 15$:** max error plunges to **`0.05293`**, recovering our toy 2-bar truss inverse $\mathbf{K}^{-1} = \begin{bmatrix} 0.375 & 0.125 \\ 0.125 & 0.375 \end{bmatrix}$ to max entry error **`0.01291`**! (Because $\kappa = 4 = \alpha$, evaluating $(1/\kappa)/(\lambda/\alpha) = (1/4)/(\lambda/4) = 1/\lambda$ matches $\mathbf{K}^{-1}$ directly after rescaling the QSP safety factor!)
- **Degree $d = 25$:** max error shrinks to **`0.00469`** (`< 0.005`, under half a percent)!

Look at **Worked Example 3 (Query Depth Comparison at $\kappa = 100$, Tolerance $\epsilon = 10^{-4}$):**
- **HHL ($O(\kappa^2 / \epsilon)$):** Relative query scale $(100)^2 / 10^{-4} = \mathbf{10^8}$ calls!
- **QSVT ($O(\kappa \log_e(1/\epsilon))$):** Relative query scale $100 \times \ln(10^4) \approx 100 \times 9.21 = \mathbf{921}$ calls (**over $100{,}000\times$ fewer matrix accesses** at stiff meshes and tight tolerances!)!

---

## 3. Mechanical Engineering Bridge & Honest Trade-Offs

### 3.1 Chebyshev FEA Preconditioning $\leftrightarrow$ QSVT
Mechanical engineers who study iterative FEA solvers (**Conjugate Gradient / Chebyshev Semi-Iterative Methods**) recognize QSVT immediately! Classical Conjugate Gradient solves $\mathbf{K}\mathbf{u} = \mathbf{f}$ by implicitly constructing the **optimal minimax polynomial $P_d(\mathbf{K}) \approx \mathbf{K}^{-1}$** across the condition interval $[\lambda_{\min}, \lambda_{\max}]$, converging geometrically at rate $\left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^d \approx e^{-2d/\sqrt{\kappa}} \implies O(\sqrt{\kappa}\log(1/\epsilon))$! QSVT executes that exact polynomial matrix-filter paradigm coherently inside quantum amplitudes!

### 3.2 Honest Engineering Caveats (What QSVT Does *Not* Fix!)

Never mistake an optimal **$O(\kappa \log(1/\epsilon))$** matrix-inversion algorithm for an end-to-end silver bullet over classical FEA:
1. **Amplitude Amplification + Subnormalization $\alpha$ Still Apply:** While QSVT uses $O(\kappa \log(1/\epsilon))$ block-encoding calls relative to normalized $\mathbf{A}/\alpha$, **total runtime scales with $\alpha \kappa_{\text{eff}}$** (if $\alpha = \sum |\alpha_j|$ grows like $O(N)$ on poorly structured dense matrices, $\alpha$ wipes out speedup!). Sparse local finite-difference (`FD`) stencils ($s$ nonzeros/row) keep $\alpha \sim O(s)$ small!
2. **State Preparation & Readout Straw Remain Unchanged:** Just like HHL (Lesson 5.2), QSVT outputs a **normalized quantum state $\lvert u\rangle$**—you still need fast state preparation for $\lvert f\rangle$ and can ONLY extract scalar functionals ($\langle u\rvert \hat{M}\lvert u\rangle$, compliance, average displacement), **never** a full 10-million-node CAD stress contour table!
3. **Fault-Tolerant Hardware Requirement:** Computing accurate QSP angles $\Phi = (\phi_0, \dots, \phi_d)$ classically takes negligible polynomial time, yet executing $d \sim 1{,}000$ multi-qubit block-encoding cycles requires clean **Quantum Error Correction (`QEC`)** on logical qubits, keeping near-term NISQ linear FEA firmly inferior to classical **Algebraic Multigrid Preconditioned Conjugate Gradient (`AMG-PCG`)** solvers (`CHOLMOD`, `PETSc`, multi-GPU CUDA solvers).

---

## 4. Chapter Cheat Sheet & Common Pitfalls

| Concept | Core Formula | Mechanical Engineering Meaning |
| :--- | :--- | :--- |
| **Block Encoding** | $(\langle 0\rvert_a \otimes I)U_A(\lvert 0\rangle_a \otimes I) = \mathbf{A}/\alpha$ | Embeds non-unitary stiffness matrix into top-left unitary corner |
| **LCU Construction** | `PREPARE` + `SELECT` + `PREPARE†`, $\alpha = \sum \lvert\alpha_j\rvert$ | Sums $L$ Pauli terms coherently (`Ry` + `CX` for truss $K=3I-X$) |
| **QSP Signal** | Alternating $W(x)$ and $e^{i\phi_k Z}$ produces $P_d(x)$ ($\lvert P_d\rvert\le 1$) | Programmable polynomial filter without QPE or $\text{QFT}^\dagger$ |
| **QSVT Matrix Inversion** | Odd Chebyshev $P_d(\sigma/\alpha) \approx c/\sigma$, $d = O(\kappa\log(1/\epsilon))$ | Quantum analog of Chebyshev FEA spectral preconditioning |
| **HHL vs. QSVT** | HHL $O(\kappa^2/\epsilon)$ vs. QSVT $O(\kappa\log(1/\epsilon))$ | Eliminates QPE's painful $1/\epsilon$ depth overhead! |

| Common Misconception | Reality Check |
| :--- | :--- |
| *"QSVT eliminates all bottlenecks in HHL—so quantum FEA can now export full displacement arrays."* | False! QSVT speeds up matrix inversion depth & precision exponentially ($1/\epsilon \to \log(1/\epsilon)$), yet input loading ($\lvert f\rangle$) and readout collapse (**microscopic straw**) still restrict outputs to scalars! |
| *"Any polynomial $P_d(x)$ works directly in QSP."* | Only bounded polynomials satisfying $\lvert P_d(x)\rvert \le 1$ on $[-1, 1]$ with consistent parity (strictly even or odd for real $P_d$) satisfy unitarity! |
| *"Subnormalization factor $\alpha$ is free."* | Never! Post-selection success scales like $\lVert \mathbf{A}\lvert\psi\rangle\rVert^2 / \alpha^2$ (or $1/\alpha$ with amplitude amplification), so dense bad decompositions blow up $\alpha$. |
| *"QSVT needs QPE counting qubits and inverse QFT."* | Zero QPE registers! Projector phase shifts act purely on the block-encoding ancilla register! |

---

## 5. Self-Check Practice Problems

**Problem 1 (Unitary Dilation Scalar Check):** Verify explicitly that $W(x) = \begin{bmatrix} x & -\sqrt{1-x^2} \\ \sqrt{1-x^2} & x \end{bmatrix}$ for non-unitary scalar $x = 0.6$ is strictly orthogonal ($W^T W = I$).

<details>
<summary>Show Step-by-Step Solution</summary>

1. For $x = 0.6$, compute $\sqrt{1 - x^2} = \sqrt{1 - 0.36} = \sqrt{0.64} = \mathbf{0.8}$.
2. Thus $W(0.6) = \begin{bmatrix} 0.6 & -0.8 \\ 0.8 & 0.6 \end{bmatrix}$—an exact 2D rotation matrix! Check column dot products: $0.6^2 + 0.8^2 = 1.00$, $(0.6)(-0.8) + (0.8)(0.6) = 0 \implies W^T W = I$ cleanly!

</details>

**Problem 2 (Custom LCU Subnormalization & `PREPARE` Angle):** Suppose an LCU decomposes a 1-qubit Hermitian stiffness matrix as $\mathbf{A} = 4 Z + 5 X$. Find the 1-norm subnormalization factor $\alpha$ and the exact ancilla `PREPARE` state $c_0\lvert 0\rangle_a + c_1\lvert 1\rangle_a$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. Sum absolute weights: $\alpha = \lvert 4\rvert + \lvert 5\rvert = \mathbf{9}$.
2. `PREPARE` loads square-root weights: $c_0 = \sqrt{4/9} = \mathbf{2/3}$ and $c_1 = \sqrt{5/9} = \mathbf{\sqrt{5}/3}$ (via $R_y(\theta)$ with $\cos(\theta/2) = 2/3 \implies \theta \approx 1.682\,\text{rad}$), giving $(2/3)^2 Z + (\sqrt{5}/3)^2 X = \frac{4}{9}Z + \frac{5}{9}X = \mathbf{A}/9$.

</details>

**Problem 3 (Condition Scaling Comparison):** Compare HHL query scale ($\kappa^2 / \epsilon$) against QSVT query scale ($\kappa \ln(1/\epsilon)$) for an ill-conditioned FEA mesh with $\kappa = 500$ and desired residual accuracy $\epsilon = 10^{-5}$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **HHL ($O(\kappa^2/\epsilon)$):** $(500)^2 / 10^{-5} = 2.5\times 10^5 \times 10^5 = \mathbf{2.5 \times 10^{10}}$ scale!
2. **QSVT ($O(\kappa \ln(1/\epsilon))$):** $500 \times \ln(10^5) \approx 500 \times 11.513 = \mathbf{5{,}756}$ scale (**over $4.3\times 10^6\times$ reduction** in asymptotic matrix-access complexity!).

</details>

**Problem 4 (Why Readout Straw Still Holds Under QSVT):** A manager suggests replacing NASTRAN with QSVT to print all $N = 10^7$ nodal von Mises stresses of an engine block because QSVT takes only $O(\kappa \log(1/\epsilon))$ block-encoding calls. Explain clearly why that plan fails.

<details>
<summary>Show Step-by-Step Solution</summary>

1. QSVT outputs a **quantum superposition state** $\lvert u\rangle = \sum_{i=1}^{10^7} u_i \lvert i\rangle$, NOT a classical memory array in RAM.
2. Each projective readout returns only 1 random node index $i$; reconstructing all $10^7$ nodal displacements/stresses via tomography costs $\Omega(N \log N)$ shots ($\ge 10^7$ runs!), completely wiping out the exponential matrix-inversion speedup. QSVT can only efficiently estimate a **few scalar functionals** (e.g., total compliance $\mathbf{f}^T\mathbf{u}$).

</details>
