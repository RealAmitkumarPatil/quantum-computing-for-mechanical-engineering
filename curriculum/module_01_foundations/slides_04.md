---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 1, Lesson 4: Measurement, Shot Statistics & No-Cloning
### Projective Collapse, BB84 Disturbance, $1/\sqrt{N}$ Shot Budgets & Unitary Copy Limits

- **Big Idea:** Unlike macroscopic strain gauges, single-qubit readout **collapses** states onto an eigenvector ($P_m^2 = P_m$), incompatible mid-circuit checks scramble outcomes, probabilities cost $O(1/\epsilon^2)$ repeated shots, and **No-Cloning** forbids copying unknown superpositions!
- **ME Bridge:** Multi-axis sensor cross-talk calibration ($M^{-1}\mathbf{p}_{\text{meas}}$), Monte Carlo confidence intervals, and directional vector shadows.

---

## Slide 2: Classical Shadows vs. Quantum Collapse

- Classical directional shadow $P_{\text{East}} = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ yields length $3/5$, and a camera reads $3/5$ and $4/5$ passively without altering $\mathbf{v}$.
- Quantum detector snaps $\lvert\psi\rangle = \frac{3}{5}\lvert 0\rangle + \frac{4i}{5}\lvert 1\rangle$ onto one wall AND re-normalizes:
  $$P_0 = \lvert 0\rangle\langle 0\rvert = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}, \qquad P(0) = \frac{9}{25} = 36\% \implies \lvert\psi'\rangle = \frac{P_0\lvert\psi\rangle}{\sqrt{P(0)}} = \lvert 0\rangle$$
- **Four Projector Laws:** $P_m^\dagger = P_m$, $P_m^2 = P_m$ (repeatability!), $P_m P_k = 0$ ($m\neq k$), $\sum_m P_m = I$.

---

## Slide 3: General Measurement Postulate & Degenerate Subspaces

For any observable $\hat{A} = \sum_m a_m P_m$ (including rank-$g_m$ degenerate subspaces $P_m = \sum_k \lvert a_m, k\rangle\langle a_m, k\rvert$):
1. Meter outputs strictly eigenvalues $a_m \in \mathbb{R}$.
2. Born probability: $P(a_m) = \langle\psi\rvert P_m\lvert\psi\rangle$.
3. Post-measurement update: $\lvert\psi'\rangle = \frac{P_m\lvert\psi\rangle}{\sqrt{P(a_m)}}$.
- **Error-Correction Preview:** Measuring 2-qubit parity $Z\otimes Z = +1$ ($P_{\text{even}} = \lvert 00\rangle\langle 00\rvert + \lvert 11\rangle\langle 11\rvert$) collapses noise WITHOUT destroying superpositions between $\lvert 00\rangle$ and $\lvert 11\rangle$!

---

## Slide 4: Worked Disturbance — $Z \to Z$ vs. $Z \to X \to Z$

`<!-- FLOW_VISUAL: Measurement Collapse and Disturbance | Duration: 8s | Conceptual visualization contrasting repeatable Z -> Z measurements preserving |0> against an inserted diagonal X filter collapsing the state to |+>/|-> and scrambling the final Z probability to 50/50 -->`

Prepare pure $\lvert 0\rangle$:
- **Compatible ($Z \to Z$):** First $Z$ returns $0$ ($100\%$); second $Z$ repeats $0$ ($100\%$, $P(1) = \mathbf{0\%}$).
- **Incompatible ($Z \to X \to Z$):** Write $\lvert 0\rangle = \frac{1}{\sqrt{2}}(\lvert +\rangle + \lvert -\rangle)$. Middle $X$ check snaps to $\lvert +\rangle$ ($50\%$) or $\lvert -\rangle$ ($50\%$). Final $Z$ then yields:
  $$P_{\text{final}}(1) = (0.5)(0.5) + (0.5)(0.5) = \mathbf{50\%}$$
  Checking $X$ mid-flight permanently erased prior certainty of $Z$!

---

## Slide 5: Worked Application — Catching BB84 Eavesdroppers

- Alice sends bits randomly in $Z$ or $X$ basis; Bob measures randomly in $Z$ or $X$ and keeps matched-basis bits.
- Eve intercepts, guesses Bob's basis ($50\%$ right $\to 0\%$ error; $50\%$ wrong $\to Z\to X\to Z \implies 50\%$ flip!):
  $$P_{\text{error/bit}} = (0.5)(0\%) + (0.5)(50\%) = \mathbf{25\%}$$
- Across just $12$ check bits, Eve's escape probability drops to $(0.75)^{12} = \mathbf{3.17\%}$ ($>96.8\%$ catch rate!).

---

## Slide 6: Binomial Shot Noise ($\sigma_{\hat{p}} = \sqrt{p(1-p)/N}$)

Every single shot yields 1 binary bit ($0$ or $1$), so $\hat{p} = k/N$ obeys coin-flip statistics:

$$\sigma_{\hat{p}} = \sqrt{\frac{p(1 - p)}{N}} \le \frac{0.50}{\sqrt{N}}, \qquad N_{95\%} \ge \left\lceil\frac{(1.96)^2\,p(1-p)}{\epsilon^2}\right\rceil$$

- **Worked Budget ($p = 0.64 \implies \sqrt{p(1-p)} = 0.48$):**
  - $N = 100 \implies \pm 4.8\%$ &nbsp;|&nbsp; $N = 10{,}000 \implies \pm 0.48\%$
  - Target $1\sigma = 0.001 \implies N = (480)^2 = \mathbf{230{,}400\text{ shots}}$!
  - Cutting statistical error by $10\times$ ALWAYS costs **$100\times$ more shots**!

---

## Slide 7: Worked NISQ Calibration — Readout Confusion Matrix $M^{-1}$

Hardware microwave discriminators misread $0 \leftrightarrow 1$ with calibration matrix $M$:

$$M = \begin{bmatrix} 0.98 & 0.05 \\ 0.02 & 0.95 \end{bmatrix}, \qquad \det(M) = 0.9300, \qquad M^{-1} = \frac{1}{0.93}\begin{bmatrix} 0.95 & -0.05 \\ -0.02 & 0.98 \end{bmatrix}$$

- Observed raw counts $\mathbf{p}_{\text{meas}} = [0.391,\; 0.609]^T$ invert cleanly via sensor-style decoupling:
  $$\hat{\mathbf{p}}_{\text{true}} = M^{-1}\mathbf{p}_{\text{meas}} = \mathbf{[0.3667,\; 0.6333]^T}$$

---

## Slide 8: Proof A — Why CNOT Linearity Fails to Clone

`<!-- FLOW_VISUAL: Why Linear Quantum Gates Cannot Clone Superpositions | Duration: 9s | Conceptual visualization showing a CNOT fan-out copier succeeding on discrete |0> and |1> basis bits, yet outputting linked Bell pairs |00> + |11> instead of two independent clones |+>|+> on a superposition input -->`

1. Basis copy requirements: $U(\lvert 00\rangle) = \lvert 00\rangle$, $U(\lvert 10\rangle) = \lvert 11\rangle$.
2. What **linearity** guarantees on $\lvert +\rangle\lvert 0\rangle$:
   $$U(\lvert +\rangle\lvert 0\rangle) = \frac{1}{\sqrt{2}}\bigl(U\lvert 00\rangle + U\lvert 10\rangle\bigr) = \frac{1}{\sqrt{2}}\bigl(\lvert 00\rangle + \lvert 11\rangle\bigr)$$
3. What true clones $\lvert +\rangle\lvert +\rangle$ require: $\frac{1}{2}(\lvert 00\rangle + \lvert 01\rangle + \lvert 10\rangle + \lvert 11\rangle)$!  
   **Linearity outputs an entangled Bell pair instead of independent clones!**

---

## Slide 9: Proof B — General Wootters–Zurek Inner-Product Proof

Suppose ANY fixed unitary $U$ clones two arbitrary states: $U(\lvert\psi\rangle\lvert 0\rangle) = \lvert\psi\rangle\lvert\psi\rangle$ and $U(\lvert\phi\rangle\lvert 0\rangle) = \lvert\phi\rangle\lvert\phi\rangle$.
- Because unitary $U$ preserves inner products ($\langle u\vert U^\dagger U\vert v\rangle = \langle u\vert v\rangle$):
  $$\langle\psi\vert\phi\rangle\underbrace{\langle 0\vert 0\rangle}_{1} = (\langle\psi\vert\phi\rangle)^2 \implies x = x^2 \implies \langle\psi\vert\phi\rangle \in \{0, 1\}$$
- **Strict Verdict:** Only identical ($\langle\psi\vert\phi\rangle = 1$) or orthogonal ($\langle\psi\vert\phi\rangle = 0$) states can be cloned cleanly—never general superpositions like $\lvert 0\rangle$ & $\lvert +\rangle$ ($1/\sqrt{2}$)!

---

## Slide 10: Physics Integrity — Classical CAD Arrays vs. Quantum Output Limits

- **No State Fan-Out:** Cannot duplicate an unknown quantum state $\lvert\psi\rangle$ in memory—must re-prepare and re-run $N$ times.
- **Readout Bottleneck:** Recovering $M$ output amplitudes directly from a $2^n$ state vector wipes out exponential speedups!
- **Smart ME Algorithm Design (Module 5):** Target compact global scalars ($\Pi$, $\kappa$-bounded inner products, or discrete truss bitstrings), never full-field displacement dumps!

---

## Slide 11: Pitfalls & Cheat Sheet Recap

- **Projectors:** $P_m^\dagger = P_m,\; P_m^2 = P_m,\; \sum_m P_m = I \implies \lvert\psi'\rangle = P_m\lvert\psi\rangle/\sqrt{P(a_m)}$.
- **Non-Commuting Checks:** $Z \to X \to Z$ turns $0\%$ error into $50\%$ (BB84 catches Eve at $25\%$ per bit).
- **Shot Noise & Mitigation:** $\sigma_{\hat{p}} = \sqrt{p(1-p)/N}$ ($10\times$ tighter = $100\times$ shots); $\hat{\mathbf{p}}_{\text{true}} = M^{-1}\mathbf{p}_{\text{meas}}$.
- **No-Cloning:** $\langle\psi\vert\phi\rangle = (\langle\psi\vert\phi\rangle)^2 \implies$ only orthogonal basis bits copy!

---

## Slide 12: Next — Live Collapse/Shot Lab & Module 2 Quantum Mechanics Core

- Launch `web/lesson_04.html` (`Exact Qiskit Verification & Lab`) to watch live $Z \to X \to Z$ collapse streams and Monte Carlo binomial convergence inside $95\%$ CI envelopes!
- Test yourself on all 4 collapsible practice problems + Quiz 4!
- **Module 1 Complete:** Step forward into **Module 2: Quantum Mechanics Core** (`web/lesson_qm_01.html` — Wave–Particle Duality & Double-Slit Interference)!
