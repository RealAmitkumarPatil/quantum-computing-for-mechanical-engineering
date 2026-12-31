---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Hermitian Operators, Observables & Expectation Values
### Module 1, Lesson 2 — Starting from Pure Basic Algebra

**Friendly Translations:**
- **Operator Matrix:** A $2 \times 2$ recipe machine built from two dot products.
- **Hermitian ($A = A^\dagger$):** Mirror across the diagonal + flip $+i \leftrightarrow -i$ (guarantees real readings).
- **Expectation Value ($\langle A \rangle$):** Weighted average over repeated $\pm 1$ shots.

**Bridging directly from Lesson 1.1:** state vectors, dot products, $\vert 0\rangle/\vert 1\rangle$, and $i^2 = -1$.

---

## Step 1: A $2 \times 2$ Operator Is Just Two Dot Products

Multiply each row by the column vector to tilt and scale it:
$$\begin{bmatrix} a & b \\ c & d \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} ax + by \\ cx + dy \end{bmatrix}$$

**2D Plane-Stress Bridge:** Slice a plate ($\boldsymbol{\sigma} = \begin{bmatrix} 100 & 40 \\ 40 & 40 \end{bmatrix}\text{ MPa}$) along $\mathbf{n} = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix}$:
- **Step 1 (Traction $\mathbf{t} = \boldsymbol{\sigma}\mathbf{n}$):** $\begin{bmatrix} 100(3/5) + 40(4/5) \\ 40(3/5) + 40(4/5) \end{bmatrix} = \begin{bmatrix} 60 + 32 \\ 24 + 32 \end{bmatrix} = \begin{bmatrix} 92 \\ 56 \end{bmatrix}\text{ MPa}$ *(tilted $\Rightarrow$ shear!)*.
- **Step 2 (Sandwich $\sigma_{nn} = \mathbf{n}^T\boldsymbol{\sigma}\mathbf{n}$):** $\frac{3}{5}(92) + \frac{4}{5}(56) = \frac{276 + 224}{5} = \mathbf{100\text{ MPa}}$.

---

## Bridge 1: Spectral Check ($80\% \times 120 + 20\% \times 20 = 100$)

Rotate $\boldsymbol{\sigma} = \begin{bmatrix} 100 & 40 \\ 40 & 40 \end{bmatrix}\text{ MPa}$ to shear-free principal axes:
- **Eigenvalues:** $\sigma_1 = \mathbf{120\text{ MPa}}$, $\sigma_2 = \mathbf{20\text{ MPa}}$.
- **Orthonormal axes:** $\mathbf{n}_1 = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 \\ 1 \end{bmatrix}$, $\mathbf{n}_2 = \frac{1}{\sqrt{5}}\begin{bmatrix} 1 \\ -2 \end{bmatrix}$ ($\mathbf{n}_1 \cdot \mathbf{n}_2 = 0$).
- **Squared overlaps onto $\mathbf{n} = [3/5 ; 4/5]$:** $\mathbf{n}_1\cdot\mathbf{n} = \frac{10}{5\sqrt{5}} = \frac{2}{\sqrt{5}} \implies \mathbf{80\%}$; $\mathbf{n}_2\cdot\mathbf{n} = \frac{-5}{5\sqrt{5}} = -\frac{1}{\sqrt{5}} \implies \mathbf{20\%}$.
- **Exact match:** $120(80\%) + 20(20\%) = 96 + 4 = \mathbf{100\text{ MPa}} = \mathbf{n}^T\boldsymbol{\sigma}\mathbf{n}$!

---

## Step 2: Hermitian Operators ($A = A^\dagger$)

Why can't instrument readouts be imaginary? Define the **Hermitian adjoint** $A^\dagger$ (*"A-dagger"*):
1. **Mirror** across the main diagonal ($A^T$).
2. **Flip** every $+i \leftrightarrow -i$ ($^*$).

- **Pauli $Y$ passes ($\checkmark$):** $\begin{bmatrix} 0 & -i \\ i & 0 \end{bmatrix} \xrightarrow{\text{mirror}} \begin{bmatrix} 0 & i \\ -i & 0 \end{bmatrix} \xrightarrow{+i\leftrightarrow -i} \begin{bmatrix} 0 & -i \\ i & 0 \end{bmatrix} = Y$ *(real eigenvalues $\pm 1$)*.
- **Counterexample $B$ fails ($\times$):** $\begin{bmatrix} 0 & i \\ i & 0 \end{bmatrix} \implies B^\dagger = -B \neq B$ *(imaginary eigenvalues $\pm i$)*.
- **Spectral Theorem:** $A = A^\dagger \implies$ real eigenvalues $a_j \in \mathbb{R}$, orthonormal eigenbasis $\langle a_j \vert a_k\rangle = \delta_{jk}$, and $\hat{A} = \sum_j a_j \vert a_j\rangle\langle a_j\vert$.

---

## Visual Checkpoint 1 (8s): Hermitian Adjoint Mirror-Flip & Real Spectrum

- **Clip:** `media/flow_videos/clip_04_hermitian_eigenvalues.mp4`
- **Conceptual Visualization:** Balancing mirror-and-conjugate symmetry ($A = A^\dagger$) collapses imaginary phase twists so every allowed eigenvalue locks onto the real measurement axis—exact complex twin of symmetric FEA stiffness ($\mathbf{K}$) and stress ($\boldsymbol{\sigma}$) matrices.

---

## Step 3: Meet the Three Pauli Observables ($Z, X, Y$)

| Operator | Matrix | Plain-Algebra Job | Eigenstates ($\pm 1$) |
| :--- | :--- | :--- | :--- |
| $Z$ | $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ | **Sign Checker** | $\vert 0\rangle$ ($+1$), $\vert 1\rangle$ ($-1$) |
| $X$ | $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ | **Slot Swapper** | $\vert +\rangle$ ($+1$), $\vert -\rangle$ ($-1$) |
| $Y$ | $\begin{bmatrix} 0 & -i \\ i & 0 \end{bmatrix}$ | **Swap + Clock-Twist** | $\vert +i\rangle$ ($+1$), $\vert -i\rangle$ ($-1$) |

Verify $Y\vert +i\rangle = \begin{bmatrix} 0 & -i \\ i & 0 \end{bmatrix}\frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ i \end{bmatrix} = \frac{1}{\sqrt{2}}\begin{bmatrix} -i^2 \\ i \end{bmatrix} = \frac{1}{\sqrt{2}}\begin{bmatrix} -(-1) \\ i \end{bmatrix} = +1\vert +i\rangle$, and $X^2 = Y^2 = Z^2 = I = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$.

---

## Step 4: Expectation Value $\langle A \rangle = \langle \psi \vert A \vert \psi \rangle$

Two equivalent ways to compute the long-run average readout:
- **Method A (Operator Sandwich):** Compute $A\vert\psi\rangle$, then inner-product with bra $\langle\psi\vert$ (mirroring $\mathbf{n}^T\boldsymbol{\sigma}\mathbf{n}$).
- **Method B (Born Weighted Average):** $\langle A \rangle = \sum_j a_j P(a_j)$.

On Lesson 1.1's state $\vert\psi\rangle = \frac{3}{5}\vert 0\rangle + \frac{4i}{5}\vert 1\rangle$ ($\langle\psi\vert = [3/5,\; -4i/5]$):
- $Z\vert\psi\rangle = [3/5;\; -4i/5] \implies \langle Z \rangle = \frac{9}{25} - \frac{16}{25} = \mathbf{-\frac{7}{25} = -0.28}$.
- Check Born average: $(+1)(36\%) + (-1)(64\%) = \mathbf{-0.28}$ $\checkmark$

---

## Step 5: Comparing $\langle Z \rangle$, $\langle X \rangle$, $\langle Y \rangle$ & The Die-Average Trap

Complete Pauli readout fingerprint for $\vert\psi\rangle = \frac{3}{5}\vert 0\rangle + \frac{4i}{5}\vert 1\rangle$:
- $X\vert\psi\rangle = [4i/5;\; 3/5] \implies \langle X \rangle = \frac{12i}{25} - \frac{12i}{25} = \mathbf{0}$ *($50\%$ $+1$, $50\%$ $-1$)*.
- $Y\vert\psi\rangle = [4/5;\; 3i/5] \implies \langle Y \rangle = \frac{12}{25} - \frac{12i^2}{25} = \frac{12}{25} + \frac{12}{25} = \mathbf{+\frac{24}{25} = +0.96}$ *($98\%$ $+1$, $2\%$ $-1$)*.
- **Unity Check:** $0^2 + (24/25)^2 + (-7/25)^2 = \frac{576 + 49}{625} = 1$ *(7–24–25 triangle!)*.

> **The "Die-Average" Trap:** A fair die averages $3.5$, yet you NEVER roll $3.5$! Likewise, $\langle Z \rangle = -0.28$ is never seen on one shot—every single measurement collapses strictly to **$+1$** or **$-1$**.

---

## Visual Checkpoint 2 (8s): Expectation Sandwich vs. Single-Shot Collapse

- **Clip:** `media/flow_videos/clip_05_expectation_sandwich.mp4`
- **Conceptual Visualization:** Deterministic normal traction $\sigma_{nn} = 100\text{ MPa}$ contrasts with discrete $\pm 1$ Pauli shots whose running sample mean converges toward $\langle Z \rangle = -0.28$.

---

## Step 6: Spread ($\Delta A$) & Non-Commuting Rotations

Measure scatter around the mean via **standard deviation** $\Delta A = \sqrt{\langle A^2\rangle - \langle A\rangle^2}$; for Pauli observables ($A^2 = I$, outcomes $\pm 1$), this simplifies to $\Delta A = \sqrt{1 - \langle A\rangle^2}$:
- For $\vert\psi\rangle$: $\Delta Z = \sqrt{1 - 49/625} = \frac{24}{25} = \mathbf{0.96}$, $\Delta X = \mathbf{1.00}$, $\Delta Y = \frac{7}{25} = \mathbf{0.28}$.

Define $[A, B] = AB - BA$ *(to multiply $AB$, feed each column of $B$ into $A$)*:
- **ME Analogy:** 3D rigid-body $90^\circ$ rotations do NOT commute ($R_z R_x \neq R_x R_z$).
- **Pauli calculation:** $XZ = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ and $ZX = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$, so:
  $$[X, Z] = XZ - ZX = \begin{bmatrix} 0 & -2 \\ 2 & 0 \end{bmatrix} = -2i\begin{bmatrix} 0 & -i \\ i & 0 \end{bmatrix} = \mathbf{-2iY \neq 0}$$

---

## Step 7: Robertson–Heisenberg Uncertainty Trade-Off

Because $[X, Z] = -2iY$, quantum mechanics enforces a strict spread floor:
$$\Delta X \cdot \Delta Z \ge \frac{1}{2}\lvert \langle [X, Z] \rangle \rvert = \frac{1}{2}\lvert \langle -2iY \rangle \rvert = \lvert \langle Y \rangle \rvert \quad (\text{since } \lvert -2i\rvert = 2)$$

- **On $\vert\psi\rangle = [3/5;\; 4i/5]$:** $(1.00)(0.96) = \mathbf{0.96} \ge \lvert +0.96 \rvert$ *(exact saturation!)*.
- **On $\vert 0\rangle$:** $\Delta Z = \mathbf{0}$ (100% sharp!), while $\vert 0\rangle = (\vert+\rangle+\vert-\rangle)/\sqrt{2}$ splits $50/50$ in $X$ ($\Delta X = \mathbf{1.00}$)!
- **Golden Rule:** Non-commuting observables cannot share a complete common eigenbasis; Pauli $X$ and $Z$ ($XZ = -ZX$, on $\mathbb{C}^2$ or any register) share no common eigenvector at all, even on an ideal zero-noise chip.

---

## Visual Checkpoint 3 (9s): Non-Commuting 3D Rotations & Uncertainty Trade-Off

- **Clip:** `media/flow_videos/clip_06_noncommuting_rotations.mp4`
- **Conceptual Visualization:** Non-commuting 3D book rotations ($R_z R_x \neq R_x R_z$) mirror $[X, Z] = -2iY \neq 0$: tightening the spread of one observable automatically widens the incompatible observable's histogram.

---

## Physics Integrity Check: Three Distinct Noise Mechanisms

1. **Intrinsic Uncertainty ($\Delta A$):** Present even at absolute-zero ($0\text{ K}$) with perfect gates whenever $[A, B] \neq 0$.
2. **Finite-Shot Scatter ($\propto 1/\sqrt{N_{\text{shots}}}$):** Statistical fluctuation around $\langle A \rangle$ because each shot reveals one bit ($\pm 1$).
3. **NISQ Hardware Decoherence ($T_1 / T_2$):** Thermal energy loss and phase scrambling bias real chips—while classical FEA eigensolvers compute exact $\mathbf{n}^T\boldsymbol{\sigma}\mathbf{n}$ without collapse or noise.

---

## Exact Verification: Quiz 2 & Qiskit Explorer

- **Quiz 2 (`quiz_02.json`):** 5 self-grading questions with basic-algebra decoder hints and ME analogies.
- **Interactive Qiskit Lab (`web/lesson_02.html`):**
  - Verifies $\langle Z \rangle = -0.28$, $\langle X \rangle = 0$, $\langle Y \rangle = +0.96$, $[X, Z] = -2iY$, and Qiskit `StatevectorSampler` convergence across $16\text{–}4{,}096$ shots.
  - Explore the live $(\theta, \phi)$ **Expectation & Uncertainty Slider** right inside the Lab tab!
