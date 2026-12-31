---
marp: true
theme: default
paginate: true
math: katex
---

# Module 5, Lesson 5.3: LCU, Block Encoding & QSVT Matrix Inversion
**UC Berkeley Math 275 (Lin Lin) · Caltech ACM 221 / Gilyén et al. (STOC 2019) · MIT 8.370**
*Embedding non-unitary FEA stiffness inside unitaries & Chebyshev inversion*

---

## Slide 1: Going Beyond HHL's $O(\kappa^2 / \epsilon)$ Baseline
- HHL (2009) $O(\kappa^2/\epsilon)$ $\to$ Ambainis (2012) `VTAA` $O(\kappa\log^3\kappa)$ $\to$ Childs–Kothari–Somma (2017) **first $O(\kappa\,\text{polylog}(\kappa/\epsilon))$ without QPE!**
- **QSVT (2019)** unified this framework (degree $O(\kappa \log(\kappa/\epsilon))$); Costa et al. (2022) hit optimal $O(\kappa\log(1/\epsilon))$ via discrete adiabatic filtering

---

## Slide 2: Basic Algebra Warm-Up — Unitary Dilation of Scalars
- Real scalar $|x| \le 1$ is non-unitary alone
- Embed inside top-left block of $W(x) = \begin{bmatrix} x & -\sqrt{1-x^2} \\ \sqrt{1-x^2} & x \end{bmatrix}$ ($W^T W = I$!)
- Generalize to $N\times N$ matrices: $(\langle 0|_a \otimes I) U_A (|0\rangle_a \otimes I) = \mathbf{A} / \alpha$

---

## Slide 3: Linear Combination of Unitaries (`PREPARE` + `SELECT`)
- Decompose $\mathbf{A} = \sum_j \alpha_j U_j$ ($\alpha = \sum |\alpha_j|$ = 1-norm subnormalization)
- `PREPARE` loads $\sqrt{\alpha_j/\alpha}$; `SELECT` applies controlled-$U_j$; `PREPARE†` uncomputes!
- Post-selecting ancilla $|0\rangle_a$ implements non-unitary $\mathbf{A}/\alpha$ coherently

---

## Slide 4: Worked Example 1 — 2-Qubit Truss Block Encoding ($\mathbf{K} = 3I - X$)
- $\mathbf{K} = 3I + 1(-X) \implies \alpha = 4$:
  1. `PREPARE`: $R_y(\pi/3)|0\rangle_a = \frac{\sqrt{3}}{2}|0\rangle_a + \frac{1}{2}|1\rangle_a$
  2. `SELECT`: `I` on $|0\rangle_a$, `-X` on $|1\rangle_a$ (`CX + Z`)
  3. `PREPARE†`: recovers $(3I - X)/4$ to **$1.11\times 10^{-16}$** in Project 3B!

---

## Slide 5: Subnormalization Penalty $\alpha$ & Repetition Counts
- Single-shot probability is $p = \|A|\psi\rangle\|^2 / \alpha^2$ (`0.2500` on truss $|+\rangle$, so ~4 trials)
- Repeat-until-success takes $O(1/p) = O(\alpha^2 / \|A|\psi\rangle\|^2)$ trials; **AA** cuts coherent repetitions to $O(1/\sqrt{p}) = O(\alpha / \|A|\psi\rangle\|)$ (same $p$!)
- Naive QSVT inversion adds an extra $O(\kappa)$ AA factor ($\implies O(\kappa^2\log(\kappa/\epsilon))$) unless `VTAA` or adiabatic filtering is used!

---

## Slide 6: Quantum Signal Processing (QSP) in 2D
- Alternate signal block $W(x)$ with programmable $Z$-rotations $e^{i\phi_k Z}$:
  $$U_\Phi(x) = e^{i\phi_0 Z} W(x) e^{i\phi_1 Z} \cdots W(x) e^{i\phi_d Z}$$
- Top-left entry produces ANY bounded parity polynomial $P_d(x)$ ($|P_d(x)| \le 1$)!

---

## Slide 7: Lifting QSP $\to$ QSVT Across All Singular Values
- Replace $W(x)$ with block encoding $U_A$, and $e^{i\phi_k Z}$ with ancilla reflections $\Pi_{\phi_k}$
- By Jordan's Lemma, **all singular values** transform simultaneously: $\sigma_j/\alpha \mapsto P_d(\sigma_j/\alpha)$
- Zero QPE registers and zero inverse $\text{QFT}^\dagger$ needed!

---

## Slide 8: Worked Example 2 — Odd Chebyshev Matrix Inverse (Project 3B)
- Odd polynomial $P_d(x) \approx (1/\kappa)/x$ on $[-1, -1/\kappa] \cup [1/\kappa, 1]$
- Chebyshev convergence: error drops **exponentially** in degree $d$:
  - $d=9 \to 0.204$, $d=15 \to \mathbf{0.0529}$, $d=25 \to \mathbf{0.0047}$ (`< 0.005`)!
  - Recovers toy truss $\mathbf{K}^{-1}$ within $0.013$ at $d=15$!

---

## Slide 9: Worked Example 3 — Leading Degree Scale ($\kappa = 100, \epsilon = 10^{-4}$)
- **HHL baseline ($O(\kappa^2/\epsilon)$):** $\sim \mathbf{10^8}$ relative matrix calls
- **QSVT leading degree ($\kappa \ln(1/\epsilon)$):** $\sim \mathbf{921}$ (note: omits $\log\kappa$, $\alpha$, and extra $O(\kappa)$ naive-AA factor without `VTAA`/adiabatic filtering!)

---

## Slide 10: ME Bridge — Polynomial Filtering: CG vs. QSVT
- QSVT shares CG's polynomial-filtering idea, **not** its degree or role: it is a **polynomial solver**, not a preconditioner
- Bounding an odd polynomial on $[-1, 1]$ forces **$\Theta(\kappa)$** degree vs. SPD CG's **$O(\sqrt{\kappa}\log(1/\epsilon))$** (~46–50 matvecs vs. ~921 at $\kappa=100, \epsilon=10^{-4}$)
- Quantum gain can come only from `polylog(N)` per-query cost with cheap state prep & scalar readout!

---

## Slide 11: Interactive QSVT Chebyshev & Scaling Lab
- Vary Chebyshev polynomial degree $d$ and condition number $\kappa$ live
- Inspect exponential fit error $\epsilon(d)$ and HHL vs. QSVT scaling curves in `web/lesson_sci_02.html`!

---

## Slide 12: Honest Guardrails — What QSVT Still Cannot Escape
- Output remains a quantum state $|u\rangle$: full $10^7$-node CAD readout still hits the **microscopic straw**!
- Total cost multiplies by subnormalization $\alpha$ & demands fault-tolerant QEC
- Classical Algebraic Multigrid Preconditioned Conjugate Gradient (AMG-PCG) & GPU solvers lead today

---

## Slide 13: Summary, Quiz 5.3 & Path to VQE / QAOA / QLBM
- LCU, Block Encoding, QSP, and QSVT Chebyshev inversion mastered
- Complete Quiz 5.3, then continue through VQE (`5.4`), QAOA (`5.5`), and CFD (`5.6`)!
