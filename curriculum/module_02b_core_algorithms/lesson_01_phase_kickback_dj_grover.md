# Module 4, Lesson 1: Reversible Computing, Phase Kickback, Deutsch–Jozsa & Grover Search

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 4 — Core Quantum Algorithms, Cryptography & Physical Hardware  
**Estimated Reading & Problem Time:** 75–90 minutes  
**University Alignment:** MIT 8.370 / 18.435, UC Berkeley CS 191, Stanford CS 269Q, Caltech Ph 219  
**Paired Interactive Lab:** `web/lesson_algo_01.html` (`Grover 2D Reflection & Amplitude Amplification Lab`)

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Convert irreversible classical Boolean logic (`AND`, `OR`) into **unitary reversible circuits** using Toffoli (`CCNOT`) gates and **Bennett's uncomputation trick** to erase scratchpad garbage cleanly so quantum interference survives.
2. Derive **Phase Kickback** ($U_f\lvert x\rangle\lvert -\rangle = (-1)^{f(x)}\lvert x\rangle\lvert -\rangle$) and explain why flipping relative signs on superposition states enables single-query **Deutsch–Jozsa** and **Bernstein–Vazirani** secret-bitstring recovery ($s \in \{0,1\}^n$).
3. Prove **Grover's Unstructured Search Algorithm** geometrically inside the 2D plane $\text{span}\{\lvert w\rangle, \lvert s_\perp\rangle\}$: showing each oracle + diffuser step rotates the state by $2\theta$ toward the marked state $\lvert w\rangle$ ($\sin\theta = 1/\sqrt{N}$), reaching probability $P_w(k) = \sin^2\!\big((2k+1)\theta\big)$ and optimal $O(\sqrt{N})$ peak $k^* = \lfloor \frac{\pi}{4}\sqrt{N}\rfloor$.
4. Diagnose **Grover over-rotation** past $k^*$ and state clearly when quadratic $O(\sqrt{N})$ speedup helps versus when structured classical solvers (binary search, gradient FEA, MILP) or QRAM loading overhead dominate.

---

## 0. Basic Algebra Warm-Up: Reversible Gears & Whispering Phase Backwards

Classical silicon CPUs run irreversible logic gates such as `AND(a, b)`: if you read output `0`, you have permanently forgotten whether inputs were `(0,0)`, `(0,1)`, or `(1,0)`. Every erased classical bit dissipates at least $k_B T \ln 2$ of heat (**Landauer's Principle**).

By contrast, every isolated quantum gate $U$ must satisfy $U^\dagger U = I$ (**strictly reversible** like a frictionless precision planetary gear train!). To make any classical Boolean function $f:\{0,1\}^n \to \{0,1\}$ reversible, keep an extra output wire $y$ and XOR the answer onto it:

$$U_f\lvert x\rangle\lvert y\rangle = \lvert x\rangle\lvert y \oplus f(x)\rangle$$

Apply $U_f$ twice and notice $y \oplus f(x) \oplus f(x) = y$: **$U_f$ is its own inverse!**

Now look at the algebraic magic (**Phase Kickback**) that happens when you plug $\lvert -\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle - \lvert 1\rangle)$ into the target wire $y$:
- If $f(x) = 0$: $\lvert 0 \oplus 0\rangle - \lvert 1 \oplus 0\rangle = \lvert 0\rangle - \lvert 1\rangle = +1(\lvert 0\rangle - \lvert 1\rangle)$.
- If $f(x) = 1$: $\lvert 0 \oplus 1\rangle - \lvert 1 \oplus 1\rangle = \lvert 1\rangle - \lvert 0\rangle = \mathbf{-1}(\lvert 0\rangle - \lvert 1\rangle)$.

Combining both cases gives the engine powering almost every quantum algorithm in Module 4 and Module 5:

$$U_f\big(\lvert x\rangle \otimes \lvert -\rangle\big) = (-1)^{f(x)}\lvert x\rangle \otimes \lvert -\rangle$$

Notice **what kicked backward!** The target wire $\lvert -\rangle$ stayed completely untouched, yet the Boolean value $f(x) \in \{0, 1\}$ kicked a $\pm 1$ phase straight onto the control register $\lvert x\rangle$!

### 0.1 Worked Example 1: Grover Search on a 4-Item Unstructured Database ($N = 4 \implies \mathbf{100\%}$ in 1 Step!)

Suppose you have $n = 2$ qubits ($N = 2^2 = 4$ slots: $\lvert 00\rangle, \lvert 01\rangle, \lvert 10\rangle, \lvert 11\rangle$), and one hidden marked key $w = 11$. Start in the uniform equal superposition $\lvert s\rangle = H^{\otimes 2}\lvert 00\rangle = \frac{1}{2}(\lvert 00\rangle + \lvert 01\rangle + \lvert 10\rangle + \lvert 11\rangle)$. Compute the mean amplitude $\mu$:

$$\mu = \frac{1}{4}\left(\frac{1}{2} + \frac{1}{2} + \frac{1}{2} + \frac{1}{2}\right) = \frac{1}{2}$$

Now run **one** Grover iteration (**Oracle flip** followed by **Inversion About the Mean**):
1. **Oracle Flip $O_w$:** Negate only $\lvert 11\rangle$: amplitudes become $\left[\mathbf{+\frac{1}{2},\, +\frac{1}{2},\, +\frac{1}{2},\, -\frac{1}{2}}\right]$. Compute the new mean $\bar{a}$:
   $$\bar{a} = \frac{1}{4}\left(\frac{1}{2} + \frac{1}{2} + \frac{1}{2} - \frac{1}{2}\right) = \frac{1}{4}$$
2. **Diffuser Reflection About the Mean ($a_x \mapsto 2\bar{a} - a_x$):** Reflect every amplitude across $2\bar{a} = \frac{1}{2}$:
   - Non-marked slots ($a_x = +\frac{1}{2}$): $2(\frac{1}{4}) - \frac{1}{2} = \mathbf{0}$!
   - Marked slot $w = 11$ ($a_w = -\frac{1}{2}$): $2(\frac{1}{4}) - (-\frac{1}{2}) = \mathbf{+1}$!

After **strictly 1 oracle query**, $P(\lvert 11\rangle) = 1^2 = \mathbf{100.0\%}$! Classical blind lookup takes an average of $2.25$ (up to $3\text{–}4$) queries to guarantee finding $11$.

---

## 1. Reversible Logic, Uncomputation & Bennett's Garbage Problem

Can you compute $f(x)$ classically inside a circuit using scratchpad ancilla qubits $\lvert 0\rangle_{\text{anc}}$ without breaking quantum interference? Look carefully at what happens if you forget to clean up your scratchpad!

Suppose we evaluate $g(x)$ onto an ancilla qubit via $U_{\text{dirty}}\lvert x\rangle\lvert 0\rangle_{\text{anc}} = \lvert x\rangle\lvert g(x)\rangle_{\text{anc}}$, copy an answer out, and leave the ancilla dirty. Because $\lvert 0\rangle_{\text{anc}}$ and $\lvert 1\rangle_{\text{anc}}$ are **orthogonal** ($\langle 0\vert 1\rangle = 0$), the dirty ancilla acts exactly like a **which-way detector** from Lesson 2.1—destroying interference between branches where $g(x_1) \neq g(x_2)$!

**Charles Bennett's Uncomputation Cure:**
1. Compute scratchpad ancillas coherently via Toffoli (`CCNOT`, reversible universal gate $a, b, c \mapsto a, b, c \oplus (ab)$).
2. Copy or kick phase from the final result bit onto the target/output register.
3. Run the scratchpad computation gates **strictly in reverse order** (`Compute → Copy/Kick Phase → Uncompute`), restoring all ancillas back to clean $\lvert 0\rangle_{\text{anc}}$ unentangled with $\lvert x\rangle$!

In Project 2B's oracle circuit (`build_grover_oracle_circuit`), flipping zeros to ones with `X`, running multi-controlled `Z`, and reversing the `X` gates uncomputes the bit mask cleanly back to $\lvert x\rangle$.

---

## 2. Deutsch–Jozsa & Bernstein–Vazirani: Single-Query Global Structure

Now apply Phase Kickback to a function $f:\{0,1\}^n \to \{0,1\}$ hidden inside a black-box oracle:

$$\lvert 0\rangle^{\otimes n}\lvert -\rangle \xrightarrow{H^{\otimes n} \otimes I} \frac{1}{\sqrt{2^n}}\sum_{x \in \{0,1\}^n} \lvert x\rangle \lvert -\rangle \xrightarrow{U_f} \frac{1}{\sqrt{2^n}}\sum_{x \in \{0,1\}^n} (-1)^{f(x)}\lvert x\rangle \lvert -\rangle \xrightarrow{H^{\otimes n} \otimes I} \text{Measure } \lvert 0\dots 0\rangle$$

### 2.1 Deutsch–Jozsa Problem & Parity Cancellation
Promise: $f$ is either **constant** ($f(x) \equiv 0$ or $1$ for every $x$) or **balanced** (returns $0$ on half of inputs and $1$ on half).
Apply $H^{\otimes n}\lvert x\rangle = \frac{1}{\sqrt{2^n}}\sum_{z} (-1)^{x\cdot z}\lvert z\rangle$ and evaluate the amplitude of getting all-zeros $\lvert 0\dots 0\rangle$ ($z = 0$):

$$\alpha_{0\dots 0} = \frac{1}{2^n}\sum_{x \in \{0,1\}^n} (-1)^{f(x)}$$

- If **$f$ is constant:** All $2^n$ terms have identical sign ($\pm 1$), so $P(0\dots 0) = (\pm 1)^2 = \mathbf{100\%}$.
- If **$f$ is balanced:** Exactly half are $+1$ and half are $-1$, cancelling cleanly to $P(0\dots 0) = \mathbf{0\%}$!

A classical deterministic solver needs up to $2^{n-1} + 1$ queries to rule out a sneaky constant vs. balanced function; Deutsch–Jozsa decides in **strictly 1 quantum query**!

### 2.2 Worked Example 2: Bernstein–Vazirani Hidden Mask ($s = 1011_2$)

Now promise $f(x) = s \cdot x \pmod 2 = s_{n-1} x_{n-1} \oplus \dots \oplus s_1 x_1 \oplus s_0 x_0$ (using 0-based bit indexing matching Qiskit wires $q_{n-1}, \dots, q_0$) for a hidden $n$-bit design vector $s$. Watch what happens after that second $H^{\otimes n}$ layer:

$$\frac{1}{2^n}\sum_{x, z} (-1)^{(s \oplus z)\cdot x}\lvert z\rangle = \lvert s\rangle$$

Because $H^{\otimes n}$ is its own inverse and maps phase pattern $(-1)^{s\cdot x}$ straight onto basis vector $\lvert s\rangle$, **1 single quantum query returns the entire hidden bitstring $s$ with $100\%$ probability!** Check $s = 1011_2$ on $n=4$ qubits:
- Phase oracle is literally 3 `CNOT`s targeting the $\lvert -\rangle$ ancilla from qubits $q_3, q_1, q_0$ where $s_i = 1$.
- Phase kickback stamps $(-1)^{x_3 \oplus x_1 \oplus x_0}$ onto the $4$ input qubits, and $H^{\otimes 4}$ reads out `1011` on shot 1 (versus $n = 4$ classical bitwise queries $1000, 0100, 0010, 0001$).

*(Honest Reality Check: Deutsch–Jozsa and Bernstein–Vazirani prove separation in black-box **query complexity**—they do NOT yet yield practical exponential speedups over unstructured industrial problems, because building an explicit oracle circuit $U_f$ already encodes $s$ inside the wiring!)*

---

## 3. Grover's Search Algorithm & Exact 2D Geometric Proof

Now solve a problem with **zero hidden linear structure**: finding 1 marked entry $w$ out of $N = 2^n$ unsorted catalog items ($f(w)=1$, all $N-1$ others $f(x)=0$).

Define two **orthogonal unit vectors** spanning a fixed 2D subspace inside the $2^n$-dimensional Hilbert space:
1. **Marked target ket:** $\lvert w\rangle$
2. **Uniform superposition of all $N-1$ non-marked states:**
   $$\lvert s_\perp\rangle = \frac{1}{\sqrt{N-1}}\sum_{x \neq w} \lvert x\rangle$$

Notice how clean the uniform initial superposition $\lvert s\rangle = H^{\otimes n}\lvert 0\rangle^{\otimes n}$ looks in this 2D plane:

$$\lvert s\rangle = \sqrt{\frac{N-1}{N}}\lvert s_\perp\rangle + \sqrt{\frac{1}{N}}\lvert w\rangle = \cos\theta\,\lvert s_\perp\rangle + \sin\theta\,\lvert w\rangle, \qquad \sin\theta = \frac{1}{\sqrt{N}}$$

Now write both parts of the Grover operator $G = D O_w$ geometrically inside $\text{span}\{\lvert s_\perp\rangle, \lvert w\rangle\}$:
1. **Oracle $O_w = I - 2\lvert w\rangle\langle w\rvert$:** Flips the vertical $\lvert w\rangle$ sign while keeping $\lvert s_\perp\rangle$ untouched $\implies$ **mirror reflection across the horizontal $\lvert s_\perp\rangle$ axis**!
2. **Diffuser $D = 2\lvert s\rangle\langle s\rvert - I = H^{\otimes n}(2\lvert 0\rangle\langle 0\rvert - I)H^{\otimes n}$:** Notice that applying $(2\lvert s\rangle\langle s\rvert - I)$ to any vector $\mathbf{a} = \sum_x a_x \lvert x\rangle$ subtracts $\mathbf{a}$ from twice its projection onto the uniform mean $\bar{a} = \frac{1}{N}\sum_x a_x$, reproducing Worked Example 1's exact **inversion about the mean** ($a_x \mapsto 2\bar{a} - a_x$)! Geometrically, it is a **mirror reflection across the $\lvert s\rangle$ axis** (tilted by $+\theta$ above $\lvert s_\perp\rangle$)!

Recall high-school 2D Euclidean geometry: **reflecting across line $L_1$ followed by reflecting across line $L_2$ separated by angle $\theta$ produces an exact pure rotation by angle $2\theta$ toward $L_2$!**

$$\text{After } k \text{ steps:} \quad G^k\lvert s\rangle = \cos\!\big((2k+1)\theta\big)\lvert s_\perp\rangle + \sin\!\big((2k+1)\theta\big)\lvert w\rangle$$

Therefore, the exact probability of measuring the marked solution $w$ after $k$ Grover iterations is:

$$P_w(k) = \sin^2\!\big((2k + 1)\theta\big)$$

Setting $(2k + 1)\theta \approx \frac{\pi}{2}$ with small-angle $\theta \approx 1/\sqrt{N}$ immediately yields the **optimal query count**:

$$k^* = \left\lfloor \frac{\pi}{4}\sqrt{N} \right\rfloor = O\!\left(\sqrt{N}\right)$$

### 3.1 Worked Example 3 & 4: $N = 8$ Amplification & $N = 16$ Over-Rotation Pitfall

Verify our Project 2B simulation (`projects/project_02b_core_quantum_algorithms/simulation.py`) by hand!

**Worked Example 3 ($n = 3$, $N = 8$ Catalog Entries):**
Here $\sin\theta = \frac{1}{\sqrt{8}}$ ($\theta = \arcsin(1/\sqrt{8}) \approx \mathbf{20.705^\circ}$ on a scientific calculator), $\cos\theta = \sqrt{\frac{7}{8}}$. Evaluate using exact angle-addition identities (or $5\theta \approx 103.52^\circ$):
- **$k = 0$ (Initial Guess):** $P_w(0) = \sin^2(\theta) = \frac{1}{8} = \mathbf{12.50\%}$.
- **$k = 1$ ($\sin(3\theta) = 3\sin\theta - 4\sin^3\theta$):**
  $$\sin(3\theta) = \frac{3}{\sqrt{8}} - \frac{4}{8\sqrt{8}} = \frac{5}{2\sqrt{8}} \implies P_w(1) = \frac{25}{32} = \mathbf{78.125\%}$$
- **$k^* = 2$ (Optimal Peak, $\sin(5\theta) = \frac{11}{8\sqrt{2}}$):**
  $$P_w(2) = \left(\frac{11}{8\sqrt{2}}\right)^2 = \frac{121}{128} = \mathbf{94.531\%}$$
  *(Exact match with Project 2B's Qiskit `Statevector` output `0.945312` to $4.11 \times 10^{-15}$!)*

**Worked Example 4 ($n = 4$, $N = 16$ Over-Rotation Alert!):**
Here $\sin\theta = 1/4$ ($\theta \approx 14.48^\circ$) and $k^* = \lfloor\frac{\pi}{4}\cdot 4\rfloor = 3$:
- At $k^* = 3$: $(2(3)+1)(14.48^\circ) = 101.3^\circ \implies P_w(3) = \mathbf{96.13\%}$!
- **Pitfall if you run one extra iteration ($k = 4$):** The state rotates past $90^\circ$ to $130.3^\circ$, crashing $P_w(4)$ down to **$\mathbf{58.17\%}$**! Unlike a classical database scan where checking more records strictly helps, **running Grover too long destroys your answer!**

### 3.2 Honest Engineering Guardrails: BBBV Optimality & When NOT to Use Grover

1. **Quadratic Ceiling (BBBV Theorem):** Bennett, Bernstein, Brassard, and Vazirani proved mathematically that **NO quantum algorithm** can solve unstructured black-box search in fewer than $\Omega(\sqrt{N})$ queries—so Grover is strictly optimal, never exponential ($O(\log N)$).
   - **Real Mechanical Engineering Caution:**
     - Classical **sorted binary search** finds an item in **$O(\log N)$** — exponentially faster than Grover!
     - Classical **Finite Element Analysis (FEA) solvers ($\mathbf{K}\mathbf{u}=\mathbf{f}$)** and **Mixed-Integer Linear Programming (MILP)** branch-and-bound exploit physical stiffness sparsity, gradients, and convexity rather than guessing blindly over $2^n$ strings.
     - To gain $O(\sqrt{N})$ over $N = 10^{12}$ catalog parts, $k^* \approx 785{,}000$ sequential **coherent oracle layers** must run *without decohering*—and loading $10^{12}$ entries requires speculative **Quantum Random Access Memory (QRAM)** hardware whose physical fan-out depth can erase the quadratic edge. Meanwhile, classical **Algebraic Multigrid Preconditioned Conjugate Gradient (AMG-PCG)** solvers handle millions of structural DOFs directly in RAM!

### 3.3 Amplitude Amplification Generalization & Oracle Construction Reality

Notice how Brassard, Høyer, Mosca, and Tapp (2002) generalized Grover's reflection geometry beyond starting from the blind uniform superposition $\lvert s\rangle = H^{\otimes n}\lvert 0\rangle$: suppose *any* quantum subroutine $\mathcal{A}$ prepares a superposition $\mathcal{A}\lvert 0\rangle = \sqrt{a}\lvert\psi_{\text{good}}\rangle + \sqrt{1-a}\lvert\psi_{\text{bad}}\rangle$ with initial good-subspace probability $a \ll 1$. Classical Monte Carlo rejection sampling must repeat $\mathcal{A}$ roughly $1/a$ times to observe one good sample; **Quantum Amplitude Amplification** replaces $H^{\otimes n}$ inside the diffuser $D = \mathcal{A}(2\lvert 0\rangle\langle 0\rvert - I)\mathcal{A}^\dagger$ and rotates $\theta = \arcsin(\sqrt{a})$ up to near unity in **$O(1/\sqrt{a})$** calls to $\mathcal{A}$ and $\mathcal{A}^\dagger$!

That exact quadratic amplification step shows up twice inside **Module 5**'s engineering solvers:
- **Post-selection inside HHL (Lesson 5.2):** When solving $\mathbf{K}\mathbf{u} = \mathbf{f}$ leaves an ancilla success probability $P(\text{ancilla}=1) = O(1/\kappa^2)$, amplitude amplification boosts it using $O(\kappa)$ coherent HHL repetitions instead of $O(\kappa^2)$ unamplified restarts (at the price of $\kappa\times$ deeper coherent circuit depth).
- **Fixed-Point Amplitude Amplification (Yoder–Low–Chuang):** Standard Grover over-rotates if the number of marked targets $M$ is unknown ahead of time. Replacing the sharp $180^\circ$ phase flips with variable complex phases suppresses over-rotation completely so $P_w(k)$ stays monotonically above $1 - \delta^2$ even past $k^*$!

Check the table below when evaluating any industrial claim involving quantum search:

| Structural Scenario | Classical Complexity | Quantum Grover / AA Complexity | Practical Verdict |
| :--- | :--- | :--- | :--- |
| **Sorted CAD / Bolt Catalog ($N = 10^9$)** | $O(\log N) \approx 30$ steps | $O(\sqrt{N}) \approx 24{,}800$ coherent queries + QRAM | **Classical dominates** exponentially! |
| **Convex Structural Compliance ($\min \mathbf{u}^T\mathbf{K}\mathbf{u}$)** | $O(\sqrt{\kappa}\log(1/\epsilon))$ via PCG | Blind Grover ignores gradient slope entirely | **Classical AMG-PCG dominates** completely! |
| **Unstructured NP-Hard Constraint Verifier / SHA Preimage** | $O(N)$ brute-force checks | $O(\sqrt{N})$ coherent Toffoli circuit evaluations | **Genuine quadratic scaling**, though fault-tolerant wall-clock requires $N \gtrsim 2^{60}$ to outpace GPU clusters! |

---

## 4. Chapter Cheat Sheet & Common Pitfalls

| Concept | Core Formula | Mechanical Engineering Meaning |
| :--- | :--- | :--- |
| **Reversible Oracle** | $U_f\lvert x\rangle\lvert y\rangle = \lvert x\rangle\lvert y \oplus f(x)\rangle$ | Frictionless invertible logic + Bennett uncomputation of scratchpads |
| **Phase Kickback** | $U_f(\lvert x\rangle\lvert -\rangle) = (-1)^{f(x)}\lvert x\rangle\lvert -\rangle$ | Boolean indicator stamps phase sign onto control register |
| **Bernstein–Vazirani** | $f(x) = s\cdot x \pmod 2 \implies 1$ query returns $\lvert s\rangle$ | Recovering hidden $n$-bit coupling mask in one global pulse |
| **Grover Amplitude** | $P_w(k) = \sin^2((2k+1)\theta)$, $\sin\theta = 1/\sqrt{N}$ | Alternating mirror reflections rotating by $2\theta$ per step |
| **Optimal Stopping** | $k^* = \lfloor \frac{\pi}{4}\sqrt{N}\rfloor \implies O(\sqrt{N})$ | Stop near $90^\circ$ before rotation sweeps back down |

| Common Misconception | Reality Check |
| :--- | :--- |
| *"Grover gives exponential speedup for searching engineering catalogs."* | False! Grover is strictly **quadratic** ($O(\sqrt{N})$), slower than classical $O(\log N)$ indexed binary trees, and pays heavy fault-tolerant oracle depth + QRAM costs. |
| *"If 3 Grover iterations work well, 10 iterations work even better."* | Opposite! Grover rotates circularly; passing $\pi/2$ **drops** target probability (for $N=16$, $k=3$ hits $96.1\%$ while $k=4$ drops to $58.2\%$). |
| *"You can discard scratchpad qubits once $f(x)$ finishes."* | Never! Dirty orthogonal ancillas act as which-way detectors and destroy interference unless cleanly **uncomputed**. |
| *"Grover tries all answers simultaneously and just prints the winner."* | A measurement still collapses to 1 random shot; Grover reshapes destructive/constructive wave amplitudes slowly across $k^*$ steps. |

---

## 5. Self-Check Practice Problems

**Problem 1 (Bennett Uncomputation Check):** A reversible oracle computes $y = x_0 \land x_1$ using scratchpad qubit $a = 0$ via `CCX(x_0, x_1, a)`, applies `Z(a)`, and forgets to apply a second `CCX(x_0, x_1, a)`. Starting from $\frac{1}{2}\sum_{x\in\{0,1\}^2}\lvert x\rangle\lvert 0\rangle_a$, show why applying $H^{\otimes 2}$ on register $x$ fails to recover pure Grover/phase interference.
<details>
<summary>Show Step-by-Step Solution</summary>

1. Before uncomputing, the joint state is $\frac{1}{2}(\lvert 00\rangle\lvert 0\rangle_a + \lvert 01\rangle\lvert 0\rangle_a + \lvert 10\rangle\lvert 0\rangle_a - \lvert 11\rangle\lvert 1\rangle_a)$. Notice $\lvert 11\rangle$ sits entangled with $\lvert 1\rangle_a$, orthogonal to $\lvert 0\rangle_a$!
2. Tracing out the dirty ancilla collapses $\lvert 11\rangle$ away from the other three branches into a mixed state with $P(11) = 25\%$ regardless of further $x$-gates. Running the second `CCX(x_0, x_1, a)` restores $\lvert 0\rangle_a$ across all branches, keeping pure phase $-\lvert 11\rangle$ intact!

</details>

**Problem 2 (Grover Optimal Count & Angle):** For an unstructured catalog of size $N = 64$ ($n = 6$ qubits) with 1 marked item, calculate $\theta$ in degrees and find the optimal iteration count $k^*$ and exact success probability $P_w(k^*)$.
<details>
<summary>Show Step-by-Step Solution</summary>

1. $\sin\theta = 1/\sqrt{64} = 1/8 = 0.125 \implies \theta = \arcsin(0.125) \approx \mathbf{7.1808^\circ}$.
2. $k^* = \lfloor \frac{\pi}{4}\sqrt{64}\rfloor = \lfloor 2\pi \rfloor = \mathbf{6}$ iterations.
3. Total angle $(2(6)+1)\theta = 13 \times 7.1808^\circ = 93.350^\circ \implies P_w(6) = \sin^2(93.350^\circ) \approx \mathbf{99.66\%}$!

</details>

**Problem 3 (Multiple Marked Targets):** Suppose $M = 4$ out of $N = 64$ entries satisfy an engineering stress feasibility check. How does the initial angle $\theta$ change, and how many Grover iterations $k^*$ are now needed?
<details>
<summary>Show Step-by-Step Solution</summary>

1. With $M$ marked items out of $N$, initial overlap onto the marked subspace becomes $\sin\theta = \sqrt{M/N} = \sqrt{4/64} = 1/4 \implies \theta \approx 14.4775^\circ$.
2. Optimal iteration count shrinks cleanly by $\sqrt{M}$: $k^* = \lfloor \frac{\pi}{4}\sqrt{N/M}\rfloor = \lfloor \frac{\pi}{4}\cdot 4\rfloor = \mathbf{3}$ steps (with $96.13\%$ success)!

</details>

**Problem 4 (Algorithm Selection Trade-Off):** You want to find the minimum-mass feasible cross-section among $10^6$ truss designs stored in a classical sorted lookup table on disk. Should an engineer invest in Grover search for this task?
<details>
<summary>Show Step-by-Step Solution</summary>

1. **No!** A sorted classical table of $10^6$ designs takes at most $\lceil \log_2(10^6)\rceil = \mathbf{20}$ classical binary-search comparisons on an ordinary laptop, whereas blind unstructured Grover takes $\sim \frac{\pi}{4}\sqrt{10^6} \approx \mathbf{785}$ coherent oracle queries PLUS $10^6$-entry QRAM hardware loading.

</details>
