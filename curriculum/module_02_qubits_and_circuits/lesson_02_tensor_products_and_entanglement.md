# Module 3, Lesson 2: Multi-Qubit Tensor Products, Bell States, CHSH Nonlocality & Quantum Teleportation

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 3 — Qubits, Gates & Circuits (Bloch Geometry, Entanglement, Noise & Quantum Walks)  
**Estimated Reading & Problem Time:** 65–80 minutes  
**Paired Interactive Lab:** `web/lesson_06.html` (`Interactive Bell & CHSH Lab + Exact Qiskit Verification`)

> **Pedagogy Anchor:** Moves cleanly from single-qubit Bloch arrows into genuine multi-qubit Hilbert space $\mathbb{C}^{2^n}$—constructing Kronecker tensor products for states and operators, proving the $ad - bc \neq 0$ separability determinant and **Schmidt Decomposition**, deriving the exact **CHSH Bell Inequality** ($\lvert S\rvert \le 2$ classical vs. $2\sqrt{2}$ quantum), and walking algebraically line-by-line through **Quantum Teleportation** while preserving Einstein locality (zero faster-than-light signaling!).

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Compute Kronecker **tensor products** for both kets ($\lvert a\rangle\otimes\lvert b\rangle$) and $4\times 4$ operators ($A \otimes B$), and explain why Hilbert space multiplies ($2^n$) rather than adding ($N$).
2. Build all four orthonormal **Bell states** ($\lvert\Phi^\pm\rangle, \lvert\Psi^\pm\rangle$) using $(H \otimes I)$, CNOT, $X$, and $Z$, and verify their joint measurement correlations ($Z\otimes Z$, $X\otimes X$, $Y\otimes Y$).
3. Prove separability vs. entanglement using BOTH the elementary **$ad - bc \neq 0$ determinant shortcut** and the **Schmidt Decomposition** eigenvalues $\lambda_1, \lambda_2$.
4. Derive the **CHSH inequality ($\lvert S\rvert \le 2$)** for classical local hidden variables and compute quantum violation $S = 2\sqrt{2} \approx 2.828$.
5. Trace all 3 qubits of the **Quantum Teleportation** protocol algebraically and prove why classical 2-bit communication makes No-Cloning and relativity remain unbroken.

---

## 0. Warm-Up: Tensor Products ($\otimes$) for States and $4\times 4$ Operators

Add a second mass–spring block to a 1-DOF mechanical system and your state vector grows linearly from $1$ coordinate to $1 + 1 = 2$ coordinates. Combine two 2-level qubits ($A$ and $B$), however, and **every basis state of $A$ pairs independently with every basis state of $B$**, producing $2 \times 2 = 4$ computational basis configurations:

$$\lvert 00\rangle = \begin{bmatrix} 1 \\ 0 \\ 0 \\ 0 \end{bmatrix}, \qquad \lvert 01\rangle = \begin{bmatrix} 0 \\ 1 \\ 0 \\ 0 \end{bmatrix}, \qquad \lvert 10\rangle = \begin{bmatrix} 0 \\ 0 \\ 1 \\ 0 \end{bmatrix}, \qquad \lvert 11\rangle = \begin{bmatrix} 0 \\ 0 \\ 0 \\ 1 \end{bmatrix}$$

*(Convention note: Throughout our mathematical derivations we read kets left-to-right as $\lvert q_A\rangle \otimes \lvert q_B\rangle = \lvert q_A q_B\rangle$, matching standard quantum textbooks; in Qiskit code, bitstrings print right-to-left $q_{n-1}\dots q_0$, which our project notebooks handle consistently.)*

Given any two single-qubit kets $\lvert a\rangle = [a_0, a_1]^T$ and $\lvert b\rangle = [b_0, b_1]^T$ AND any two $2\times 2$ single-qubit operators $A = \begin{bmatrix} A_{00} & A_{01} \\ A_{10} & A_{11} \end{bmatrix}$ and $B$, their **Kronecker tensor products** expand block-by-block:

$$\lvert a\rangle \otimes \lvert b\rangle = \begin{bmatrix} a_0 \lvert b\rangle \\ a_1 \lvert b\rangle \end{bmatrix} = \begin{bmatrix} a_0 b_0 \\ a_0 b_1 \\ a_1 b_0 \\ a_1 b_1 \end{bmatrix}, \qquad A \otimes B = \begin{bmatrix} A_{00} B & A_{01} B \\ A_{10} B & A_{11} B \end{bmatrix}$$

Notice the crucial **bilinear distribution law** $(A \otimes B)(\lvert a\rangle \otimes \lvert b\rangle) = (A\lvert a\rangle) \otimes (B\lvert b\rangle)$: gates acting on separate wires multiply cleanly per wire!

> **Worked Example 0 — Tensor Multiplication of States & $(H \otimes Z)$ Operator Matrix:**
> 1. **Compute $\lvert 1\rangle \otimes \lvert +\rangle$ ($\lvert 1\rangle = [0, 1]^T$, $\lvert +\rangle = \frac{1}{\sqrt{2}}[1, 1]^T$):**
>    $$\lvert 1\rangle \otimes \lvert +\rangle = \frac{1}{\sqrt{2}}\begin{bmatrix} 0\cdot 1 \\ 0\cdot 1 \\ 1\cdot 1 \\ 1\cdot 1 \end{bmatrix} = \frac{1}{\sqrt{2}}\begin{bmatrix} 0 \\ 0 \\ 1 \\ 1 \end{bmatrix} = \mathbf{\frac{\lvert 10\rangle + \lvert 11\rangle}{\sqrt{2}}}$$
> 2. **Construct $4\times 4$ parallel gate $H \otimes Z$ and verify $(H \otimes Z)(\lvert 0\rangle\otimes\lvert 1\rangle)$:**
>    $$H \otimes Z = \frac{1}{\sqrt{2}}\begin{bmatrix} 1\cdot Z & 1\cdot Z \\ 1\cdot Z & -1\cdot Z \end{bmatrix} = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & -1 & 0 & -1 \\ 1 & 0 & -1 & 0 \\ 0 & -1 & 0 & 1 \end{bmatrix}$$
>    Acting on $\lvert 01\rangle = [0, 1, 0, 0]^T$ (column $2$) gives $\frac{1}{\sqrt{2}}[0, -1, 0, -1]^T = -\frac{\lvert 01\rangle + \lvert 11\rangle}{\sqrt{2}} = -(H\lvert 0\rangle)\otimes(Z\lvert 1\rangle) = \lvert +\rangle \otimes (-\lvert 1\rangle)\;\checkmark$.

---

## 1. Engineering Scaling: Additive FEA ($N$) vs. Multiplicative Hilbert Space ($2^n$)

Compare classical continuum-mechanics storage against quantum state-vector memory as system size $n$ grows:
- **Classical $N$-DOF FEA Assembly:** Adding 1 node adds $2\text{--}6$ displacement degrees of freedom: $10$ nodes $= 20$ floats; $1{,}000$ nodes $= 2{,}000$ floats ($O(N)$ **linear additive** scaling). Even a $10\text{M}$-DOF automotive crash mesh fits comfortably in $\sim 80\text{ MB}$ of vector storage!
- **Quantum $n$-Qubit Register ($\mathbb{C}^{2^n}$):** Adding just **one** extra qubit **doubles** the amplitude array:
  - $n = 10$ qubits $\to 2^{10} = 1{,}024$ complex amplitudes ($\sim 16\text{ KB}$).
  - $n = 20$ qubits $\to 2^{20} = 1{,}048{,}576$ amplitudes ($\sim 16\text{ MB}$ — $1{,}024\times$ jump for adding 10 qubits!).
  - $n = 30$ qubits $\to 2^{30} \approx 1.07 \times 10^9$ amplitudes ($\sim 17.2\text{ GB}$ RAM).
  - $n = 50$ qubits $\to 2^{50} \approx 1.13 \times 10^{15}$ amplitudes ($\sim \mathbf{18\text{ petabytes}}$ — beyond any single server!).

> **Worked Example 1 — Product States vs. General Entangled States in RAM:**
> If $50$ qubits sit in a pure unentangled product state $\lvert\psi_1\rangle \otimes \lvert\psi_2\rangle \otimes \dots \otimes \lvert\psi_{50}\rangle$, storing them requires only **$50 \times 2 = 100$ complex numbers** ($\sim 1.6\text{ KB}$)! It is **entanglement**—arbitrary cross-correlations across all $2^{50}$ basis bitstrings—that prevents compressing a quantum state down into $n$ separate qubit vectors!

<!-- FLOW_VISUAL: Tensor Product Exponential 2^n State Growth | Duration: 8s | Conceptual visualization contrasting additive stacking of FEA nodal degrees of freedom (10 blocks = 10 slots) against multiplicative tensor doubling (2, 4, 8, ... 2^n slots) -->

---

## 2. Two-Qubit Entangling Gates (`CNOT`, `CZ`, `SWAP`) & All Four Bell States

Single-qubit gates $U_A \otimes U_B$ always map product states cleanly into product states—they can **never** create entanglement! Entangling two wires requires a conditional interaction gate where one qubit steers the other:

- **CNOT ($\text{CX}_{A\to B}$):** Flips target qubit $B$ ($X$) if and only if control qubit $A = 1$. Notice $\text{CNOT}^2 = I$, making CNOT its own unitary inverse!
- **Controlled-$Z$ ($\text{CZ} = \text{diag}(1, 1, 1, -1)$):** Flips phase of $\lvert 11\rangle \to -\lvert 11\rangle$ cleanly symmetric between control and target ($\text{CZ} = (I\otimes H)\,\text{CNOT}\,(I\otimes H)$!).
- **SWAP Gate:** Exchanges two qubit wires completely ($\lvert a b\rangle \to \lvert b a\rangle$), costing **3 CNOTs** on linear nearest-neighbor hardware topologies!

$$\text{CNOT} = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{bmatrix}, \qquad \text{CZ} = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & -1 \end{bmatrix}, \qquad \text{SWAP} = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

### 2.1 Generating the Complete Orthonormal Bell Basis ($\lvert\Phi^\pm\rangle, \lvert\Psi^\pm\rangle$)

Feed all four computational inputs $\lvert 00\rangle, \lvert 10\rangle, \lvert 01\rangle, \lvert 11\rangle$ through the canonical **Bell Entangler** $\text{CNOT}\cdot(H \otimes I)$:

| Input Bitstring | After $(H \otimes I)$ | After $\text{CNOT}_{1\to 2}$ (**Bell State**) | Joint Stabilizer Signatures ($Z\otimes Z$, $X\otimes X$) |
| :--- | :--- | :--- | :--- |
| $\lvert 00\rangle$ | $\frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 10\rangle)$ | $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 11\rangle)$ | $(+1,\; +1)$ — same $Z$ & same $X$! |
| $\lvert 10\rangle$ | $\frac{1}{\sqrt{2}}(\lvert 00\rangle - \lvert 10\rangle)$ | $\lvert\Phi^-\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle - \lvert 11\rangle)$ | $(+1,\; -1)$ — same $Z$, opposite $X$! |
| $\lvert 01\rangle$ | $\frac{1}{\sqrt{2}}(\lvert 01\rangle + \lvert 11\rangle)$ | $\lvert\Psi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 01\rangle + \lvert 10\rangle)$ | $(-1,\; +1)$ — opposite $Z$, same $X$! |
| $\lvert 11\rangle$ | $\frac{1}{\sqrt{2}}(\lvert 01\rangle - \lvert 11\rangle)$ | $\lvert\Psi^-\rangle = \frac{1}{\sqrt{2}}(\lvert 01\rangle - \lvert 10\rangle)$ | $(-1,\; -1)$ — **singlet**: anti-correlated on EVERY axis! |

> **Worked Example 2 — Proving $\lvert\Phi^+\rangle$ Correlates Perfectly in $X$, $Y$, and $Z$ (and Why Bell Still Needs Rotated Angles):**
> 1. In computational $Z$-basis: measuring $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 11\rangle)$ yields `00` ($50\%$) or `11` ($50\%$), so $(Z\otimes Z)\lvert\Phi^+\rangle = +\lvert\Phi^+\rangle$ (**100% matched!**).
> 2. Rewrite $\lvert 0\rangle = \frac{1}{\sqrt{2}}(\lvert +\rangle+\lvert -\rangle)$ and $\lvert 1\rangle = \frac{1}{\sqrt{2}}(\lvert +\rangle-\lvert -\rangle)$ inside $\lvert\Phi^+\rangle$:
>    $$\lvert\Phi^+\rangle = \frac{1}{2\sqrt{2}}\Bigl[(\lvert +\rangle+\lvert -\rangle)(\lvert +\rangle+\lvert -\rangle) + (\lvert +\rangle-\lvert -\rangle)(\lvert +\rangle-\lvert -\rangle)\Bigr] = \mathbf{\frac{\lvert ++\rangle + \lvert --\rangle}{\sqrt{2}}}$$
>    Measuring BOTH qubits along horizontal $X$ STILL gives **`++` ($50\%$) or `--` ($50\%$)—100% matched!** And rewrite in $Y$ basis: $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert +i, -i\rangle + \lvert -i, +i\rangle)$, giving **100% anti-correlated** $Y$-outcomes! Note an important subtlety: taken *only* along these three aligned axes ($X, Y, Z$), these correlations DO have a classical twin! A uniform 8-row local hidden-variable table of pre-set values $(a_x, a_y, a_z) \in \{+1, -1\}^3$ with Bob assigned $b_x = a_x$, $b_z = a_z$, and $b_y = -a_y$ reproduces $\langle ZZ\rangle = \langle XX\rangle = +1$, $\langle YY\rangle = -1$, all zero cross-axis expectations, and the uniform $50/50$ marginals identically. Genuine nonclassicality appears only at *intermediate rotated angles*, as proved by the CHSH inequality in §4!

---

## 3. Testing Entanglement ($ad - bc \neq 0$, Schmidt Rank) & No-FTL Signaling

Given ANY normalized 2-qubit state $\lvert\psi\rangle = a\lvert 00\rangle + b\lvert 01\rangle + c\lvert 10\rangle + d\lvert 11\rangle$, reshape its $4$ amplitudes into a $2\times 2$ **coefficient matrix** $C_\psi = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$:
- If $\lvert\psi\rangle$ factors cleanly as $\lvert\alpha\rangle \otimes \lvert\beta\rangle$, then $C_\psi = \begin{bmatrix}\alpha_0 \\ \alpha_1\end{bmatrix}\begin{bmatrix}\beta_0 & \beta_1\end{bmatrix}$ is a **rank-1 outer product** (just like a single rank-1 mode shape $\mathbf{u}\mathbf{v}^T$!), whose $2\times 2$ determinant vanishes identically:
  $$\det(C_\psi) = ad - bc = 0 \iff \text{Separable (Unentangled Product State)}$$
  $$ad - bc \neq 0 \iff \text{Entangled!}$$

### 3.1 Deeper Metric: Schmidt Decomposition & Concurrence

Take the **Singular Value Decomposition (SVD)**—the general $2\times 2$ rectangular generalization of orthogonal principal axes—of that amplitude matrix $C_\psi = U\,\text{diag}(s_1, s_2)\,V^\dagger$, where $U, V$ are unitary basis changes and singular values $s_1 \ge s_2 \ge 0$ satisfy $s_1^2 + s_2^2 = 1$. Re-expressing columns of $U$ as $\lvert u_1\rangle, \lvert u_2\rangle$ on $A$ and rows of $V^\dagger$ as $\lvert v_1\rangle, \lvert v_2\rangle$ on $B$ reduces ANY two-qubit state into at most two bi-orthogonal terms, called the **Schmidt Decomposition**:

$$\lvert\psi\rangle_{AB} = \sqrt{\lambda_1}\,\lvert u_1\rangle_A\lvert v_1\rangle_B + \sqrt{\lambda_2}\,\lvert u_2\rangle_A\lvert v_2\rangle_B \qquad (\lambda_k = s_k^2 \ge 0,\; \lambda_1 + \lambda_2 = 1)$$

Quick sanity check: on a separable product state like $\lvert 00\rangle$, $s_1 = 1, s_2 = 0$ ($\lambda_1 = 1, \lambda_2 = 0$), giving $S = -1\log_2 1 - 0 = \mathbf{0\text{ ebits}}$; on Bell pair $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 11\rangle)$, $C_\psi = \frac{1}{\sqrt{2}}I$ gives $s_1 = s_2 = \frac{1}{\sqrt{2}}$ ($\lambda_1 = \lambda_2 = \frac{1}{2}$), hitting $S = -\frac{1}{2}\log_2(\frac{1}{2}) - \frac{1}{2}\log_2(\frac{1}{2}) = \mathbf{1.0\text{ ebit}}$!

Look how cleanly **2-qubit entanglement strength** reads directly off $\lambda_1, \lambda_2$:
- **Concurrence $\mathcal{C} = 2\lvert ad - bc\rvert = 2\sqrt{\lambda_1\lambda_2} \in [0, 1]$:** Equals $0$ for product states ($s_2 = 0$, Schmidt rank $1$) and hits **$1$** for maximally entangled Bell pairs ($\lambda_1 = \lambda_2 = 1/2$, $\lvert ad - bc\rvert = 1/2$)!
- **Entanglement Entropy $S = -\lambda_1\log_2\lambda_1 - \lambda_2\log_2\lambda_2$:** Ranges from $0\text{ ebits}$ (product state) up to **$1.0\text{ ebit}$** (maximally entangled Bell pair)!

> **Worked Example 3 — Why $\lvert\Phi^+\rangle$ Fails Factoring & Yet Prohibits Faster-Than-Light (FTL) Signaling:**
> 1. **Schmidt & Determinant Check on $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}[1, 0, 0, 1]^T$:**
>    $C = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} \implies ad - bc = \frac{1}{2} \neq 0$, Schmidt eigenvalues $\lambda_1 = \lambda_2 = \frac{1}{2}$, concurrence $\mathcal{C} = 2(\frac{1}{2}) = \mathbf{1.0}$ (**maximally entangled!**).
> 2. **Check Bob's local marginal probabilities (No-Signaling Theorem):**
>    - Measure Alice ($A$) alone: $P_A(0) = \lvert a\rvert^2 + \lvert b\rvert^2 = \frac{1}{2}$, $P_A(1) = \frac{1}{2}$.
>    - Measure Bob ($B$) alone BEFORE Alice phones him:
>      $$P_B(0) = P(00) + P(10) = \frac{1}{2} + 0 = \mathbf{50\%}, \qquad P_B(1) = P(01) + P(11) = 0 + \frac{1}{2} = \mathbf{50\%}$$
>    - Even if Alice rotates her analyzer onto $X$, $Y$, or $45^\circ$ before measuring, **Bob's local statistics stay locked at $50\% / 50\%$ regardless**! Because Alice cannot force her random outcome bit, zero information travels FTL—entanglement is instant joint correlation discovered *only* when logs meet subluminally!

<!-- FLOW_VISUAL: Bell State Entanglement and Instant Correlation Without FTL | Duration: 9s | Conceptual visualization showing two entangled particles sharing instant 00/11 correlation when detectors align while each local observer still sees an uncontrollable 50/50 random stream -->

---

## 4. CHSH Bell Inequality ($\lvert S\rvert \le 2$ vs. $2\sqrt{2}$) & Quantum Teleportation

Could Einstein have been right that entangled particles carry hidden classical random instruction lists $\lambda$ agreed upon back at the source (**Local Hidden Variable / LHV theory**)? **John Bell (1964)** and **Clauser–Horne–Shimony–Holt (1969)** turned philosophy into an ironclad experimental inequality (the 2022 Nobel Prize in Physics was awarded to Alain Aspect, John F. Clauser, and Anton Zeilinger for experiments with entangled photons establishing the violation of Bell inequalities)!

Alice picks randomly between two local $\pm 1$-valued spin settings $A_0$ or $A_1$, and Bob independently picks $B_0$ or $B_1$ far away:
- **Any Classical LHV Model:** On EVERY single particle pair emitted with hidden instructions, $A_0, A_1, B_0, B_1 \in \{+1, -1\}$ are pre-existing fixed numbers! Factor this elementary integer combination cleanly:
  $$s \equiv A_0 B_0 + A_0 B_1 + A_1 B_0 - A_1 B_1 = A_0(B_0 + B_1) + A_1(B_0 - B_1)$$
  Since $B_0, B_1 \in \{+1, -1\}$, **either $B_0 = B_1$** (making $B_0 - B_1 = 0$ and $\lvert B_0 + B_1\rvert = 2$) **or $B_0 = -B_1$** (making $B_0 + B_1 = 0$ and $\lvert B_0 - B_1\rvert = 2$)! In EVERY possible universe with local hidden values, $s \in \{+2, -2\}$! Averaging over any hidden distribution gives the famous **CHSH Bound**:
  $$\lvert S_{\text{classical}}\rvert = \bigl\lvert \langle A_0 B_0\rangle + \langle A_0 B_1\rangle + \langle A_1 B_0\rangle - \langle A_1 B_1\rangle \bigr\rvert \le \mathbf{2}$$
- **Quantum Mechanics Violation on $\lvert\Phi^+\rangle$:** Compute correlation $\langle\Phi^+\rvert (\hat{a}\cdot\vec{\sigma})\otimes(\hat{b}\cdot\vec{\sigma})\lvert\Phi^+\rangle = \cos(\theta_a - \theta_b)$ in the $XZ$ plane ($A_0 = Z$, $A_1 = X$, while Bob tilts $45^\circ$: $B_0 = \frac{Z+X}{\sqrt{2}}$, $B_1 = \frac{Z-X}{\sqrt{2}}$)!
  Check all four quantum expectation terms:
  $$\langle A_0 B_0\rangle = \frac{1}{\sqrt{2}}\langle Z\otimes Z + Z\otimes X\rangle = +\frac{1}{\sqrt{2}}, \qquad \langle A_0 B_1\rangle = +\frac{1}{\sqrt{2}}, \qquad \langle A_1 B_0\rangle = +\frac{1}{\sqrt{2}}, \qquad \langle A_1 B_1\rangle = -\frac{1}{\sqrt{2}}$$
  Combine with the CHSH sign on $A_1 B_1$:
  $$\boxed{S_{\text{quantum}} = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - \left(-\frac{1}{\sqrt{2}}\right) = \mathbf{2\sqrt{2} \approx 2.8284 > 2}}$$
  Earlier landmark photon tests with the detection loophole open reached $S \approx 2.70\text{--}2.73$ (e.g., Aspect, Grangier & Roger 1982: $2.697 \pm 0.015$; Weihs et al. 1998: $2.73 \pm 0.02$), and detection-loophole-free trapped-ion tests reached e.g. $2.677 \pm 0.006$ (Nadlinger et al. 2022, locality loophole open). Simultaneous loophole-free CHSH tests report smaller values with significance quoted as $p$-values (Hensen et al. 2015 NV spins: $2.42 \pm 0.20$, $p = 0.039$; Rosenfeld et al. 2017 atoms: $2.221 \pm 0.033$, $p < 2.57 \times 10^{-9}$; Storz et al. 2023 superconducting circuits: $2.0747 \pm 0.0033$, $p < 10^{-108}$), while the 2015 loophole-free photonic tests (Giustina et al., Shalm et al.) used CH/Eberhard inequalities rather than CHSH and the ideal quantum maximum is $2\sqrt{2} \approx 2.8284$—**experimentally refuting local classical hidden variables**!

### 4.1 Quantum Teleportation: Shipping an Unknown Qubit via 1 Bell Pair + 2 Classical Bits

Can you transmit an unknown arbitrary state $\lvert\psi\rangle_A = \alpha\lvert 0\rangle + \beta\lvert 1\rangle$ to Bob miles away without shipping the physical particle? Yes (**Bennett et al., 1993**), using **one shared Bell pair** $\lvert\Phi^+\rangle_{BC}$ and **two ordinary classical bits**—and watch how **No-Cloning** remains 100% respected!

> **Worked Example 4 — Line-by-Line 3-Qubit Algebra of Quantum Teleportation:**
> Start with 3-qubit state $\lvert\Psi_0\rangle = (\alpha\lvert 0\rangle_A + \beta\lvert 1\rangle_A) \otimes \frac{1}{\sqrt{2}}(\lvert 00\rangle_{BC} + \lvert 11\rangle_{BC})$:
> 1. **Alice applies $\text{CNOT}_{A\to B}$:** Flips Bob-side entangler qubit $B$ whenever unknown qubit $A = 1$:
>    $$\lvert\Psi_1\rangle = \frac{\alpha}{\sqrt{2}}\lvert 0\rangle_A(\lvert 00\rangle + \lvert 11\rangle)_{BC} + \frac{\beta}{\sqrt{2}}\lvert 1\rangle_A(\lvert 10\rangle + \lvert 01\rangle)_{BC}$$
> 2. **Alice applies $H_A \otimes I_B \otimes I_C$:** Replace $\lvert 0\rangle_A \to \frac{\lvert 0\rangle+\lvert 1\rangle}{\sqrt{2}}$ and $\lvert 1\rangle_A \to \frac{\lvert 0\rangle-\lvert 1\rangle}{\sqrt{2}}$, then group by Alice's 4 computational outcomes $(m_1, m_2) \in \{00, 01, 10, 11\}$ on qubits $(A, B)$:
>    $$\lvert\Psi_2\rangle = \frac{1}{2}\Bigl[\lvert 00\rangle_{AB}(\alpha\lvert 0\rangle + \beta\lvert 1\rangle)_C + \lvert 01\rangle_{AB}(\alpha\lvert 1\rangle + \beta\lvert 0\rangle)_C + \lvert 10\rangle_{AB}(\alpha\lvert 0\rangle - \beta\lvert 1\rangle)_C + \lvert 11\rangle_{AB}(\alpha\lvert 1\rangle - \beta\lvert 0\rangle)_C\Bigr]$$
> 3. **Alice measures $(A, B)$ in $Z$-basis & phones classical bits $(m_1, m_2)$ to Bob:**
>    Notice Alice's measurement **destroys** $\lvert\psi\rangle_A$ (zero cloning!). Depending on which of the four $25\%$ outcomes occurs, Bob's qubit $C$ already holds $X^{m_2} Z^{m_1}\lvert\psi\rangle$:
>    - `00` $\to$ Bob applies $I \implies \alpha\lvert 0\rangle + \beta\lvert 1\rangle$!
>    - `01` $\to$ Bob applies $X \implies X(\alpha\lvert 1\rangle+\beta\lvert 0\rangle) = \alpha\lvert 0\rangle + \beta\lvert 1\rangle$!
>    - `10` $\to$ Bob applies $Z \implies Z(\alpha\lvert 0\rangle-\beta\lvert 1\rangle) = \alpha\lvert 0\rangle + \beta\lvert 1\rangle$!
>    - `11` $\to$ Bob applies $ZX \implies Z X(\alpha\lvert 1\rangle-\beta\lvert 0\rangle) = \alpha\lvert 0\rangle + \beta\lvert 1\rangle$!
>    Without Alice's 2 classical phone bits $(m_1, m_2)$, Bob's qubit is uniformly scrambled across all 4 Pauli masks ($\rho_C = \frac{1}{2}I$!), guaranteeing exact causal speed-of-light safety!

---

## 5. Physics Integrity Check: Entanglement Is Power & Hardware Fragility

| Property | Separable Product State ($ad - bc = 0$) | Maximally Entangled Bell Pair ($\lvert\Phi^+\rangle$) | Classical Correlated Coins |
| :--- | :--- | :--- | :--- |
| **Local Bloch Vector** | Pure sphere point ($r = 1$) | Dead center ($r = \mathbf{0}$ — maximally mixed!) | Classical probability lookup table |
| **Multi-Basis Correlation** | Factorizes cleanly: $P(a,b) = P(a)P(b)$ | Violates classical CHSH limit ($\lvert S\rvert = 2\sqrt{2} > 2$) | Bound strictly by $\lvert S\rvert \le 2$ |
| **NISQ Error Sensitivity** | Only $1$-qubit pulse / $T_1, T_2$ errors | Two-qubit **CNOT error** ($\sim 0.3\text{–}1\%$) is typically **$10\times$ higher** than 1-qubit gates! | Zero phase decoherence |

---

## 6. Formula & Concept Quick-Reference Cheat Sheet

| Concept / Tool | Mathematical Expression | Physical Interpretation | Mechanical / Linear Algebra Twin |
| :--- | :--- | :--- | :--- |
| Tensor product ($4\times 1$) | $\lvert a\rangle\otimes\lvert b\rangle = [a_0 b_0,\; a_0 b_1,\; a_1 b_0,\; a_1 b_1]^T$ | Multiplies state dimension $2 \times 2 \to 2^n$ | Rank-1 outer product array flattening |
| Tensor gate ($4\times 4$) | $(A\otimes B)_{ik,jl} = A_{ij} B_{kl}$ | Parallel gates acting independently on two wires | Kronecker stiffness / block assembly |
| CNOT & Bell synthesizer | $\text{CNOT}(H\otimes I)\lvert 00\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 11\rangle)$ | Generates maximal $00/11$ & $++/--$ entanglement | Conditional actuator locking shaft 2 to shaft 1 |
| Separability determinant | $ad - bc = 0$ (separable) vs. $\neq 0$ (entangled) | Rank-1 test on reshaped $2\times 2$ amplitude matrix | Testing single mode shape $\mathbf{u}\mathbf{v}^T$ |
| Schmidt & Concurrence | $\mathcal{C} = 2\lvert ad - bc\rvert = 2\sqrt{\lambda_1\lambda_2} \in [0, 1]$ | Measures entanglement ($0$ separable, $1$ Bell pair) | Singular value spread of $2\times 2$ tensor |
| CHSH Inequality | $\lvert S\rvert \le 2$ (classical) vs. $S_{\text{QM}} = 2\sqrt{2} \approx 2.828$ | Refutes classical local hidden variables | Non-classical cross-basis correlation violation |

---

## 7. Common Misconceptions & Engineering Pitfalls

| Misconception | Why It Fails | Correct Quantum Principle |
| :--- | :--- | :--- |
| *"Adding 1 qubit adds $+2$ amplitudes cleanly like adding 1 FEA node."* | State space multiplies cleanly per tensor factor ($2^{n+1} = 2 \cdot 2^n$). | Growing $10 \to 20$ qubits scales dimension $1{,}024\times$ ($1{,}024 \to 1{,}048{,}576$ amplitudes)! |
| *"Alice measuring an entangled pair immediately changes Bob's local $50/50$ counts so she can text FTL."* | Marginal probabilities sum over outcomes: $P_B(0) = P(00) + P(10) = 0.5$ unconditionally! | Entanglement holds zero signaling power without subluminal classical communication of outcomes. |
| *"Any 2-qubit superposition of basis terms like $\frac{1}{2}(\lvert 00\rangle+\lvert 01\rangle+\lvert 10\rangle+\lvert 11\rangle)$ is entangled."* | Here $ad - bc = \frac{1}{4} - \frac{1}{4} = 0$! It factors cleanly as $\lvert +\rangle \otimes \lvert +\rangle$. | Always compute $ad - bc$ (never assume $4$ terms implies entanglement!). |
| *"Teleportation copies Alice's qubit at Bob's lab."* | Bell measurement destroys Alice's original copy ($\lvert\psi\rangle_A$) completely! | State transfers (1 remains at Bob, 0 at Alice)—respecting No-Cloning and relativity! |

---

## 8. Self-Check Practice Problems (Worked Step-by-Step)

### Problem 1 — Tensor Separability, Schmidt Concurrence & Local Bloch Radius
Consider two normalized 2-qubit states:
- State 1: $\lvert\psi_1\rangle = \frac{1}{5}\bigl(3\lvert 00\rangle + 4i\lvert 01\rangle\bigr)$
- State 2: $\lvert\psi_2\rangle = \frac{\sqrt{3}}{2}\lvert 00\rangle + \frac{1}{2}\lvert 11\rangle$
1. Apply the $ad - bc$ test and compute Concurrence $\mathcal{C} = 2\lvert ad - bc\rvert$ for both states.
2. For State 2, find Bob's marginal probabilities $P_B(0), P_B(1)$, and Alice's entanglement entropy $S = -\lambda_1\log_2\lambda_1 - \lambda_2\log_2\lambda_2$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Separability & Concurrence:**
   - **State 1:** $[a, b, c, d] = [3/5,\; 4i/5,\; 0,\; 0]$. Compute $ad - bc = (3/5)(0) - (4i/5)(0) = \mathbf{0} \implies \mathcal{C} = \mathbf{0}$ (**Separable!** Notice it factors cleanly as $\lvert 0\rangle \otimes (\frac{3}{5}\lvert 0\rangle + \frac{4i}{5}\lvert 1\rangle)$!).
   - **State 2:** $[a, b, c, d] = [\frac{\sqrt{3}}{2},\; 0,\; 0,\; \frac{1}{2}]$. Compute $ad - bc = \frac{\sqrt{3}}{4} \neq 0 \implies \mathcal{C} = 2\left(\frac{\sqrt{3}}{4}\right) = \mathbf{\frac{\sqrt{3}}{2} \approx 0.866}$ (**Strongly entangled, though sub-maximal $< 1$!**).
2. **Bob's marginals & Entanglement Entropy of State 2:**
   - Already in diagonal Schmidt form! $\lambda_1 = (\frac{\sqrt{3}}{2})^2 = \mathbf{0.75}$, $\lambda_2 = (\frac{1}{2})^2 = \mathbf{0.25}$.
   - Bob's Z marginals: $P_B(0) = P(00) + P(10) = 0.75 + 0 = \mathbf{75\%}$, $P_B(1) = \mathbf{25\%}$ (unbalanced partial entanglement!).
   - Entanglement entropy:
     $$S = -0.75\log_2(0.75) - 0.25\log_2(0.25) \approx 0.3113 + 0.5000 = \mathbf{0.811\text{ ebits}} < 1\text{ ebit}$$

</details>

---

### Problem 2 — Circuit Algebra: Converting Bell Pairs & Proving $\text{CZ} = (I\otimes H)\,\text{CNOT}\,(I\otimes H)$
1. Verify directly by matrix/basis-ket action on all four inputs $\lvert 00\rangle, \lvert 01\rangle, \lvert 10\rangle, \lvert 11\rangle$ that sandwiching target wire $B$ inside Hadamards transforms $\text{CNOT}_{A\to B}$ identically into symmetric Controlled-$Z$ ($\text{CZ}$).
2. Using **only single-qubit gates** on Alice's wire $A$ starting from $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 11\rangle)$, show how $(X\otimes I)$, $(Z\otimes I)$, and $(Z X\otimes I)$ turn $\lvert\Phi^+\rangle$ into $\lvert\Psi^+\rangle$, $\lvert\Phi^-\rangle$, and $+\lvert\Psi^-\rangle$—forming **Superdense Coding** (sending 2 classical bits inside 1 qubit!).

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Test $(I \otimes H)\,\text{CNOT}_{A\to B}\,(I \otimes H)$ on all four basis kets using $H X H = Z$:**
   - Notice when control $A = 0$, CNOT applies $I$ on target $B$, so overall target sees $H I H = \mathbf{I}$ ($\lvert 00\rangle \to \lvert 00\rangle$, $\lvert 01\rangle \to \lvert 01\rangle$).
   - When control $A = 1$, CNOT applies $X$ on target $B$, so target sees $H X H = \mathbf{Z}$ ($\lvert 10\rangle \to \lvert 10\rangle$, $\lvert 11\rangle \to -\lvert 11\rangle$)!
   Therefore $(I\otimes H)\,\text{CNOT}\,(I\otimes H) = \text{diag}(1, 1, 1, -1) = \mathbf{\text{CZ}}\;\checkmark$! (Even cleaner: since $\text{CZ}$ is diagonal and symmetric, it equally equals $\text{CNOT}_{B\to A}$ conjugated on wire $A$!)
2. **Superdense Coding transformations on $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 11\rangle)$:**
   - Apply $(X \otimes I)\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 10\rangle + \lvert 01\rangle) = \mathbf{\lvert\Psi^+\rangle}$.
   - Apply $(Z \otimes I)\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle - \lvert 11\rangle) = \mathbf{\lvert\Phi^-\rangle}$.
   - Apply $(Z X \otimes I)\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(-\lvert 10\rangle + \lvert 01\rangle) = \mathbf{+\lvert\Psi^-\rangle}$ (since $ZX\lvert 0\rangle = Z\lvert 1\rangle = -\lvert 1\rangle$ and $ZX\lvert 1\rangle = Z\lvert 0\rangle = +\lvert 0\rangle$).
   Sending that single transformed qubit $A$ physically to Bob lets him run un-Bell $\text{CNOT}\to(H\otimes I)$ and read ALL **2 bits** (`00`, `01`, `10`, `11`) with $100\%$ certainty!

</details>

---

### Problem 3 — Checking CHSH Violation at Suboptimal vs. Optimal Angles
Using the singlet Bell state $\lvert\Psi^-\rangle = \frac{1}{\sqrt{2}}(\lvert 01\rangle - \lvert 10\rangle)$, any two linear analyzers in the $XZ$ plane separated by angle difference $\Delta = \theta_a - \theta_b$ satisfy exact negative quantum spin correlation $E(\theta_a, \theta_b) = -\cos(\theta_a - \theta_b)$.
1. Choose Alice's angles $\theta_{a0} = 0^\circ$, $\theta_{a1} = 90^\circ$ and Bob's angles $\theta_{b0} = 45^\circ$, $\theta_{b1} = -45^\circ$. Compute $S = E(a_0, b_0) + E(a_0, b_1) + E(a_1, b_0) - E(a_1, b_1)$ explicitly and confirm Bell violation $\lvert S\rvert > 2$!
2. For a two-qubit Werner state $\rho_W(v) = v\lvert\Psi^-\rangle\langle\Psi^-\rvert + (1-v)I/4$ (where $E_{\text{noisy}} = v\,E_{\text{QM}}$), what happens to $S$ if noisy hardware cuts visibility $v$ down from $1.00$ to $0.65$? Does $\lvert S\rvert \le 2$ prove the state is unentangled, and can local hidden variables mimic projective measurements at $v = 0.65$?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Compute all four $\Delta = \theta_a - \theta_b$ pairs:**
   - $E(0^\circ, 45^\circ) = -\cos(-45^\circ) = -\frac{\sqrt{2}}{2}$
   - $E(0^\circ, -45^\circ) = -\cos(+45^\circ) = -\frac{\sqrt{2}}{2}$
   - $E(90^\circ, 45^\circ) = -\cos(+45^\circ) = -\frac{\sqrt{2}}{2}$
   - $E(90^\circ, -45^\circ) = -\cos(135^\circ) = +\frac{\sqrt{2}}{2}$
   Plug into CHSH combination:
   $$S = \left(-\frac{\sqrt{2}}{2}\right) + \left(-\frac{\sqrt{2}}{2}\right) + \left(-\frac{\sqrt{2}}{2}\right) - \left(+\frac{\sqrt{2}}{2}\right) = \mathbf{-2\sqrt{2} \approx -2.8284} \implies \lvert S\rvert = 2\sqrt{2} > 2\;\checkmark$$
2. **Noise visibility threshold ($v = 0.65$):** Scaling every correlation by $v = 0.65$ yields:
   $$\lvert S_{\text{noisy}}\rvert = 0.65 \times 2.8284 \approx \mathbf{1.838 < 2}$$
   Because $1.838 \le 2$, noise pushed visibility below the **Horodecki CHSH-violation threshold $v = 1/\sqrt{2} \approx 70.71\%$**: for $\rho_W(v) = v\lvert\Psi^-\rangle\langle\Psi^-\rvert + (1-v)I/4$, CHSH is violated iff $v > 1/\sqrt{2}$. However, failing CHSH ($\lvert S\rvert \le 2$) does **not** prove the state is unentangled—$\rho_W(v)$ is entangled for all $v > 1/3$ via the PPT criterion (at $v = 0.65$, its minimum partial-transpose eigenvalue is $(1 - 3v)/4 = -0.2375 < 0$) or entanglement witnesses. Nor does $\lvert S\rvert \le 2$ by itself prove all measurements admit an LHV model: for projective measurements, Werner (1989) gave an LHV model for $v \le 1/2$, later extended to $v \approx 0.6829$ by Hirsch et al. (2017), while non-CHSH Bell inequalities detect nonlocality down to $v > 0.7056$ (Vértesi 2008). Thus $v = 0.65$ lies in the projective-measurement LHV regime yet remains genuinely entangled!

</details>

---

### Problem 4 — Teleportation Mid-Circuit Sanity Check on $\lvert +\rangle$
Suppose Alice wants to teleport $\lvert\psi\rangle_A = \lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$ ($\alpha = \beta = \frac{1}{\sqrt{2}}$) to Bob using $\lvert\Phi^+\rangle_{BC}$.
1. Write out Bob's exact state BEFORE correction if Alice measures `(A, B) = (1, 0)` (classical bits `10`).
2. Verify Bob's corrected state after applying $Z$ and confirm $P_{\text{Bob}}(X=+) = 100\%$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Look up row `10` in the Teleportation state expansion:** When Alice projects onto $\lvert 10\rangle_{AB}$ (probability $25\%$), Bob's qubit $C$ collapses cleanly onto:
   $$\lvert\text{Bob}_{\text{raw}}\rangle = \alpha\lvert 0\rangle - \beta\lvert 1\rangle = \frac{1}{\sqrt{2}}\bigl(\lvert 0\rangle - \lvert 1\rangle\bigr) = \mathbf{\lvert -\rangle}$$
   Notice without Alice's message `10`, Bob would measure $\lvert -\rangle$ on that shot ($180^\circ$ backwards along $-X$)!
2. **Apply classical correction ($m_1 = 1 \implies Z^{1} = Z$, $m_2 = 0 \implies X^0 = I$):**
   $$Z\lvert -\rangle = \frac{1}{\sqrt{2}}\bigl(\lvert 0\rangle - (-1)\lvert 1\rangle\bigr) = \frac{1}{\sqrt{2}}\bigl(\lvert 0\rangle + \lvert 1\rangle\bigr) = \mathbf{\lvert +\rangle}$$
   Now measuring Bob in $X$ returns $+1$ with **$\mathbf{100\%}$ certainty**!

</details>

---

## 9. Summary & Bridge Forward to Lesson 3.3 (Noise, Decoherence & NISQ Reality)
- **Multiplicative Hilbert Space & Bell Pairs:** Combining $n$ qubits scales amplitude arrays by $2^n$; conditional gates ($\text{CNOT}, \text{CZ}$) create entangled Bell states ($\lvert ad - bc\rvert = 1/2$, $\mathcal{C} = 1$).
- **Nonlocality & Causal Communication:** CHSH proves entangled correlations exceed classical hidden limits ($2\sqrt{2} > 2$), yet local marginals ($50\% / 50\%$) and teleportation's 2-classical-bit requirement enforce strict speed-of-light causality.
- **Verify Live & Next Lesson:** Open `web/lesson_06.html` to sweep CHSH Bell correlations interactively, then enter **Lesson 3.3 (`lesson_07.html`) — Density Matrices, $T_1/T_2$ Decoherence & Fault-Tolerant Overhead**, where real open-system noise degrades ideal Bell states!
