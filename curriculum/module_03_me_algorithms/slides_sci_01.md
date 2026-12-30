---
marp: true
theme: default
paginate: true
math: katex
---

# Module 5, Lesson 5.1: Hamiltonian Simulation & Trotter–Suzuki Splitting
**UC Berkeley Math 275 (Lin Lin) · MIT 8.370 · Stanford CS 269Q**
*BCH commutator error, Lie–Trotter vs. Strang–Suzuki, and Pauli CNOT staircases*

---

## Slide 1: Why Hamiltonian Simulation ($e^{-iHt}$) Matters
- Drives **Quantum Phase Estimation (QPE)**, **HHL linear FEA** ($e^{i\mathbf{K}t}$), and materials dynamics
- Hardware microchips lack single gates for general $2^n \times 2^n$ matrices $\hat{H} = H_A + H_B$
- Must split $e^{-i(H_A+H_B)t}$ into elementary non-commuting rotations!

---

## Slide 2: Baker–Campbell–Hausdorff (BCH) Matrix Error
- Scalars satisfy $e^{a+b} = e^a e^b$; non-commuting matrices ($[A,B] \neq 0$) do **not**!
- $e^{A\Delta t}e^{B\Delta t} = \exp\big((A+B)\Delta t + \frac{\Delta t^2}{2}[A,B] + O(\Delta t^3)\big)$
- Global error over $r$ steps ($\Delta t = t/r$): **$O(t^2 / r)$** (slope `1.0`)

---

## Slide 3: 2nd-Order Symmetric Strang–Suzuki Splitting
- Palindrome step: $S_2(\Delta t) = e^{-iH_A\Delta t/2}\, e^{-iH_B\Delta t}\, e^{-iH_A\Delta t/2}$
- Time-reversal symmetry $S_2(-\Delta t) = S_2(\Delta t)^{-1}$ kills ALL even error powers ($\Delta t^2, \Delta t^4$)!
- Global error drops quadratically to **$O(t^3 / r^2)$** (slope `2.0`)

---

## Slide 4: Worked Example 1 — $H = Z + 0.8 X$ ($r = 4$, Project 3B)
- Commutator norm $\|[Z, 0.8X]\|_2 = \|1.6i Y\|_2 = \mathbf{1.600}$
- 1st-Order Lie–Trotter ($r=4$): error = **`0.15073`** (`15.1%`)
- 2nd-Order Strang–Suzuki ($r=4$): error = **`0.01236`** (**$12.2\times$ smaller!**)

---

## Slide 5: Adjacent Half-Step Merging Bonus!
- Multiplying $S_2(\Delta t)^r$ merges trailing $e^{-iH_A\Delta t/2}$ + leading $e^{-iH_A\Delta t/2}$ into $e^{-iH_A\Delta t}$
- $r$ Strang steps cost only **$2r + 1$** sub-blocks (almost identical depth to 1st-order $2r$!)

---

## Slide 6: ME Bridge — Symplectic Leapfrog & Strang PDE Splitting
- Advection–diffusion / Verlet dynamics: $\mathcal{L}_A(\Delta t/2)\,\mathcal{L}_B(\Delta t)\,\mathcal{L}_A(\Delta t/2)$
- Strictly symplectic ($\leftrightarrow$ unitary $U^\dagger U = I$): zero artificial damping or blow-up!
- Project 3B log-log empirical slopes: Lie = **`1.0068`**, Strang = **`2.0076`**!

---

## Slide 7: Multi-Term Scaling & Tolerance Trade-Offs
- For $L$ Pauli terms $\hat{H} = \sum_\gamma H_\gamma$, forward + reverse sweeps give $O(t^3 / r^2)$ error
- **Worked Ex 2:** Tightening accuracy $100\times$ costs $100\times$ steps for Lie ($O(1/\epsilon)$), only **$10\times$** for Strang ($O(1/\sqrt{\epsilon})$)!

---

## Slide 8: Higher-Order Suzuki Fractals ($S_4, S_6$) Trade-Off
- Recursive 4th/6th-order symmetric stages shrink error to $O(\Delta t^4), O(\Delta t^6)$
- Cost: $5^{k-1}$ multiplier per stage (`5×` sub-steps for $S_4$, `25×` for $S_6$)
- Strang 2nd-order or 4th-order hits the sweet spot for quantum + classical PDEs

---

## Slide 9: Worked Example 3 — Compiling Pauli Strings (`CNOT` Staircases)
- To compile $e^{-i\theta (X_1 \otimes Z_0)}$ into native hardware gates:
  1. Rotate $X_1 \to Z_1$ via `H(1)`
  2. Parity `CNOT(1→0)` + single-qubit `RZ(2θ, 0)` + uncompute `CNOT(1→0)`
  3. Restore `H(1)` — strictly **$2(k-1)$ CNOTs** for any $k$-local Pauli!

---

## Slide 10: Worked Example 4 — HHL Depth Wall & Path Beyond Trotter
- Simulating a 10-qubit FEA $e^{i\mathbf{K}t}$ for HHL (`t=20, r=100, L=12`) takes $\sim 14{,}400$ `CNOT`s
- Exceeds un-corrected NISQ depth limits ($D \sim 50\text{–}300$) $\implies$ demands fault tolerance!
- Precision $O(1/\sqrt{\epsilon})$ vs. logarithmic **$O(\log(1/\epsilon))$** motivates QSVT (Lesson 5.3)

---

## Slide 11: Interactive Trotter–Suzuki Lab
- Vary Trotter steps $r$ and simulation time $t$ live
- Watch Strang–Suzuki hug the exact curve while log-log slope `2.0` beats slope `1.0` in `web/lesson_sci_01.html`!

---

## Slide 12: Four Operator-Splitting Pitfalls
- $[A, B] \neq 0$ breaks $e^{A+B} = e^A e^B$
- Strang merges adjacent half-steps with almost zero extra gates
- Real NISQ hardware faces a U-shaped curve balancing Trotter error vs. $(1-p)^D$ noise

---

## Slide 13: Summary, Quiz 5.1 & Link to HHL / QSVT
- BCH errors, Lie vs. Strang splitting, symplectic PDEs & Pauli staircases mastered
- Complete Quiz 5.1, then see how HHL (`5.2`) and QSVT (`5.3`) put $e^{-iHt}$ to work on $\mathbf{K}\mathbf{u}=\mathbf{f}$!
