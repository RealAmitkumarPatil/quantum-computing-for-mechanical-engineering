---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Quantum State Vectors, Hilbert Space & Bra-Ket Notation
### Module 1, Lesson 1 — Starting from Pure Basic Algebra

**Friendly Translations:**
- **State Vector:** Just a stacked list of numbers.
- **Hilbert Space:** A complex room for lists with a positive-length rule.
- **Bra-Ket Notation:** Compact bracket shorthand for lists and overlap.

**Only 3 prerequisites:** $3^2 + 4^2 = 5^2$, percentages summing to $100\%$, and $i^2 = -1$.

---

## Step 1: A Vector Is Just a List of Numbers

Walk $3\text{ m}$ East and $4\text{ m}$ North $\longrightarrow$ stack into a column list:
$$\mathbf{v} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}, \qquad \|\mathbf{v}\| = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5\text{ m}$$

- **Normalize** (divide every slot by length $5$ to get **$\hat{\mathbf{v}}$** "v-hat", length $1$):
  $$\hat{\mathbf{v}} = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix}, \qquad \left(\frac{3}{5}\right)^2 + \left(\frac{4}{5}\right)^2 = \frac{9}{25} + \frac{16}{25} = 0.36 + 0.64 = 1.00\;(36\% + 64\% = 100\%)$$
- **Quick pre-seed:** Walking $1$ East and $1$ North has length $\sqrt{1^2 + 1^2} = \sqrt{2}$, so its length-$1$ list is $\frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1/\sqrt{2} \\ 1/\sqrt{2} \end{bmatrix}$.

---

## Step 2: Measuring Overlap (Multiply & Add)

Multiply matching slots of two lists and add: $\text{Overlap} = a_1 b_1 + a_2 b_2$.

- **Easy check (East vs. North):** $\begin{bmatrix} 1 \\ 0 \end{bmatrix} \cdot \begin{bmatrix} 0 \\ 1 \end{bmatrix} = (1)(0) + (0)(1) = 0$ ($90^\circ$ perpendicular!).
- **Diagonal check ($+45^\circ$ vs. $-45^\circ$):** Remember $(1/\sqrt{2}) \times (1/\sqrt{2}) = 1/2$:
  $$\begin{bmatrix} 1/\sqrt{2} \\ 1/\sqrt{2} \end{bmatrix} \cdot \begin{bmatrix} 1/\sqrt{2} \\ -1/\sqrt{2} \end{bmatrix} = \left(\frac{1}{\sqrt{2}}\right)\!\left(\frac{1}{\sqrt{2}}\right) + \left(\frac{1}{\sqrt{2}}\right)\!\left(-\frac{1}{\sqrt{2}}\right) = \frac{1}{2} - \frac{1}{2} = 0$$

---

## Bridge 1: Rotating a Steel Cube to Clean Axes

Inside a loaded bridge beam (studied with Finite Element Analysis, **FEA**), a tiny steel cube feels pushes and sideways rubbing (**shear**).
- Rotate the cube to its sweet spot: sideways shear vanishes, leaving perpendicular **principal axes** (**eigenvectors**) and real push/pull numbers (**eigenvalues** $\sigma_1, \sigma_2, \sigma_3$).
- **Weighted-average preview:** Along a direction with squared overlaps $\frac{1}{5}$ ($20\%$) and $\frac{4}{5}$ ($80\%$) onto axes of $130\text{ MPa}$ and $30\text{ MPa}$:
  $$130\!\left(\frac{1}{5}\right) + 30\!\left(\frac{4}{5}\right) = 26 + 24 = 50\text{ MPa}$$
- **Vocab decoder:** Real symmetric matrices ($\mathbf{K} = \mathbf{K}^T$, $\boldsymbol{\sigma} = \boldsymbol{\sigma}^T$) yield real eigenvalues and perpendicular axes ($\delta_{mn} = 1$ if $m=n$, else $0$).

---

## Visual Checkpoint 1 (8s): 3D Stress Cube $\rightarrow$ Bra-Ket Projection

- **Clip:** `media/flow_videos/clip_01_stress_eigenvectors.mp4`
- **Conceptual Visualization:** Rotating the steel stress cube eliminates sideways shear and reveals three clean perpendicular reference axes (its **basis**)—just like projecting a quantum state onto an eigenbasis.

---

## Bridge 2: Two Blocks on Springs

Pull Block 1 ($1\text{ m}$) and leave Block 2 at $0\text{ m}$: $\mathbf{u}(0) = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$.
That starting shape is an exact $50/50$ mix of two perpendicular patterns (**in-phase** $\boldsymbol{\phi}_1$ and **out-of-phase** $\boldsymbol{\phi}_2$, nicknamed $|+\rangle$ and $|-\rangle$):

$$\frac{1}{\sqrt{2}}\begin{bmatrix} 1/\sqrt{2} \\ 1/\sqrt{2} \end{bmatrix} + \frac{1}{\sqrt{2}}\begin{bmatrix} 1/\sqrt{2} \\ -1/\sqrt{2} \end{bmatrix} = \begin{bmatrix} 1/2 \\ 1/2 \end{bmatrix} + \begin{bmatrix} 1/2 \\ -1/2 \end{bmatrix} = \begin{bmatrix} 1/2 + 1/2 \\ 1/2 - 1/2 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$$

*(Optional ME note: $\mathbf{K}\boldsymbol{\phi}_n = \lambda_n \mathbf{M}\boldsymbol{\phi}_n$ with mass-orthonormality $\boldsymbol{\phi}_m^T \mathbf{M} \boldsymbol{\phi}_n = \delta_{mn}$, where $(\cdot)^T$ flips column to row.)*

---

## Visual Checkpoint 2 (8s): Coupled 2-DOF Modes $\rightarrow$ Qubit Space

- **Clip:** `media/flow_videos/clip_02_modal_superposition.mp4`
- **Conceptual Visualization:** In-phase (symmetric) and out-of-phase (antisymmetric) spring modes morph smoothly into a qubit's two perpendicular basis directions.

---

## Step 3: Complex Numbers, Hilbert Space & Hermitian Operators

Recall $i^2 = -1$ ($1$ points to 3 o'clock; $i$ points $90^\circ$ up to 12 o'clock).
- **Trap:** Squaring $\begin{bmatrix} 3 \\ 4i \end{bmatrix}$ naively gives $3^2 + (4i)^2 = 9 - 16 = -7 < 0$!
- **Fix (flip $+i \to -i$ on the first copy, written $z^*$ "z-star"):**
  $$(3)(3) + (-4i)(4i) = 9 - 16i^2 = 9 - 16(-1) = 25 \implies \text{Length} = 5 \implies \begin{bmatrix} 3/5 \\ 4i/5 \end{bmatrix}$$
- **Mixed size-squared:** $|3 + 4i|^2 = (3 - 4i)(3 + 4i) = 9 + 12i - 12i - 16(-1) = 25 = 3^2 + 4^2$.
- **Two key terms:** A room of complex lists with this sign-flipped overlap rule is a **Hilbert space** ($\mathcal{H}$). The complex twin of a real symmetric matrix is a **Hermitian operator** ($\hat{A} = \hat{A}^\dagger$), guaranteeing real measurement numbers and perpendicular eigenstates.

---

## Step 4: Bra-Ket Notation Made Simple

Say $\psi$ = *"psi"* and $\phi$ = *"phi"*.

| Symbol | Name | Plain-Algebra Meaning |
| :--- | :--- | :--- |
| $\vert\psi\rangle$ | **Ket** | Vertical column list, e.g. $\begin{bmatrix} 3/5 \\ 4i/5 \end{bmatrix}$ |
| $\langle \phi \vert$ | **Bra** | Flipped horizontal row list ($+i \to -i$) |
| $\langle \phi \vert \psi \rangle$ | **Bra-Ket** | Multiply matching slots & add ($\sum_j \phi_j^* \psi_j$) |
| $\vert j\rangle\langle j\vert$ | **Ket-Bra** | Projector matrix onto basis direction $\vert j\rangle$ |

**Worked check:** $\langle \psi \vert \psi \rangle = \begin{bmatrix} 3/5 & -4i/5 \end{bmatrix}\begin{bmatrix} 3/5 \\ 4i/5 \end{bmatrix} = \frac{9}{25} - \frac{16i^2}{25} = \frac{9 + 16}{25} = 1$, and $\langle 0 \vert \psi \rangle = \frac{3}{5}$ (with $\langle 0 \vert = [1, 0]$, introduced next).

---

## Step 5: Qubits, Computational Basis & Born's Rule

The **computational basis** is $\{|0\rangle, |1\rangle\}$ where $|0\rangle = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ and $|1\rangle = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$.
With $\alpha$ (*"alpha"*) and $\beta$ (*"beta"*), $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle = \begin{bmatrix} \alpha \\ 0 \end{bmatrix} + \begin{bmatrix} 0 \\ \beta \end{bmatrix} = \begin{bmatrix} \alpha \\ \beta \end{bmatrix}$ ($|\alpha|^2 + |\beta|^2 = 1$).

- **Born's Rule:** $P(\text{outcome}) = |\langle \text{outcome} \vert \psi \rangle|^2$.
- For $|\psi\rangle = \frac{3}{5}|0\rangle + \frac{4i}{5}|1\rangle$:
  $$P(0) = \left(\frac{3}{5}\right)^2 = \frac{9}{25} = 36\%, \qquad P(1) = \left(-\frac{4i}{5}\right)\!\left(\frac{4i}{5}\right) = \frac{16}{25} = 64\%$$

---

## Step 6: Why the Clock-Hand Angle (Relative Phase) Matters

Measure in the diagonal basis $\langle + \vert = [1/\sqrt{2},\; 1/\sqrt{2}]$, $\langle - \vert = [1/\sqrt{2},\; -1/\sqrt{2}]$ using $(5\sqrt{2})^2 = 25 \times 2 = 50$:

- **Aligned $|\phi\rangle = \frac{3}{5}|0\rangle + \frac{4}{5}|1\rangle$ ($0^\circ$):**
  $\langle + \vert \phi \rangle = \frac{3+4}{5\sqrt{2}} = \frac{7}{5\sqrt{2}} \implies P(+) = \frac{7^2}{50} = \frac{49}{50} = 98\%,\quad P(-) = \frac{(-1)^2}{50} = 2\%$
- **Rotated $|\psi\rangle = \frac{3}{5}|0\rangle + \frac{4i}{5}|1\rangle$ ($90^\circ$):**
  $\langle + \vert \psi \rangle = \frac{3+4i}{5\sqrt{2}} \implies P(+) = \frac{\lvert 3+4i\rvert^2}{50} = \frac{3^2+4^2}{50} = \frac{25}{50} = 50\%,\quad P(-) = 50\%$

- **Global phase** (rotating *both* slots together, e.g. $i|\psi\rangle$) is invisible; **relative phase** (rotating *one* slot) drives interference!

---

## Visual Checkpoint 3 (9s): Relative Phase Interference

- **Clip:** `media/flow_videos/clip_03_relative_phase.mp4`
- **Conceptual Visualization:** Both panels start at $36\%$ and $64\%$, yet spinning one tiny phase dial $90^\circ$ turns $98\%$ constructive buildup into an even $50/50$ split.

---

## Where Classical Analogies Stop (Honest Reality)

1. **Coin-Flip Collapse & Shot Noise:** Classical gauges read continuous motion in $1$ run. Measuring a qubit returns one bit ($0$ or $1$) and collapses it; error shrinks as $1/\sqrt{N_{\text{shots}}}$ (cutting error $10\times$ takes $100\times$ more runs!).
2. **Exponential List Growth:** $10$ spring blocks $= 10$ slots; $10$ qubits $= 2^{10} = 1{,}024$ slots; $30$ qubits $\approx 1$ billion slots.
3. **NISQ Hardware Reality:** Noisy Intermediate-Scale Quantum (**NISQ**) chips suffer energy loss and clock-angle scrambling from heat/noise ($T_1/T_2$ decoherence)—classical FEA remains vastly faster and more accurate for practical meshes today.

---

## Exact Verification: Project 1 & Quiz 1

- **Quiz 1 (`quiz_01.json`):** 5 self-grading questions with step-by-step algebra hints and ME analogies.
- **Project 1 (`projects/project_01_coupled_oscillator_vs_qubit/`):**
  - Compare weak center spring ($k_c/k = 0.05$) vs. strong center spring ($k_c/k = 0.50$) against Qiskit's 1-qubit oscillation circuit $R_x(\Omega t)$ cycling smoothly between $|0\rangle$ and $|1\rangle$.
  - Verified energy conservation ($10^{-10}$) and probability conservation ($10^{-16}$).
