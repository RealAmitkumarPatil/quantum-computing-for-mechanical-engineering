# Module 3, Lesson 3: Density Matrices, $T_1/T_2$ Decoherence Channels & Fault-Tolerant Overhead

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 3 — Qubits, Gates & Circuits (Bloch Geometry, Entanglement, Noise & Quantum Walks)  
**Estimated Reading & Problem Time:** 65–80 minutes  
**Paired Interactive Lab:** `web/lesson_07.html` (`Interactive T₁/T₂ & 3-Qubit Syndrome Lab + Exact Qiskit Verification`)

> **Pedagogy Anchor:** Transitions from clean isolated pure-state kets into **open quantum systems**—introducing density matrices $\rho$, **partial trace** reductions of entangled pairs, exact **Kraus operator** equations for $T_1$ energy relaxation and $T_2$ pure dephasing ($T_2 \le 2T_1$), exponential **NISQ circuit-depth decay**, and why fault-tolerant **3-qubit & Surface Code QEC** demand massive physical-to-logical qubit overhead ($10^3\text{--}10^4\times$).

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Build pure and mixed **density matrices** $\rho = \sum_k p_k\lvert\psi_k\rangle\langle\psi_k\rvert$, compute **purity** $\text{Tr}(\rho^2) \in [1/2, 1]$ and Bloch radius $r \le 1$, and distinguish classical ensembles from quantum superpositions.
2. Compute reduced single-qubit states via the **partial trace** ($\rho_A = \text{Tr}_B(\rho_{AB})$), proving why each member of a pure Bell pair sits at $\rho_A = \frac{1}{2}I$ ($r = 0$).
3. Model open environmental coupling using trace-preserving **Kraus operators** ($\sum_k K_k^\dagger K_k = I$) for **$T_1$ Amplitude Damping** (viscous energy decay $\lvert 1\rangle \to \lvert 0\rangle$) and **$T_2$ Phase Damping** (oscillator phase jitter).
4. Quantify **NISQ circuit survival fidelity** $F_{\text{circ}} \approx (1 - \epsilon_2)^{N_{\text{2Q}}}$ vs. gate depth $N_{\text{2Q}}$ and explain why real engineering meshes still rely on classical finite-element solvers.
5. Execute 3-qubit **bit-flip stabilizer parity checks** ($Z_1 Z_2, Z_2 Z_3$) and state honest **Surface Code** physical-to-logical qubit overhead numbers.

---

## 0. Warm-Up: Pure Bloch Vectors vs. Statistical Density Matrices ($\rho$)

A closed, isolated pure qubit sits cleanly on the Bloch surface ($r = \sqrt{x^2+y^2+z^2} = 1$). Real cryogenic hardware, however, couples unintentionally to fluctuating two-level defects, stray thermal microwave photons, and pulse calibration jitter. Every experimental run may suffer a slightly different random phase kick or energy slip, forming a classical probability ensemble $\{p_k,\; \lvert\psi_k\rangle\}$ ($\sum_k p_k = 1$).

Why can't we add kets $\sum_k \sqrt{p_k}\lvert\psi_k\rangle$? Because **incoherent statistical noise loses relative quantum phase**! Instead, represent the state with a $2\times 2$ Hermitian, positive semi-definite **density matrix** $\rho$:

$$\rho = \sum_k p_k\,\lvert\psi_k\rangle\langle\psi_k\rvert = \begin{bmatrix} \rho_{00} & \rho_{01} \\ \rho_{10} & \rho_{11} \end{bmatrix}$$

Think of $\lvert\psi_k\rangle\langle\psi_k\rvert$ as an outer product (column vector $\times$ conjugate-transpose row vector): for $\lvert +\rangle = \frac{1}{\sqrt{2}}[1, 1]^T$, multiplying $\frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix} \cdot \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \end{bmatrix}$ yields the $2\times 2$ matrix $\begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{bmatrix}$. Check all three essential algebraic properties of $\rho$:
1. **Unit Trace ($\text{Tr}(\rho) = \rho_{00} + \rho_{11} = 1$):** Diagonal entries hold classical excited/ground probabilities $P(0)$ and $P(1)$ summing to $100\%$.
2. **Off-Diagonal Coherences ($\rho_{01} = \rho_{10}^*$):** Hold delicate phase correlations across $\lvert 0\rangle$ and $\lvert 1\rangle$—as thermal jitter randomizes phase, $\lvert\rho_{01}\rvert \to 0$ cleanly!
3. **General Born Rule & Expectation Value:** For ANY measurement projector $P_m$ or observable $\hat{A}$:
   $$P(m) = \text{Tr}(P_m\rho), \qquad \langle\hat{A}\rangle = \text{Tr}(\hat{A}\rho)$$

### 0.1 Purity $\text{Tr}(\rho^2)$ & The Mixed Bloch Ball ($r \le 1$)

Every $2\times 2$ density matrix expands identically in Pauli coordinates $\mathbf{r} = (x, y, z) = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$:

$$\rho = \frac{1}{2}\bigl(I + x X + y Y + z Z\bigr) = \frac{1}{2}\begin{bmatrix} 1 + z & x - iy \\ x + iy & 1 - z \end{bmatrix}$$

Square $\rho$ and take its trace ($\text{Tr}(X^2)=\text{Tr}(Y^2)=\text{Tr}(Z^2)=\text{Tr}(I)=2$, while Pauli cross-products trace to $0$!):

$$\text{Tr}(\rho^2) = \frac{1}{2}\bigl(1 + x^2 + y^2 + z^2\bigr) = \frac{1 + r^2}{2} \in \left[\frac{1}{2},\; 1\right]$$

Pure states ($r = 1$) satisfy $\rho^2 = \rho$ and $\text{Tr}(\rho^2) = \mathbf{1.00}$; maximally scrambled states shrink straight to the dead center $r = 0$, hitting minimum purity $\text{Tr}(\rho^2) = \mathbf{0.50}$ ($\frac{1}{d}$ for dimension $d = 2$)!

> **Worked Example 0 — Distinguishing Pure $\lvert +\rangle$ from Scrambled $50/50$ Noise ($\rho_{\text{mix}}$):**
> Both $\rho_+ = \lvert +\rangle\langle +\rvert$ and incoherent $\rho_{\text{mix}} = \frac{1}{2}\lvert 0\rangle\langle 0\rvert + \frac{1}{2}\lvert 1\rangle\langle 1\rvert$ yield identical $Z$ statistics ($50\%$ $0$, $50\%$ $1$):
> 1. **Pure superposition $\lvert +\rangle = \frac{1}{\sqrt{2}}[1, 1]^T$:**
>    $$\rho_+ = \begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{bmatrix} \implies \rho_+^2 = \begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{bmatrix}, \quad \text{Tr}(\rho_+^2) = 0.5 + 0.5 = \mathbf{1.00}$$
>    Measurement along $X$ gives $\langle X\rangle = \text{Tr}(\rho_+ X) = 0.5 + 0.5 = \mathbf{+1.00}$ ($100\%$ $\lvert +\rangle$).
> 2. **Maximally mixed $50/50$ coin $\rho_{\text{mix}}$:**
>    $$\rho_{\text{mix}} = \begin{bmatrix} 0.5 & 0 \\ 0 & 0.5 \end{bmatrix} \implies \rho_{\text{mix}}^2 = \begin{bmatrix} 0.25 & 0 \\ 0 & 0.25 \end{bmatrix}, \quad \text{Tr}(\rho_{\text{mix}}^2) = 0.25 + 0.25 = \mathbf{0.50}$$
>    Wait: what if we prepare $50\%$ $\lvert +\rangle$ and $50\%$ $\lvert -\rangle$ instead? Multiply out: $\frac{1}{2}\begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5\end{bmatrix} + \frac{1}{2}\begin{bmatrix} 0.5 & -0.5 \\ -0.5 & 0.5\end{bmatrix} = \begin{bmatrix} 0.5 & 0 \\ 0 & 0.5\end{bmatrix} = \mathbf{\rho_{\text{mix}}}$! **Distinct ensembles generating identical $\rho$ are fundamentally indistinguishable by ANY physics measurement!**

---

## 1. Partial Trace ($\rho_A = \text{Tr}_B(\rho_{AB})$): Why Entanglement Creates Local Noise

Now fulfill our Lesson 3.1 promise rigorously! Take a **100% pure** 2-qubit Bell pair $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 11\rangle)$, whose $4\times 4$ joint density matrix is $\rho_{AB} = \lvert\Phi^+\rangle\langle\Phi^+\rvert = \frac{1}{2}\bigl(\lvert 00\rangle\langle 00\rvert + \lvert 00\rangle\langle 11\rvert + \lvert 11\rangle\langle 00\rvert + \lvert 11\rangle\langle 11\rvert\bigr)$.

What effective $2\times 2$ state describes **Alice's qubit $A$ alone** when Bob's qubit $B$ goes unobserved? Perform the **Partial Trace over $B$** ($\text{Tr}_B(\lvert i\rangle_A\langle j\rvert_A \otimes \lvert k\rangle_B\langle l\rvert_B) \equiv \lvert i\rangle_A\langle j\rvert_A \cdot \langle l\vert k\rangle_B$, keeping ONLY terms where Bob's indices match $k = l$!):

$$\rho_A = \text{Tr}_B(\rho_{AB}) = \frac{1}{2}\Bigl(\lvert 0\rangle\langle 0\rvert\underbrace{\langle 0\vert 0\rangle}_{1} + \lvert 0\rangle\langle 1\rvert\underbrace{\langle 1\vert 0\rangle}_{0} + \lvert 1\rangle\langle 0\rvert\underbrace{\langle 0\vert 1\rangle}_{0} + \lvert 1\rangle\langle 1\rvert\underbrace{\langle 1\vert 1\rangle}_{1}\Bigr) = \begin{bmatrix} 0.5 & 0 \\ 0 & 0.5 \end{bmatrix} = \mathbf{\frac{1}{2} I}$$

Look at that profound connection between entanglement and decoherence: **environment noise IS entanglement between your qubit and millions of untracked phonons/photons in the cryostat!** Once your qubit correlates orthogonally with an unobserved environment ($\lvert 0\rangle_Q\lvert E_0\rangle + \lvert 1\rangle_Q\lvert E_1\rangle$), tracing out the unobserved environment kills off-diagonal coherence identically!

---

## 2. Physical Decoherence Channels ($T_1$, $T_2$) & Exact Kraus Operators

Closed isolated Schrödinger dynamics transforms density matrices unitarily ($\rho \mapsto U\rho U^\dagger$). Real open quantum channels transform $\rho$ via a trace-preserving **Kraus Operator Sum Representation**:

$$\mathcal{E}(\rho) = \sum_{k} K_k\,\rho\,K_k^\dagger, \qquad \sum_{k} K_k^\dagger K_k = I \quad (\text{guarantees }\text{Tr}\,\mathcal{E}(\rho) = 1!)$$

Two physical channels dominate every experimental quantum processor datasheet:

| Channel | Physical Mechanism | Kraus Operators ($\gamma_1 = 1 - e^{-t/T_1}$, $p_\phi = 1 - e^{-t/T_\phi}$) | Matrix Effect & ME Analogy |
| :--- | :--- | :--- | :--- |
| **$T_1$ Amplitude Damping** (Energy Relaxation) | Excited state $\lvert 1\rangle$ relaxes irreversibly downward to $\lvert 0\rangle$ emitting a microwave photon | $K_0 = \begin{bmatrix} 1 & 0 \\ 0 & \sqrt{1 - \gamma_1} \end{bmatrix}$, $\quad K_1 = \begin{bmatrix} 0 & \sqrt{\gamma_1} \\ 0 & 0 \end{bmatrix}$ | $\rho_{11}(t) = \rho_{11}(0)e^{-t/T_1}$ decays toward ground pole; off-diagonals decay as $e^{-t/(2T_1)}$! **Twin:** Viscous damping $\zeta$ draining oscillation into heat. |
| **$T_\phi$ Pure Dephasing** (Phase Damping) | Stray flux/charge noise jitters qubit energy gap $\omega_{01}(t)$, scrambling phase $\phi$ | $E_0 = \sqrt{1 - \frac{p_\phi}{2}}\,I$, $\quad E_1 = \sqrt{\frac{p_\phi}{2}}\,Z$ ($e^{-t/T_\phi} \equiv 1 - p_\phi$) | Diagonals unchanged ($\rho_{11}$ constant!); off-diagonals shrink cleanly by $e^{-t/T_\phi}$! **Twin:** Natural frequency drift de-syncing twin resonators. |

Combine both physical mechanisms together to extract total measurable **Transverse Coherence Time $T_2$**:

$$\rho(t) = \begin{bmatrix} 1 - \rho_{11}(0)e^{-t/T_1} & \rho_{01}(0)\, e^{-t/(2T_1)}\, e^{-t/T_\phi} \\ \rho_{10}(0)\, e^{-t/(2T_1)}\, e^{-t/T_\phi} & \rho_{11}(0)e^{-t/T_1} \end{bmatrix} \implies \boxed{\frac{1}{T_2} = \frac{1}{2 T_1} + \frac{1}{T_\phi} \implies T_2 \le 2 T_1}$$

Verify trace conservation on $T_1$ Kraus matrices explicitly!
$$K_0^\dagger K_0 + K_1^\dagger K_1 = \begin{bmatrix} 1 & 0 \\ 0 & 1-\gamma_1 \end{bmatrix} + \begin{bmatrix} 0 & 0 \\ 0 & \gamma_1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = \mathbf{I}\;\checkmark$$
And notice that even with zero magnetic flux noise ($T_\phi \to \infty$), amplitude damping *still* halves coherence rate at $\frac{1}{2T_1}$ (giving ultimate speed ceiling $T_2 \le 2T_1$)! Why $2T_1$ instead of $T_1$? Because amplitude probability decays as $e^{-t/T_1}$ while wavefunction *amplitude* $\sqrt{1-\gamma_1} = e^{-t/(2T_1)}$ decays at half that exponent!

> **Worked Example 1 — Pure Dephasing ($\lambda = 0.40$) & Combined $T_1 = 80\,\mu\text{s}$, $T_2 = 60\,\mu\text{s}$ Check:**
> 1. **Pure dephasing on $\lvert +\rangle$ ($T_1 \to \infty$, $\lambda = e^{-t/T_2} = 0.40$):**
>    $$\rho(t) = \begin{bmatrix} 0.5 & 0.2 \\ 0.2 & 0.5 \end{bmatrix}$$
>    Compute **purity** directly: $\text{Tr}(\rho^2) = (0.5^2 + 0.2^2) + (0.2^2 + 0.5^2) = 0.29 + 0.29 = \mathbf{0.58}$ (Bloch radius $r = \mathbf{0.40}$!).
>    Compute **$X$-basis probability**: $\langle X\rangle = \rho_{01} + \rho_{10} = 0.2 + 0.2 = \mathbf{0.40} \implies P(X=+) = \frac{1+0.40}{2} = \mathbf{70\%}$, $P(X=-) = \mathbf{30\%}$.
> 2. **Extracting pure dephasing time $T_\phi$ on a real transmon chip ($T_1 = 80\,\mu\text{s}$, $T_2 = 60\,\mu\text{s}$):**
>    $$\frac{1}{T_\phi} = \frac{1}{T_2} - \frac{1}{2 T_1} = \frac{1}{60} - \frac{1}{160} = \frac{8 - 3}{480} = \frac{5}{480}\,\mu\text{s}^{-1} \implies T_\phi = \mathbf{96\,\mu\text{s}}$$
>    Notice also $\rho_{11}(t)$ starts at $1$ in $\lvert 1\rangle$: after waiting $t = 80\,\mu\text{s}$, excited-state weight drops to $e^{-1} \approx \mathbf{36.8\%}$, while coherence off-diagonal starting in $\lvert +\rangle$ has ALREADY decayed faster to $e^{-80/60} = e^{-1.333} \approx \mathbf{26.4\%}$!

<!-- FLOW_VISUAL: T1 Energy Relaxation vs T2 Phase Scrambling | Duration: 8s | Conceptual visualization contrasting T1 vertical collapse of the Bloch vector toward North Pole |0> (energy loss like viscous damping) against T2 equatorial disk contraction toward the noisy center axis -->

---

## 3. NISQ Circuit Depth Limits & Quantum Error Correction (QEC) Overhead

Before celebrating any quantum algorithm in Modules 4–5, compute a strict hardware budget! Besides passive $T_1/T_2$ idling decay, every physical gate carries pulse infidelity—and 2-qubit entangling gates ($\text{CNOT}, \text{CZ}$) dominate error rates by $5\text{--}10\times$ ($\epsilon_2 \approx 0.002\text{--}0.01$, i.e., $99.0\%\text{--}99.8\%$ fidelity!).

If a circuit executes $N_{\text{2Q}}$ two-qubit layers sequentially over total runtime $t_{\text{circ}}$ before measurement, independent survival fidelity decays exponentially:

$$F_{\text{circuit}} \approx \bigl(1 - \epsilon_2\bigr)^{N_{\text{2Q}}} \cdot e^{-t_{\text{circ}} / T_2} \approx \exp\!\left(-N_{\text{2Q}}\,\epsilon_2 - \frac{t_{\text{circ}}}{T_2}\right)$$

Check concrete NISQ fidelity numbers ($\epsilon_2 = 0.005$, i.e., $99.5\%$ CNOT):
- **$N_{\text{2Q}} = 10$ CNOTs:** $(0.995)^{10} \approx \mathbf{95.1\%}$ (usable NISQ signal).
- **$N_{\text{2Q}} = 200$ CNOTs:** $(0.995)^{200} \approx \mathbf{36.7\%}$ ($e^{-1}$ — barely distinguishable signal!).
- **$N_{\text{2Q}} = 1{,}000$ CNOTs:** $(0.995)^{1000} \approx \mathbf{0.67\%}$ (pure maximally mixed white noise!).

### 3.1 How Quantum Error Correction (QEC) Bypasses No-Cloning: 3-Qubit Bit-Flip Code & Surface Codes

Classical digital computers copy bits freely ($0 \to 000$, $1 \to 111$) and read majority vote directly. In quantum computing, **No-Cloning** forbids cloning $\alpha\lvert 0\rangle + \beta\lvert 1\rangle \to (\alpha\lvert 0\rangle + \beta\lvert 1\rangle)^{\otimes 3}$, AND direct $Z$-readout destroys superposition!

How does QEC work without cloning or collapsing $\alpha, \beta$? **Encode via CNOT entanglement** and measure **multi-qubit parity syndromes** only!

> **Worked Example 2 — Tracing the 3-Qubit Bit-Flip Error-Correcting Code:**
> Encode 1 logical qubit $\alpha\lvert 0\rangle + \beta\lvert 1\rangle$ across 3 physical data qubits using two CNOTs:
> $$\lvert\psi_L\rangle = \alpha\lvert 000\rangle + \beta\lvert 111\rangle$$
> Notice this is entanglement, NOT 3 copies! Now measure **ONLY pairwise parity checks** ($S_1 = Z_1 Z_2$ and $S_2 = Z_2 Z_3$) using ancilla qubits—never looking at $Z_1$ individually:
>
> | Physical Error Event | Corrupted Code State | Syndrome $(S_1 = Z_1 Z_2,\; S_2 = Z_2 Z_3)$ | Recovery Gate Applied |
> | :--- | :--- | :--- | :--- |
> | **No error ($I$)** | $\alpha\lvert 000\rangle + \beta\lvert 111\rangle$ | $(+1,\; +1)$ | None ($I$) |
> | **Bit flip on Q1 ($X_1$)** | $\alpha\lvert 100\rangle + \beta\lvert 011\rangle$ | $(-1,\; +1)$ | Apply $X_1 \implies$ restores $\alpha\lvert 000\rangle + \beta\lvert 111\rangle$! |
> | **Bit flip on Q2 ($X_2$)** | $\alpha\lvert 010\rangle + \beta\lvert 101\rangle$ | $(-1,\; -1)$ | Apply $X_2 \implies$ restores $\lvert\psi_L\rangle$! |
> | **Bit flip on Q3 ($X_3$)** | $\alpha\lvert 001\rangle + \beta\lvert 110\rangle$ | $(+1,\; -1)$ | Apply $X_3 \implies$ restores $\lvert\psi_L\rangle$! |
>
> **Look at the magic:** Measuring $(S_1, S_2) = (-1, +1)$ detects *which qubit flipped* while learning **ZERO** information about $\alpha$ and $\beta$, preserving coherent superposition untouched!

Because real hardware suffers BOTH bit flips ($X$) AND phase flips ($Z$), practical fault-tolerant chips scale to **distance-$d$ Surface Codes** (planar descendants of Kitaev's toric code, protecting against both $X$ and $Z$ errors using local stabilizer checks on a 2D lattice; distinct from Shor's 9-qubit code, the first concatenated code handling both bit- and phase-flip errors):
- **Threshold Condition:** Error suppression kicks in ONLY once physical 2-qubit errors fall cleanly below $\epsilon_{\text{thresh}} \approx 0.5\text{--}1.0\%$ (Google's Willow 2024 milestone demonstrated below-threshold exponential error suppression!).
- **Honest Overhead:** Scaling code distance $d$ to push near-threshold physical errors down to $\sim 10^{-10}$ logical error per cycle typically consumes **$2d^2 - 1$ data + ancilla qubits per rotated patch ($100$ to $1{,}000+$ physical qubits per logical qubit, or higher very near threshold)**, PLUS routing, massive classical FPGA decoders solving syndrome matching in real time ($< 1\,\mu\text{s}$ per round), and $T$-gate magic-state distillation factories!

<!-- FLOW_VISUAL: NISQ Circuit Depth Decay vs QEC Overhead | Duration: 9s | Conceptual visualization contrasting raw NISQ circuit fidelity exponentially decaying with depth D against a fault-tolerant surface-code patch bundling hundreds of physical qubits into one protected logical qubit -->

---

## 4. Physics Integrity Check: Why Textbook FEA Still Dominates Industrial Meshes

| Reality Metric | Raw NISQ Hardware (Today) | Fault-Tolerant QEC Target | Classical Sparse FEA (CHOLMOD / PCG) |
| :--- | :--- | :--- | :--- |
| **Gate Precision / Decoherence** | $0.1\text{--}1\%$ per 2Q gate; $\mu\text{s–ms}$ $T_1/T_2$ | Suppressed exponentially at $10^2\text{–}10^3\times$ qubit cost | 64-bit IEEE float ($\sim 10^{-16}$ rounding, zero decoherence!) |
| **Max Usable Circuit Depth** | Tens to low hundreds of 2Q layers | Millions of gates once scaled ($10^5\text{--}10^6$ physical qubits) | Billions of sequential FLOPs reproducibly |
| **Engineering Takeaway** | Ideal for small experiments & algorithm research | Long-term fault-tolerant roadmap | Unmatched standard for CAD & industrial PDEs |

---

## 5. Formula & Concept Quick-Reference Cheat Sheet

| Quantity / Law | Mathematical Formula | Range / Bound | Physical & Mechanical Twin |
| :--- | :--- | :--- | :--- |
| Density matrix & Pauli vector | $\rho = \sum_k p_k\lvert\psi_k\rangle\langle\psi_k\rvert = \frac{1}{2}(I + \mathbf{r}\cdot\vec{\sigma})$ | $\text{Tr}(\rho) = 1$, $r \le 1$ | Ensemble statistical cloud inside Bloch ball |
| Purity & Mixedness | $\text{Tr}(\rho^2) = \frac{1+r^2}{2}$ | $1$ (pure) $\to \frac{1}{2}$ (maximally mixed) | Coherent wave ($1$) vs thermal noise ($1/2$) |
| Partial trace of $\lvert\Phi^+\rangle$ | $\rho_A = \text{Tr}_B(\lvert\Phi^+\rangle\langle\Phi^+\rvert) = \frac{1}{2}I$ | $r_A = 0$ even when $AB$ is pure | Coupled oscillator marginal chaos when unseen |
| Kraus CPTP map | $\mathcal{E}(\rho) = \sum_k K_k\rho K_k^\dagger$, $\sum K_k^\dagger K_k = I$ | Always positive & trace-$1$ | Generalized noisy environmental channel |
| Coherence speed limit | $\frac{1}{T_2} = \frac{1}{2 T_1} + \frac{1}{T_\phi}$ | $T_2 \le 2 T_1$ strictly! | Viscous amplitude decay ($T_1$) + freq jitter ($T_\phi$) |
| NISQ survival fidelity | $F_{\text{circ}} \approx (1 - \epsilon_2)^{N_{\text{2Q}}} e^{-t/T_2}$ | Decays exponentially in depth | Analog circuit stage-by-stage SNR loss |

---

## 6. Common Misconceptions & Engineering Pitfalls

| Misconception | Why It Fails | Correct Quantum Principle |
| :--- | :--- | :--- |
| *"$\rho_{\text{mix}} = \text{diag}(0.5, 0.5)$ is the same state as $\lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$."* | Both have $50/50$ $Z$-weights, but $\lvert +\rangle$ gives $100\%$ in $X$ while $\rho_{\text{mix}}$ gives $50/50$ in ALL bases! | Off-diagonal $\rho_{01}$ holds coherence; purity distinguishes $\text{Tr}(\rho_+^2)=1$ from $\text{Tr}(\rho_{\text{mix}}^2)=0.5$. |
| *"Pure dephasing $T_2$ loses energy into the cryostat just like $T_1$."* | Phase jitter randomizes clock angle $\phi$ around $Z$ without lowering excited-state weight $\rho_{11}$. | $T_1$ dumps energy ($\lvert 1\rangle \to \lvert 0\rangle$); pure $T_\phi$ shrinks $(x, y)$ horizontally at constant $z$! |
| *"Qubit errors can be fixed by wiring 3 backup qubits with CNOT clones."* | No-Cloning forbids duplicating arbitrary $\alpha\lvert 0\rangle + \beta\lvert 1\rangle$ cleanly! | QEC uses **entangled syndrome parity checks** ($Z_1 Z_2, Z_2 Z_3$) rather than state cloning. |
| *"Adding one physical redundancy qubit turns a noisy qubit error-free."* | Real surface codes need physical errors below $\sim 1\%$ threshold AND $10^2\text{--}10^3+$ physical qubits per logical qubit! | Error suppression works only below threshold and pays steep space-time qubit overhead. |

---

## 7. Self-Check Practice Problems (Worked Step-by-Step)

### Problem 1 — Density Matrix of an Unbalanced Mixed Ensemble & Bloch Radius
A microwave pulse controller accidentally prepares $\lvert 0\rangle$ with classical probability $p_0 = 0.70$ and $\lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$ with classical probability $p_1 = 0.30$ (incoherent statistical mixture!).
1. Write out the exact $2\times 2$ density matrix $\rho = 0.70\lvert 0\rangle\langle 0\rvert + 0.30\lvert +\rangle\langle +\rvert$.
2. Compute purity $\text{Tr}(\rho^2)$, Bloch coordinates $(x, y, z) = (\text{Tr}(\rho X), \text{Tr}(\rho Y), \text{Tr}(\rho Z))$, and radius $r = \sqrt{x^2+y^2+z^2}$ inside the Bloch ball!
3. Compare $\rho$ against the *coherent* superposition $\lvert\psi\rangle \propto 0.70\lvert 0\rangle + 0.30\lvert +\rangle$—do they have the same $Z$-probabilities?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Construct $\rho$ explicitly:** Recall $\lvert 0\rangle\langle 0\rvert = \begin{bmatrix}1 & 0\\ 0 & 0\end{bmatrix}$ and $\lvert +\rangle\langle +\rvert = \begin{bmatrix}0.5 & 0.5\\ 0.5 & 0.5\end{bmatrix}$:
   $$\rho = 0.70\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix} + 0.30\begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{bmatrix} = \begin{bmatrix} 0.85 & 0.15 \\ 0.15 & 0.15 \end{bmatrix}$$
2. **Purity & Bloch vector:**
   - Square $\rho$: top-left $= 0.85^2 + 0.15^2 = 0.7225 + 0.0225 = 0.745$; bottom-right $= 0.15^2 + 0.15^2 = 0.045$:
     $$\text{Tr}(\rho^2) = 0.745 + 0.045 = \mathbf{0.790} < 1 \quad (\text{genuinely mixed!})$$
   - Bloch coordinates: $x = 2\,\text{Re}(\rho_{01}) = \mathbf{0.30}$, $\quad y = 2\,\text{Im}(\rho_{10}) = \mathbf{0}$, $\quad z = \rho_{00} - \rho_{11} = 0.85 - 0.15 = \mathbf{0.70}$.
   - Radius check: $r = \sqrt{0.30^2 + 0.70^2} = \sqrt{0.09 + 0.49} = \sqrt{0.58} \approx \mathbf{0.7616} < 1$, confirming $\frac{1 + r^2}{2} = \frac{1 + 0.58}{2} = \mathbf{0.790}\;\checkmark$!
3. **Coherent vs. incoherent check:** Even before squaring/normalizing coherent superposition $(0.70 + 0.30/\sqrt{2})\lvert 0\rangle + (0.30/\sqrt{2})\lvert 1\rangle$, that coherent sum creates an interference cross-term raising $P(0)$ all the way to $\approx 94.8\%$ (instead of $85\%$) and purity $1.00$ ($r = 1$)!

</details>

---

### Problem 2 — Amplitude Damping Kraus Evolution from $\lvert +\rangle$ ($T_1$ Decay)
Prepare a clean superposition $\lvert +\rangle$ ($\rho(0) = \begin{bmatrix}0.5 & 0.5\\ 0.5 & 0.5\end{bmatrix}$) and wait for one $T_1$ relaxation constant ($t = T_1$, assuming negligible pure dephasing $T_\phi \to \infty$), so damping fraction $\gamma_1 = 1 - e^{-1} \approx 0.6321$ and $\sqrt{1-\gamma_1} = e^{-1/2} \approx 0.6065$.
1. Compute $\rho(T_1) = K_0\rho(0)K_0^\dagger + K_1\rho(0)K_1^\dagger$ explicitly using $K_0 = \begin{bmatrix}1 & 0\\ 0 & e^{-1/2}\end{bmatrix}$ and $K_1 = \begin{bmatrix}0 & \sqrt{\gamma_1}\\ 0 & 0\end{bmatrix}$.
2. Find the exact new Bloch vector $(x, y, z)$, Bloch radius $r$, and verify why off-diagonal $\rho_{01}$ shrank as $e^{-1/2}$ ($0.6065$) while excited weight $\rho_{11}$ shrank faster as $e^{-1}$ ($0.3679$)!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Evaluate Kraus sum directly:**
   - First term: $K_0\rho(0)K_0^\dagger = \begin{bmatrix} 0.5 & 0.5 e^{-1/2} \\ 0.5 e^{-1/2} & 0.5 e^{-1} \end{bmatrix} \approx \begin{bmatrix} 0.5000 & 0.3033 \\ 0.3033 & 0.1839 \end{bmatrix}$.
   - Second term: $K_1\rho(0)K_1^\dagger = \begin{bmatrix} 0 & \sqrt{\gamma_1} \\ 0 & 0 \end{bmatrix}\begin{bmatrix}0.5 & 0.5\\ 0.5 & 0.5\end{bmatrix}\begin{bmatrix}0 & 0\\ \sqrt{\gamma_1} & 0\end{bmatrix} = \begin{bmatrix} 0.5\gamma_1 & 0 \\ 0 & 0 \end{bmatrix} \approx \begin{bmatrix} 0.3161 & 0 \\ 0 & 0 \end{bmatrix}$.
   - Sum ($\text{Tr} = 0.8161 + 0.1839 = 1.0000\;\checkmark$):
     $$\rho(T_1) = \begin{bmatrix} 0.8161 & 0.3033 \\ 0.3033 & 0.1839 \end{bmatrix}$$
2. **Bloch coordinates & asymmetric decay speed:**
   $$x = 2(0.3033) = \mathbf{0.6065} = e^{-1/2}, \qquad y = 0, \qquad z = 0.8161 - 0.1839 = \mathbf{0.6321} = 1 - e^{-1}$$
   $$r = \sqrt{0.6065^2 + 0.6321^2} = \sqrt{0.3679 + 0.3996} \approx \mathbf{0.876} < 1$$
   As energy drains toward North Pole $\lvert 0\rangle$ ($z$ climbs from $0 \to +0.632$), amplitude damping moves the qubit inside the Bloch ball along the exact **factor $e^{-t/(2T_1)}$** off-diagonally!

</details>

---

### Problem 3 — Circuit Depth Budget & Echoed Error Threshold Comparison
You want to run an engineering variational circuit containing $N_{\text{2Q}} = 120$ two-qubit CNOT gates sequentially, where each CNOT takes $t_{\text{CNOT}} = 200\text{ ns}$ ($0.2\,\mu\text{s}$). Compare two real hardware generations:
- **Processor A:** $\epsilon_2 = 0.010$ ($99.0\%$ CNOT fidelity), $T_2 = 30\,\mu\text{s}$.
- **Processor B:** $\epsilon_2 = 0.002$ ($99.8\%$ CNOT fidelity), $T_2 = 150\,\mu\text{s}$.
Estimate total runtime $t_{\text{circ}}$ and expected zero-error circuit survival $F_{\text{circ}} \approx (1-\epsilon_2)^{N_{\text{2Q}}} e^{-t_{\text{circ}}/T_2}$ for both processors!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Circuit runtime:** $t_{\text{circ}} = 120 \times 0.2\,\mu\text{s} = \mathbf{24.0\,\mu\text{s}}$.
2. **Processor A ($99.0\%$ CNOT, $T_2 = 30\,\mu\text{s}$):**
   - Gate survival: $(0.990)^{120} \approx e^{-1.206} \approx 0.299$.
   - Decoherence survival: $e^{-24/30} = e^{-0.80} \approx 0.449$.
   - Combined fidelity: $F_A \approx 0.299 \times 0.449 \approx \mathbf{13.4\%}$ (noise dominates signal!).
3. **Processor B ($99.8\%$ CNOT, $T_2 = 150\,\mu\text{s}$):**
   - Gate survival: $(0.998)^{120} \approx e^{-0.240} \approx 0.786$.
   - Decoherence survival: $e^{-24/150} = e^{-0.16} \approx 0.852$.
   - Combined fidelity: $F_B \approx 0.786 \times 0.852 \approx \mathbf{67.0\%}$ (over $5\times$ higher usable signal cleanly from improving CNOT infidelity and $T_2$ together!).

</details>

---

### Problem 4 — Diagnosing Corrupted 3-Qubit Syndrome Measurements
Suppose logical state $\lvert\psi_L\rangle = \frac{\sqrt{3}}{2}\lvert 000\rangle + \frac{i}{2}\lvert 111\rangle$ experiences a noisy bit-flip channel that triggers an $X_2$ error on Qubit 2.
1. Write the bit-flipped state $X_2\lvert\psi_L\rangle$ and verify explicitly that syndrome check $S_1 = Z_1 Z_2$ and $S_2 = Z_2 Z_3$ both measure **$-1$** deterministically on *both* branches of $X_2\lvert\psi_L\rangle$ without collapsing $\frac{\sqrt{3}}{2}$ or $\frac{i}{2}$!
2. Why does this 3-qubit code STILL fail against a single **$Z_2$ phase flip** error ($Z_2\lvert\psi_L\rangle = \frac{\sqrt{3}}{2}\lvert 000\rangle - \frac{i}{2}\lvert 111\rangle$)?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Syndrome invariance across superposition branches:**
   $$X_2\lvert\psi_L\rangle = \frac{\sqrt{3}}{2}\lvert 010\rangle + \frac{i}{2}\lvert 101\rangle$$
   Check $S_1 = Z_1 Z_2$ and $S_2 = Z_2 Z_3$ on each branch separately:
   - Branch $\lvert 010\rangle$: $Z_1 Z_2 \to (+1)(-1) = \mathbf{-1}$; $Z_2 Z_3 \to (-1)(+1) = \mathbf{-1}$.
   - Branch $\lvert 101\rangle$: $Z_1 Z_2 \to (-1)(+1) = \mathbf{-1}$; $Z_2 Z_3 \to (+1)(-1) = \mathbf{-1}$.
   Because BOTH branches share the exact identical syndrome eigenvalues $(-1, -1)$, projecting onto $(S_1=-1, S_2=-1)$ leaves relative amplitudes $\frac{\sqrt{3}}{2}$ and $\frac{i}{2}$ $100\%$ intact! Applying recovery $X_2$ restores $\frac{\sqrt{3}}{2}\lvert 000\rangle + \frac{i}{2}\lvert 111\rangle$ cleanly!
2. **Blindness to single phase errors ($Z_2$):** Because $Z$ acts diagonally in the computational basis ($\lvert 000\rangle \to +\lvert 000\rangle$, $\lvert 111\rangle \to -\lvert 111\rangle$), parity operators $Z_1 Z_2$ and $Z_2 Z_3$ commute with $Z_2$ and report $(+1, +1)$ ("No error!")—meaning $Z_1, Z_2, Z_3$ all act identically as an undetectable logical phase error $\overline{Z}$! Fixing both $X$ AND $Z$ errors requires concatenation into Shor's 9-qubit code or topological 2D Surface Codes!

</details>

---

## 8. Summary & Bridge Forward to Lesson 3.4 (Quantum Random Walks & Diffusive Transport)
- **Mixed States & Decoherence:** Real hardware states occupy the interior of the Bloch ball ($\rho$, $\text{Tr}(\rho^2) = \frac{1+r^2}{2} \le 1$) under $T_1$ relaxation, $T_\phi$ dephasing ($T_2 \le 2T_1$), and gate errors $(1-\epsilon_2)^{N_{\text{2Q}}}$.
- **QEC Reality:** Bypassing No-Cloning via non-destructive syndrome parity checks rescues fidelity below $\sim 1\%$ error threshold at $10^2\text{--}10^3\times$ physical-qubit overhead.
- **Verify Live & Next Lesson:** Test the interactive $T_1/T_2$ Bloch-shrinkage and 3-qubit syndrome decoder in `web/lesson_07.html`, then close Module 3 with **Lesson 3.4 (`lesson_08.html` + Project 2) — Quantum Random Walks vs. Classical 1D Heat Diffusion**!
