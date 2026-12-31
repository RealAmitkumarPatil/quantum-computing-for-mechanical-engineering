---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 5, Lesson 5.5: QAOA for Discrete Truss Sizing
### Paired with Project 3 Part C — Combinatorial Catalog Choices vs. MILP

- **Big Idea:** Structural members often select discrete catalog steel cross-sections $x_i \in \{0, 1\}$ (**QUBO**: *Quadratic Unconstrained Binary Optimization*).
- **Quantum Bridge:** Map binary choices onto diagonal Ising Hamiltonians $H_C$, then alternate phase tagging $U_C(\gamma)$ and transverse mixers $U_M(\beta)$ (**QAOA**) to amplify the lightest valid design!
- **Honest Benchmark:** Compare directly against **Branch-and-Bound MILP** (`HiGHS`, `Gurobi`).

---

## Slide 2: Binary Truss Formulation & Idempotency Simplification ($x_i^2 = x_i$)

Choose bar cross-sections $x_1, x_2 \in \{0, 1\}$ with steel weights $(1, 2)$ and load constraint $x_1 + x_2 = 1$ (penalty $P = 4$):

$$C(x_1, x_2) = x_1 + 2x_2 + 4(x_1 + x_2 - 1)^2$$

- Using binary idempotency **$x_i^2 = x_i$** collapses quadratic squares into exact linear + cross terms:
  $$C(x_1, x_2) = \mathbf{4 - 3x_1 - 2x_2 + 8 x_1 x_2}$$

---

## Slide 3: Exact Enumeration of All 4 Catalog Configurations

- `(0, 0)` $\vert 00\rangle$ (0 bars — structural collapse): $4.0$
- **`(1, 0)` $\vert 10\rangle$ (Bar 1 only — optimal light truss):** **$1.0\;\star$**
- `(0, 1)` $\vert 01\rangle$ (Bar 2 only — valid, heavier): $2.0$
- `(1, 1)` $\vert 11\rangle$ (Both bars — redundant overbuilt): $7.0$

Uniform random coin guessing hits optimal $\vert 10\rangle$ only **$25.0\%$** of shots ($1/4$).

---

## Slide 4: Exact Spin Translation ($x_i = (1 - Z_i)/2$) to Ising $H_C$

Convert classical bits $\{0, 1\}$ to Pauli-$Z$ eigenvalues $\{+1, -1\}$:

$$H_C = 4 - \frac{3}{2}(1-Z_1) - (1-Z_2) + 2(1-Z_1)(1-Z_2) = \mathbf{3.5\,I - 0.5\,Z_1 - 1.0\,Z_2 + 2.0\,Z_1 Z_2}$$

- Check $\vert 10\rangle$ ($Z_1 = -1, Z_2 = +1$): $3.5 + 0.5 - 1.0 - 2.0 = \mathbf{1.0}\;\checkmark$!
- Every diagonal cost eigenvalue matches QUBO identically.

---

## Slide 5: Circuit Synthesis — Translating $H_C$ Into $R_Z$ & $\text{CNOT}\text{--}R_Z\text{--}\text{CNOT}$

Remember $R_Z(\alpha) = e^{-i(\alpha/2)Z}$ and $R_{ZZ}(\alpha) = e^{-i(\alpha/2)Z\otimes Z}$:
- Single-qubit field terms: $R_Z(-1.0\gamma)$ on Wire 1, $R_Z(-2.0\gamma)$ on Wire 2.
- Coupling $+2.0\gamma Z_1 Z_2$: **`CNOT(1→2) — R_Z(4γ) — CNOT(1→2)`**!
- Transverse mixer $U_M(\beta) = e^{-i\beta(X_1 + X_2)}$: parallel **`R_X(2β)`** gates!

---

## Slide 6: Why Both Phase Separator and $X$-Mixer Are Essential

<!-- FLOW_VISUAL: QAOA Phase Separator and Mixer Interference | Duration: 8s | Conceptual visualization depicting four equal truss design bars accumulating phase rotations proportional to their structural cost C(x) before an X-mixer gate interferes phases constructively onto the minimum-cost bar |10> -->

1. Initialize $\vert +\rangle^{\otimes 2}$ ($25\%$ uniform across all 4 designs).
2. **Phase Separator $U_C(\gamma)$ alone** only twists complex clocks ($e^{-i\gamma C(x)}$), leaving every probability fixed at $25\%$!
3. **Transverse Mixer $U_M(\beta)$** mixes adjacent bitstrings so cost phases interfere constructively onto $\vert 10\rangle$!

---

## Slide 7: Exact Project 3 Performance — $p = 1$ ($81.0\%$) & $p = 2$ ($99.7\%$)

- **$p = 0$ (No circuit):** $P(\vert 10\rangle) = \mathbf{25.0\%}$, $\langle H_C\rangle = 3.50$.
- **$p = 1$ ($\gamma_1 \approx 2.2045$, $\beta_1 \approx 2.2261$ rad):** $P(\vert 10\rangle) = \mathbf{81.04\%}$, $\langle H_C\rangle = 1.373$.
- **$p = 2$ (BFGS-tuned 2 layers):** Concentrates **$P(\vert 10\rangle) = \mathbf{99.66\%}$** ($\sim 99.7\%$ across $10{,}000$ Qiskit shots!).

---

## Slide 8: Worked Example — Soft-Penalty Collapse Pitfall ($P = 0.5$ Failure)

What happens if penalty weight $P$ is chosen too small ($P = 0.5$ instead of $4.0$)?

$$C_{\text{bad}}(x_1, x_2) = x_1 + 2x_2 + 0.5(x_1 + x_2 - 1)^2$$

- Collapse `(0, 0)` drops to $C_{\text{bad}}(0, 0) = \mathbf{0.50} < 1.00$!
- Even an exact noiseless QPU happily outputs **`00` structural collapse**! Setting $P > \max c_i$ separates valid vs. invalid bitstrings—but gigantic $P$ ruins optimizer smoothness.

---

## Slide 9: Scaling Up — 3-Bar Bridge Truss QUBO to Ising ($H_C$)

Selecting $2$ bars from $3$ ($x_1+x_2+x_3 = 2$, $c=(2,3,5)$, $P=6$):

$$C = 24 - 16x_1 - 15x_2 - 13x_3 + 12(x_1 x_2 + x_1 x_3 + x_2 x_3)$$

- Translates to **triangle-coupled Ising**: $H_C = 11I + 2Z_1 + 1.5Z_2 + 0.5Z_3 + 3(Z_1 Z_2 + Z_1 Z_3 + Z_2 Z_3)$!
- Unique minimum $\vert 110\rangle$ achieves exact cost **$5.0$** (`Bar 1 + Bar 2`).

---

## Slide 10: Hardware Routing Reality — `SWAP` Depth on Coupled 10-Bar Trusses

- Every pair $(i, j)$ coupled inside a global penalty $\bigl(\sum x_i - k\bigr)^2$ adds $Z_i Z_j$ gates.
- On a linear/planar chip, routing $\binom{10}{2} = 45$ all-to-all pairs forces $\sim 45$ `SWAP`s ($\times 3$ CNOTs $= 225$ CNOTs/layer $\implies 675$ CNOTs at $p=3$)!
- With $\epsilon_2 = 0.5\%$, zero-error circuit survival drops to $(0.995)^{675} \approx \mathbf{3.4\%}$!

---

## Slide 11: QAOA Barren Angles vs. Classical Branch-and-Bound MILP

<!-- FLOW_VISUAL: QAOA Barren Angles vs Classical Branch and Bound | Duration: 9s | Conceptual visualization contrasting QAOA variational wave amplification across a combinatorial rugged cost landscape against classical branch-and-bound pruning tree searching catalog truss cross-sections -->

- **Classical MILP (`HiGHS` / `Gurobi`):** Enforces linear/linearized constraints natively, prunes search trees rigorously, and returns **certified optimality gaps** (often fast on sparse instances, though NP-hard; nonlinear truss constraints need linearization/MINLP)!
- **QAOA:** Variational heuristic without dual gap proofs—sensitive to penalty tuning, `SWAP` routing noise, and rugged $(\gamma, \beta)$ landscapes.

---

## Slide 12: Physics Integrity Check — Fair Benchmarking Standard

- Never claim exponential speedup for QAOA on sparse discrete structural sizing without matching against Branch-and-Bound MILP!
- Active research explores warm-started QAOA and high-connectivity neutral-atom arrays on non-convex dense spin-glass problems with weak linear relaxations.

---

## Slide 13: Project 3 Part C Lab, Quiz 11 & Live $(\gamma, \beta)$ Interference Explorer

- Inspect exact Qiskit $p = 1$ (`81.0%`) & $p = 2$ (`99.7%`) truss distributions vs. enumeration costs below, complete Quiz 11, and tune $(\gamma, \beta)$ live!
