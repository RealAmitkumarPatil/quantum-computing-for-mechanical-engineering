---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 3, Lesson 4: Quantum Random Walks & Diffusive Transport
### Classical Explicit Heat Conduction ($r \le 0.5$) vs. Ballistic Interference ($\sigma \propto t$)

- **Big Idea:** Unitary Hadamard quantum walks clear out the origin by destructive interference and build **twin ballistic wave peaks** spreading as $\sigma_{\text{QW}} \propto t^{1.0}$—versus diffusive spreading $\sigma_{\text{heat}} \propto t^{0.5}$—until $T_2$ decoherence collapses interference back to classical diffusion!
- **ME Bridge:** 1D explicit finite-difference heat conduction ($T_j^{k+1} = T_j^k + r(T_{j+1}^k - 2T_j^k + T_{j-1}^k)$) & dispersive group caustics.

---

## Slide 2: Pascal's Fair Coin Walk ($\sigma = \sqrt{t}$)
- Flipping a classical coin steps $\pm 1$ randomly, adding positive probabilities at shared sites ($0.25 + 0.25 = 0.50$ at $x=0$ for $t=2$).
- Central binomial peak keeps mass trapped near origin $x = 0$, spreading slowly with RMS width $\sigma = \sqrt{t}$!

---

## Slide 3: Continuum Bridge — 1D Explicit Finite-Difference Heat Diffusion
$$T_j^{k+1} = r T_{j-1}^k + (1 - 2r) T_j^k + r T_{j+1}^k, \qquad r \equiv \frac{\alpha\Delta t}{\Delta x^2} \le 0.5\text{ (CFL Limit)}$$
- At $r = 0.5$, center weight $1-2r = 0 \implies$ **exact classical fair-coin walk**!
- Aluminum rod check ($\Delta x = 2\text{ mm}, r = 0.2425, 200$ steps $= 2\text{ s}$): $\sigma_{\text{cells}} = \sqrt{2(0.2425)(200)} = 9.85$ cells $\implies \mathbf{19.70\text{ mm}}$ ($\sqrt{2\alpha t}$)!

---

## Slide 4: Discrete-Time Hadamard Walk Operator ($U_{\text{step}} = S_{\text{shift}}(I \otimes H)$)
- Attach a 2-state quantum coin ($\lvert 0\rangle =$ right, $\lvert 1\rangle =$ left) without measuring mid-flight:
  1. Toss coin coherently with $H = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$.
  2. Conditionally shift: $S_{\text{shift}}\lvert x, 0\rangle = \lvert x+1, 0\rangle$, $S_{\text{shift}}\lvert x, 1\rangle = \lvert x-1, 1\rangle$.

---

## Slide 5: Symmetric Coin Traces ($t = 1 \to 4$) & Real-Coin Drift Warning
- Start symmetric $\lvert 0\rangle \otimes \frac{\lvert 0\rangle + i\lvert 1\rangle}{\sqrt{2}}$:
  - $t=1$: $50\%$ at $\pm 1$. $\quad t=2$: $25\%, 50\%, 25\%$. $\quad t=3$: $12.5\%, 37.5\%, 37.5\%, 12.5\%$ (first identical-index collision!).
  - $t \ge 4$: Center empties cleanly while outer edges surge!
- **Real $\lvert 0\rangle$ Coin Trap:** $H\lvert 1\rangle$ minus sign cancels left-moving amplitude at $t=3$, skewing **$\mathbf{75\%}$** of total probability onto $+x > 0$!

---

## Slide 6: Fourier Dispersion & Exact Ballistic Caustic Speed ($\pm 1/\sqrt{2}$)

`<!-- FLOW_VISUAL: Classical Heat Diffusion vs Quantum Galton Walk | Duration: 8s | Conceptual visualization contrasting a classical bell-shaped thermal pulse spreading slowly as sqrt(t) against a coherent quantum Galton wave shooting twin ballistic interference peaks outward as t -->`

Diagonalizing shift translation $x\pm 1 \to e^{\mp i k}$ yields dispersion $\sin\omega_\pm(k) = \frac{1}{\sqrt{2}}\sin k$:
$$v_g(k) = \frac{d\omega}{dk} = \pm\frac{\cos k}{\sqrt{2 - \sin^2 k}} \implies \lvert v_g\rvert_{\max} = \mathbf{\frac{1}{\sqrt{2}} \approx 0.7071\text{ cells/step}}$$
- Stationary inflection ($k = 0$ and $\pm\pi$) heaps waves cleanly into **twin ballistic horns** ($\sigma_{\text{QW}} \approx 0.54\,t \propto t^{1.0}$)!

---

## Slide 7: Diffusion ($\sqrt{t}$) vs. Coherent Walk ($t$) at $t = 40$ & $400$ Steps
- **At $t = 40$ steps:** Heat ($r = 0.25$) reaches $\sigma \approx 4.47$ cells; Hadamard walk reaches $\mathbf{21.6}$ cells ($4.8\times$ wider!).
- **At $t = 400$ steps ($10\times$ steps):** Heat spreads $\sqrt{10}\times$ to $14.14$ cells; coherent walk jumps full $10\times$ to $\mathbf{216}$ cells ($>15\times$ wider!).

---

## Slide 8: Continuous-Time Quantum Walk ($e^{-iLt}$) vs. Graph Heat ($e^{-\alpha L t}$)
On a 2-node thermal bar ($L = \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$), starting heat/probability at Node 1:
- **Heat PDE ($\mathbf{T}(t) = e^{-\alpha L t}\mathbf{v}_0$):** Settles monotonically to irreversible equilibrium $[0.50,\; 0.50]^T$!
- **Quantum Walk ($\boldsymbol{\psi}(t) = e^{-i L t}\mathbf{v}_0$):** $P_1(t) = \cos^2(t)$, $P_2(t) = \sin^2(t)$ — **sloshes reversibly forever**, never equilibrating!

---

## Slide 9: Decoherence Collapsing Ballistic Horns Back to $\sqrt{t}$ Diffusion

`<!-- FLOW_VISUAL: Decoherence Collapsing Ballistic Walk to Diffusive Spreading | Duration: 9s | Conceptual visualization showing phase-scrambling noise erasing twin ballistic quantum walk horns and collapsing the spatial profile directly back into a smooth central Gaussian bell curve -->`

- Turning on $T_2$ phase jitter ($p_{\text{dec}} \in (0, 1]$) erases left/right phase cancellation.
- Twin outer ballistic horns sink directly back into a central bell curve, reverting exponent $t^{1.0} \to t^{0.5}$!

---

## Slide 10: Real Quantum Walk Targets — Spatial Search & Graph Algorithms
- Unitary interference cannot solve irreversible cooling faster than classical FD/FEM.
- Instead, coherent ballistic traversal powers **quadratic $O(\sqrt{N})$ spatial search** on well-connected graphs or higher-dimensional lattices ($d > 2$ discrete/Dirac, $d > 4$ continuous-time; Grover finds 1 of $N = 10^6$ unsorted items in $\sim \frac{\pi}{4}\sqrt{10^6} \approx 785$ queries), plus $\Theta(N^{2/3})$ element distinctness and exponential glued-trees oracle speedups!

---

## Slide 11: Physics Integrity Check — Parabolic Dissipation vs. Unitary Waves
- **Heat Conduction:** Entropy-increasing, norm-$T$ diffusion toward steady state.
- **Quantum Walk:** Unitary ($\sum\lvert\psi\rvert^2 = 1$), reversible, fragile to gate/phase depth without QEC!

---

## Slide 12: Common Pitfalls Summary
- **Speedup clarity:** $\sigma \propto t$ vs $\sqrt{t}$ gives a $\sqrt{t}$ width ratio—quadratic in variance $\sigma^2$ and time-to-distance ($L$ vs $L^2$), NOT exponential PDE speedup.
- **Coin initialization symmetry:** Real $\lvert 0\rangle$ drifts asymmetrically; symmetric $\frac{\lvert 0\rangle + i\lvert 1\rangle}{\sqrt{2}}$ balances $P(-x) = P(+x)$.
- **Mid-flight peeking:** Measuring coin paths mid-walk collapses $\sigma_{\text{QW}}$ back into a classical walk!

---

## Slide 13: Interactive Walk Lab, Project 2 & Modules 4–5 Ahead
- **Live Lab & Project (`web/lesson_08.html` & `project_02`):** Adjust $t$ steps and decoherence $p_{\text{dec}}$ live on our Hadamard vs. Heat `<canvas>`, run Project 2 Qiskit circuits, and finish Quiz 8!
- **Next Up:** Continue into **Module 4 (`lesson_algo_01.html`)** for core algorithms (Grover, QFT/QPE, Shor, BB84), then **Module 5 (`lesson_sci_01.html`, `lesson_09.html`–`lesson_12.html`)** — Scientific Computing & ME Algorithms: Trotter–Suzuki, HHL ($Ku = f$), QSVT, VQE, QAOA Truss Optimization & Quantum LBM CFD!
