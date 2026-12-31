---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 3, Lesson 3: Noise, Decoherence & NISQ Hardware Reality
### Density Matrices, Partial Traces, Kraus Channels ($T_1, T_2$) & QEC Overhead

- **Big Idea:** Environmental jitter replaces pure kets with statistical **density matrices** $\rho$, shrinking Bloch vectors ($r < 1$) via $T_1$ energy decay and $T_2$ dephasing—capping raw NISQ depth and driving $10^2\text{--}10^3\times$ physical-qubit error correction overhead!
- **ME Bridge:** Viscous structural damping $\zeta$ ($T_1$), frequency-drift phase jitter ($T_\phi$), and analog stage-by-stage signal attenuation.

---

## Slide 2: Density Matrices ($\rho$), Purity ($\text{Tr}\,\rho^2$) & Bloch Radius ($r \le 1$)
$$\rho = \sum_k p_k\lvert\psi_k\rangle\langle\psi_k\rvert = \frac{1}{2}\bigl(I + x X + y Y + z Z\bigr), \qquad \text{Tr}(\rho^2) = \frac{1 + r^2}{2} \in \left[\frac{1}{2}, 1\right]$$
- **Diagonal $\rho_{00}, \rho_{11}$:** Classical $Z$ probabilities summing to $1$.
- **Off-diagonal $\rho_{01}$:** Quantum coherence ($\rho_+ = \begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{bmatrix}$ gives $\text{Tr}=1$; $\rho_{\text{mix}} = \begin{bmatrix} 0.5 & 0 \\ 0 & 0.5 \end{bmatrix}$ gives $\text{Tr}=0.5$).

---

## Slide 3: Partial Trace ($\rho_A = \text{Tr}_B(\rho_{AB})$) — Why Entanglement Looks Noisy Locally
Take a $100\%$ pure Bell pair $\lvert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\lvert 00\rangle + \lvert 11\rangle)$ and ignore qubit $B$:
$$\rho_A = \text{Tr}_B(\lvert\Phi^+\rangle\langle\Phi^+\rvert) = \frac{1}{2}\lvert 0\rangle\langle 0\rvert + \frac{1}{2}\lvert 1\rangle\langle 1\rangle = \begin{bmatrix} 0.5 & 0 \\ 0 & 0.5 \end{bmatrix} = \frac{1}{2} I$$
- Environment decoherence IS simply unwanted entanglement between your qubit and untracked cryostat phonons!

---

## Slide 4: Physical Decoherence Channels ($T_1$ vs. $T_2 \le 2T_1$)

`<!-- FLOW_VISUAL: T1 Energy Relaxation vs T2 Phase Scrambling | Duration: 8s | Conceptual visualization contrasting T1 vertical collapse of the Bloch vector toward North Pole |0> (energy loss like viscous damping) against T2 equatorial disk contraction toward the noisy center axis -->`

- **$T_1$ Energy Relaxation (Amplitude Damping):** $\rho_{11}(t) = \rho_{11}(0)e^{-t/T_1}$ decays toward $\lvert 0\rangle$; off-diagonals decay as $e^{-t/(2T_1)}$.
- **$T_\phi$ Pure Dephasing:** Random phase jitter shrinks off-diagonals by $e^{-t/T_\phi}$ cleanly at constant $z$.
- **Speed Limit:** $\frac{1}{T_2} = \frac{1}{2T_1} + \frac{1}{T_\phi} \implies T_2 \le 2T_1$ always!

---

## Slide 5: Exact Kraus Operator Sum ($\sum_k K_k^\dagger K_k = I$)
- **$T_1$ Amplitude Damping ($\gamma_1 = 1 - e^{-t/T_1}$):** $K_0 = \begin{bmatrix} 1 & 0 \\ 0 & \sqrt{1-\gamma_1} \end{bmatrix}$, $K_1 = \begin{bmatrix} 0 & \sqrt{\gamma_1} \\ 0 & 0 \end{bmatrix}$.
- **$T_\phi$ Phase Damping:** $E_0 = \sqrt{1 - \frac{p_\phi}{2}}\,I$, $E_1 = \sqrt{\frac{p_\phi}{2}}\,Z$.
- **Worked $T_1$ wait on $\lvert +\rangle$ ($t = T_1$):** $\rho_{11}$ drops to $0.1839$, $z$ climbs to $+0.6321$, off-diagonal $\rho_{01} = 0.3033$ shrinks as $e^{-1/2} = 0.6065$ ($r \approx 0.876$)!

---

## Slide 6: Worked Dephasing Check ($\lambda = 0.40$) & Extracting $T_\phi$
- Pure dephasing on $\lvert +\rangle$ with $\lambda = e^{-t/T_2} = 0.40 \implies \rho = \begin{bmatrix} 0.5 & 0.2 \\ 0.2 & 0.5 \end{bmatrix}$:
  - **Purity:** $\text{Tr}(\rho^2) = 0.29 + 0.29 = \mathbf{0.58}$ (Bloch radius $r = 0.40$).
  - **$X$-contrast:** $\langle X\rangle = 0.40 \implies P(X=+) = \mathbf{70\%}$, $P(X=-) = \mathbf{30\%}$.
- Real chip $T_1 = 80\,\mu\text{s}$, $T_2 = 60\,\mu\text{s} \implies \frac{1}{T_\phi} = \frac{1}{60} - \frac{1}{160} \implies T_\phi = \mathbf{96\,\mu\text{s}}$.

---

## Slide 7: NISQ Circuit Depth Ceiling ($F_{\text{circ}} \approx (1 - \epsilon_2)^{N_{\text{2Q}}} e^{-t/T_2}$)
- At $99.5\%$ CNOT fidelity ($\epsilon_2 = 0.005$):
  - $N_{\text{2Q}} = 10 \implies \mathbf{95.1\%}$; $\quad N_{\text{2Q}} = 200 \implies \mathbf{36.7\%}$; $\quad N_{\text{2Q}} = 1{,}000 \implies \mathbf{0.67\%}$ (white noise!).
- **120-CNOT Hardware Comparison ($24\,\mu\text{s}$):**
  - $\epsilon_2 = 1\%, T_2 = 30\,\mu\text{s} \implies F_A \approx \mathbf{13.4\%}$ vs. $\epsilon_2 = 0.2\%, T_2 = 150\,\mu\text{s} \implies F_B \approx \mathbf{67.0\%}$ ($5\times$ jump!).

---

## Slide 8: Bypassing No-Cloning via 3-Qubit Bit-Flip Parity Syndromes
Encode $\lvert\psi_L\rangle = \alpha\lvert 000\rangle + \beta\lvert 111\rangle$ (entanglement, NOT copies!) and measure ONLY parity checks $S_1 = Z_1 Z_2$ and $S_2 = Z_2 Z_3$:
- No error $\to (+1, +1) \implies I$; $\quad X_1 \to (-1, +1) \implies X_1$; $\quad X_2 \to (-1, -1) \implies X_2$; $\quad X_3 \to (+1, -1) \implies X_3$.
- Leaves unknown amplitudes $\alpha, \beta$ $100\%$ intact without collapsing superposition!

---

## Slide 9: Surface Codes & Honest Fault-Tolerant Overhead

`<!-- FLOW_VISUAL: NISQ Circuit Depth Decay vs QEC Overhead | Duration: 9s | Conceptual visualization contrasting raw NISQ circuit fidelity exponentially decaying with depth D against a fault-tolerant surface-code patch bundling hundreds of physical qubits into one protected logical qubit -->`

- Practical scalable protection against **both** $X$ and $Z$ errors uses topological 2D Surface Codes (planar descendants of Kitaev's toric code, distinct from smaller codes such as Shor's concatenated 9-qubit code).
- Below physical threshold ($\epsilon_2 \lesssim 0.5\text{–}1\%$), scaling code distance $d$ ($2d^2 - 1$ data + ancilla qubits per rotated patch) to reach $\sim 10^{-10}$ logical error rates still demands **$100$ to $1{,}000+$ physical qubits**, sub-microsecond classical FPGA decoding, routing, and $T$-gate distillation!

---

## Slide 10: Worked Unbalanced Ensemble ($\rho = 0.7\lvert 0\rangle\langle 0\rvert + 0.3\lvert +\rangle\langle +\rvert$)
- Matrix $\rho = \begin{bmatrix} 0.85 & 0.15 \\ 0.15 & 0.15 \end{bmatrix}$ yields purity $\text{Tr}(\rho^2) = \mathbf{0.790} < 1$.
- Bloch coordinates $(x, y, z) = (0.30,\; 0,\; 0.70)$, radius $r = \sqrt{0.58} \approx 0.7616$.
- Coherent sum $0.7\lvert 0\rangle + 0.3\lvert +\rangle$ interferes constructively to $94.8\%$ $P(0)$ vs. mixed $85\%$!

---

## Slide 11: Physics Integrity Check — Why Industrial FEA Still Wins
- **Classical CHOLMOD / PCG FEA:** 64-bit IEEE precision ($\sim 10^{-16}$), zero decoherence, billions of sequential FLOPs reliably.
- **Quantum NISQ Hardware:** Best suited for shallow quantum benchmarks and educational demonstrations; industrial PDE meshes stay solidly classical!

---

## Slide 12: Common Pitfalls Check
- **Ensemble equivalence:** Two mixtures creating the exact same $\rho$ (e.g., $50/50$ $\lvert 0\rangle/\lvert 1\rangle$ vs. $50/50$ $\lvert +\rangle/\lvert -\rangle$) cannot be distinguished by any physics measurement.
- **No-cloning in QEC:** QEC detects parity defects via entanglement rather than copying data bits.
- **Depth cliff:** Exponential decay hits deep circuits long before millions of gates.

---

## Slide 13: Interactive Decoherence & Syndrome Lab (`lesson_07.html`)
- **Live Bloch & Syndrome Lab:** Adjust $T_1, T_2$ idle time sliders inside the Bloch ball, flip individual data bits inside the 3-qubit syndrome decoder, and test Qiskit `DensityMatrix` verification!
- **Next Lesson (`lesson_08.html` + Project 2):** Close Module 3 with **Quantum Random Walks vs. Classical 1D Heat Diffusion**!
