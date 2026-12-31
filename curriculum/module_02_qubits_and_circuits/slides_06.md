---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 3, Lesson 2: Tensor Products, Entanglement & Teleportation
### From $2^n$ Scaling & Bell States to CHSH Nonlocality ($2\sqrt{2}$)

- **Big Idea:** Combining $n$ qubits **multiplies** state dimension to $2^n$, creating non-factorizable **entangled Bell states** whose correlations break classical hidden-variable bounds ($\lvert S\rvert = 2\sqrt{2} > 2$) while strictly prohibiting faster-than-light signaling!
- **ME Bridge:** Rank-1 mode outer products ($ad - bc = 0$), singular value Schmidt decomposition ($s_1, s_2$), and linear FEA scaling ($N$) vs. exponential $2^n$.

---

## Slide 2: Kronecker Tensor Products ($\otimes$) for States & $4\times 4$ Gates
$$\lvert a\rangle \otimes \lvert b\rangle = \begin{bmatrix} a_0 b_0 \\ a_0 b_1 \\ a_1 b_0 \\ a_1 b_1 \end{bmatrix}, \qquad (A \otimes B)(\lvert a\rangle\otimes\lvert b\rangle) = (A\lvert a\rangle)\otimes(B\lvert b\rangle)$$
- **Worked $\lvert 1\rangle \otimes \lvert +\rangle$:** $\frac{1}{\sqrt{2}}[0,\; 0,\; 1,\; 1]^T = \frac{1}{\sqrt{2}}(\lvert 10\rangle + \lvert 11\rangle)$.
- Parallel gate $(H \otimes Z)\lvert 01\rangle = (H\lvert 0\rangle)\otimes(Z\lvert 1\rangle) = -\lvert +\rangle\lvert 1\rangle$.

---

## Slide 3: Additive FEA Scaling ($N$) vs. Exponential Hilbert Space ($2^n$)

`<!-- FLOW_VISUAL: Tensor Product Exponential 2^n State Growth | Duration: 8s | Conceptual visualization contrasting additive stacking of FEA nodal degrees of freedom (10 blocks = 10 slots) against multiplicative tensor doubling (2, 4, 8, ... 2^n slots) -->`

- **Classical FEA mesh:** $1{,}000$ nodes $= 2{,}000$ numbers (linear $O(N)$ storage).
- **Quantum $n$-qubit register:** $10$ qubits $\to 1{,}024$; $30$ qubits $\to \sim 17.2\text{ GB}$; $50$ qubits $\to \sim \mathbf{18\text{ PB}}$!
- Unentangled $50$-qubit product states still need only $100$ amplitudes—**entanglement across $2^n$ slots defeats classical compression!**

---

## Slide 4: Two-Qubit Conditional Gates (`CNOT`, `CZ`, `SWAP`)
- **CNOT ($\text{CX}_{A\to B}$):** Flips target $B$ iff control $A = 1$ ($\text{CNOT}^2 = I$).
- **Controlled-$Z$ ($\text{CZ} = \text{diag}(1,1,1,-1)$):** Symmetric $\lvert 11\rangle \to -\lvert 11\rangle$; equals $(I\otimes H)\,\text{CNOT}\,(I\otimes H)$!
- **SWAP ($\lvert ab\rangle \to \lvert ba\rangle$):** Costs $3$ native CNOTs on linear hardware grids.

---

## Slide 5: Building All Four Orthonormal Bell States ($\lvert\Phi^\pm\rangle, \lvert\Psi^\pm\rangle$)
1. **$(H \otimes I)\lvert 00\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 10\rangle)$**
2. **Apply $\text{CNOT}_{1\to 2}$:** $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 11\rangle) = \frac{1}{\sqrt{2}}[1, 0, 0, 1]^T$.
- Feeding $\lvert 10\rangle, \lvert 01\rangle, \lvert 11\rangle$ constructs $\lvert\Phi^-\rangle$, $\lvert\Psi^+\rangle$, and singlet $\lvert\Psi^-\rangle = \frac{1}{\sqrt{2}}(\lvert 01\rangle - \lvert 10\rangle)$!
- Note $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert ++\rangle + \lvert --\rangle)$ correlates **$100\%$** in *both* $Z$ and $X$ bases (and anti-correlates in $Y$); classical sealed envelopes can match those aligned axes, so genuine nonclassicality requires rotated angles (CHSH, Slide 8).

---

## Slide 6: Testing Entanglement — $ad - bc \neq 0$ & Schmidt Decomposition
Given $\lvert\psi\rangle = a\lvert 00\rangle + b\lvert 01\rangle + c\lvert 10\rangle + d\lvert 11\rangle$, reshape into $2\times 2$ matrix $C_\psi = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$:
- **Separable iff rank 1:** $\det(C_\psi) = ad - bc = \mathbf{0}$ (Concurrence $\mathcal{C} = 2\lvert ad - bc\rvert = 0$).
- **Bell pair $\lvert\Phi^+\rangle$:** $ad - bc = \frac{1}{2} \neq 0 \implies \mathcal{C} = \mathbf{1.0}$, Schmidt weights $\lambda_1 = \lambda_2 = \frac{1}{2}$, Entropy $S = \mathbf{1.0\text{ ebit}}$!

---

## Slide 7: No Faster-Than-Light (FTL) Signaling Proof

`<!-- FLOW_VISUAL: Bell State Entanglement and Instant Correlation Without FTL | Duration: 9s | Conceptual visualization showing two entangled particles sharing instant 00/11 correlation when detectors align while each local observer still sees an uncontrollable 50/50 random stream -->`

- Measure Bob ($B$) locally on $\lvert\Phi^+\rangle$ BEFORE Alice calls:
  $$P_B(0) = P(00) + P(10) = 50\%, \qquad P_B(1) = P(01) + P(11) = 50\%$$
- Regardless of what basis Alice measures far away, Bob's marginal statistics stay **$50/50$ random noise**—zero FTL message transfer!

---

## Slide 8: Bell's Theorem & Exact CHSH Inequality ($\lvert S\rvert \le 2$ vs. $2\sqrt{2}$)
- **Any Classical Hidden Variable Model ($A_i, B_j \in \{+1,-1\}$):**
  $$A_0(B_0 + B_1) + A_1(B_0 - B_1) \in \{+2, -2\} \implies \lvert S_{\text{class}}\rvert \le \mathbf{2}$$
- **Quantum Mechanics ($\lvert\Phi^+\rangle$ at $A_0=Z, A_1=X, B_0=\frac{Z+X}{\sqrt{2}}, B_1=\frac{Z-X}{\sqrt{2}}$):**
  $$S_{\text{QM}} = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - \left(-\frac{1}{\sqrt{2}}\right) = \mathbf{2\sqrt{2} \approx 2.8284 > 2}$$
- For Werner states $\rho_W(v) = v\lvert\Psi^-\rangle\langle\Psi^-\rvert + (1-v)I/4$, CHSH is violated iff $v > 1/\sqrt{2} \approx 70.71\%$ (Horodecki); the state is entangled for all $v > 1/3$ (PPT), with projective LHV models known up to $v \approx 0.6829$ (Werner 1989 gave $v \le 1/2$) and non-CHSH violations down to $v > 0.7056$.

---

## Slide 9: Quantum Teleportation Circuit Line-by-Line (Preserving Causality)
1. Start with $\lvert\psi\rangle_A \otimes \lvert\Phi^+\rangle_{BC}$, apply $\text{CNOT}_{A\to B}$ and $H_A$:
   $$\frac{1}{2}\Bigl[\lvert 00\rangle_{AB}(\alpha\lvert 0\rangle + \beta\lvert 1\rangle)_C + \lvert 01\rangle_{AB}(\alpha\lvert 1\rangle + \beta\lvert 0\rangle)_C + \lvert 10\rangle_{AB}(\alpha\lvert 0\rangle - \beta\lvert 1\rangle)_C + \lvert 11\rangle_{AB}(\alpha\lvert 1\rangle - \beta\lvert 0\rangle)_C\Bigr]$$
2. Alice measures $(m_1, m_2)$ (destroying original $\lvert\psi\rangle_A$, respecting **No-Cloning**!) and phones 2 classical bits $\to$ Bob applies $Z^{m_1} X^{m_2}$ to recover exact $\lvert\psi\rangle_C$!

---

## Slide 10: Superdense Coding Dual ($1$ Qubit $\to 2$ Classical Bits)
- Starting from shared $\lvert\Phi^+\rangle$, Alice runs ONLY local single-qubit gates $\{I, X, Z, ZX\}$ on wire $A$ to transform into $\{\lvert\Phi^+\rangle, \lvert\Psi^+\rangle, \lvert\Phi^-\rangle, \lvert\Psi^-\rangle\}$.
- Shipping that **1 physical qubit** to Bob lets un-Bell $\text{CNOT}\cdot(H\otimes I)$ decode all **4 classical messages (`00, 01, 10, 11`)** at $100\%$ fidelity!

---

## Slide 11: Physics Integrity Check — Hardware Entanglement Cost
- Separable states suffer only $\sim 0.1\%$ 1-qubit error; building entanglement via CNOT/CZ incurs **$\sim 0.5\text{–}1.0\%$ two-qubit infidelity** ($\sim 10\times$ larger!).
- Joint correlations cannot bypass measurement shot noise or No-Cloning limits on large classical vectors.

---

## Slide 12: Common Pitfalls Check
- **4-term trap:** $\frac{1}{2}(\lvert 00\rangle+\lvert 01\rangle+\lvert 10\rangle+\lvert 11\rangle)$ has $ad - bc = 0$ ($\lvert +\rangle\otimes\lvert +\rangle$, zero entanglement!).
- **FTL correlation myth:** Instant joint outcome matching is only visible *after* classical logs meet subluminally.
- **No-cloning teleportation:** Teleportation moves (destroying Alice's copy), never clones!

---

## Slide 13: Interactive Bell Lab & Bridge to Lesson 3.3 (Noise & QEC)
- **Live CHSH Lab (`web/lesson_06.html`):** Sweep Bell analyzer angles $\Delta\theta$ live across the classical $\lvert S\rvert \le 2$ vs. quantum $2\sqrt{2}$ violation peak!
- **Next Lesson (`lesson_07.html`):** Track how open cryostat noise ($T_1, T_2$) shrinks entangled states into mixed density matrices $\rho$, and how 3-qubit syndromes fight errors!
