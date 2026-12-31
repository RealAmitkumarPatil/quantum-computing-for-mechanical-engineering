# Module 4, Lesson 2: Quantum Fourier Transform, Phase Estimation (QPE) & Shor's Algorithm

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 4 — Core Quantum Algorithms, Cryptography & Physical Hardware  
**Estimated Reading & Problem Time:** 75–90 minutes  
**University Alignment:** MIT 8.370 / 18.435, UC Berkeley CS 191, Stanford CS 269Q, Caltech Ph 219  
**Paired Interactive Lab:** `web/lesson_algo_02.html` (`QFT vs. FFT & QPE Dirichlet Phase Precision Lab`)

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Write the **Quantum Fourier Transform (QFT)** unitary transformation $\lvert j\rangle \mapsto \frac{1}{\sqrt{N}}\sum_{k=0}^{N-1} e^{2\pi i j k / N}\lvert k\rangle$, trace its product representation and $O(n^2)$ circuit decomposition (`H` + controlled-$R_k$ rotations + bit-reversal `SWAP`s), and match it to exact machine precision against classical `np.fft.ifft`.
2. State clearly **why QFT ($O(n^2)$ gates) does NOT speed up classical vibration FFTs ($O(n 2^n)$)**: classical vibration sensors need all $N = 2^n$ spectral peaks simultaneously, whereas QFT measurement collapses to 1 random frequency bin unless repeated $\Omega(2^n)$ shots!
3. Build **Quantum Phase Estimation (QPE)** step by step using $m$ counting qubits, controlled modular powers $U^{2^j}$, and inverse $\text{QFT}^\dagger$, distinguishing exact **dyadic phase recovery** ($\phi = 3/8 \implies 100\%$) from non-dyadic **Dirichlet spectral leakage** ($\phi = 1/3 \implies 68.78\%$ peak bin).
4. Explain how **Shor's Factoring Algorithm** converts integer factoring ($N = p q$) into **modular period finding** ($f(x) = a^x \bmod N$), extracts period $r$ from QPE + continued fractions, and assess realistic fault-tolerant RSA-2048 hardware costs (~20 million noisy physical qubits in ~8 hours per Gidney–Ekerå 2021; <1 million noisy physical qubits in <1 week per Gidney 2025).

---

## 0. Basic Algebra Warm-Up: Clock Rotations, Gear Ratios & Vernier Scales

Mechanical engineers run Fast Fourier Transforms (FFTs) every week to extract natural frequencies from accelerometer time signals: you feed $N$ time samples $x_0, \dots, x_{N-1}$ into a computer and receive $N$ frequency bins $X_0, \dots, X_{N-1}$.

Notice what the **Quantum Fourier Transform (QFT)** does on $n$ qubits ($N = 2^n$ basis amplitudes):

$$\text{QFT}_N \lvert j\rangle = \frac{1}{\sqrt{N}}\sum_{k=0}^{N-1} e^{2\pi i j k / N} \lvert k\rangle$$

Notice the phase factor $\omega_N = e^{2\pi i / N}$! On an $N = 8$-hour clock face, advancing by $\omega_8 = e^{2\pi i / 8}$ steps by $45^\circ = \frac{1}{8}$ of a circle, and raising to integer power $jk$ winds smoothly around the complex unit circle.

### 0.1 Worked Example 1: Exact $N = 4$ ($2$-Qubit) QFT Matrix & Inverse Symmetry

For $n = 2$ qubits ($N = 4$), the primitive 4th root of unity is $\omega_4 = e^{2\pi i / 4} = i$. Compute the $4\times 4$ QFT matrix entry $(k, j)$ via $\frac{1}{2} i^{j k}$:

$$F_4 = \frac{1}{2}\begin{bmatrix} 1 & 1 & 1 & 1 \\ 1 & i & -1 & -i \\ 1 & -1 & 1 & -1 \\ 1 & -i & -1 & i \end{bmatrix}$$

Test it on basis vector $\lvert 1\rangle = [0, 1, 0, 0]^T$ (column 1):

$$F_4\lvert 1\rangle = \frac{1}{2}\big(\lvert 0\rangle + i\lvert 1\rangle - \lvert 2\rangle - i\lvert 3\rangle\big) = \frac{1}{\sqrt{2}}(\lvert 0\rangle - \lvert 1\rangle) \otimes \frac{1}{\sqrt{2}}(\lvert 0\rangle + i\lvert 1\rangle)$$

Look carefully at that factored product on the right!! Even though $F_4\lvert 1\rangle$ is spread across all 4 basis strings, **every computational basis input $\lvert j\rangle$ exits the QFT as a completely unentangled single-qubit product state!**

Check Column $j = 1$ ($\lvert 01\rangle$, so $j_1 = 0, j_2 = 1$) against the general **binary-fraction product factorization**—where $0.j_2 = \frac{j_2}{2} = \frac{1}{2}$ and $0.j_1 j_2 = \frac{j_1}{2} + \frac{j_2}{4} = \frac{1}{4}$, matching $\frac{1}{\sqrt{2}}(\lvert 0\rangle - \lvert 1\rangle) \otimes \frac{1}{\sqrt{2}}(\lvert 0\rangle + i\lvert 1\rangle)$ identically:

$$\text{QFT}_N\lvert j_1 j_2\dots j_n\rangle = \frac{\big(\lvert 0\rangle + e^{2\pi i (0.j_n)}\lvert 1\rangle\big)}{\sqrt{2}} \otimes \frac{\big(\lvert 0\rangle + e^{2\pi i (0.j_{n-1} j_n)}\lvert 1\rangle\big)}{\sqrt{2}} \otimes \dots \otimes \frac{\big(\lvert 0\rangle + e^{2\pi i (0.j_1\dots j_n)}\lvert 1\rangle\big)}{\sqrt{2}}$$

Because each qubit needs 1 Hadamard (`H`) plus controlled-$R_k$ phase rotations ($\text{diag}(1, e^{2\pi i / 2^k})$) from less significant qubits—followed by `SWAP`s to reverse qubit order—the total gate count is just:

$$n\text{ Hadamards} + \frac{n(n-1)}{2}\text{ Controlled Phases} + \left\lfloor\frac{n}{2}\right\rfloor\text{ SWAPs} = \mathbf{O(n^2)}$$

*(For $n = 3$ qubits in Project 2B's `build_qft_circuit`, exact Qiskit gate count is $3\text{ H} + 3\text{ CP} + 1\text{ SWAP} = \mathbf{7\text{ gates}}$, matching `np.fft.ifft(..., norm="ortho")` to $1.76 \times 10^{-16}$!)*

---

## 1. Honest Engineering Reality: Why QFT Does NOT Replace Classical Mechanical FFTs

Stop right here and debunk the single biggest hype myth in quantum engineering headlines: *"Because QFT takes $O(n^2) = O((\log N)^2)$ gates while classical FFT takes $O(N\log N) = O(n 2^n)$ flops, quantum computers will run vibration FFTs exponentially faster!"*

Look closely at what happens when you compare **data access** and **readout**:
1. **State Loading Wall:** To run QFT on $N = 10^6$ accelerometer samples $x_j$ from a rotating gearbox, you must first load all $10^6$ floats into quantum amplitudes $\sum_j x_j\lvert j\rangle$—costing $\Omega(N)$ time unless data is generated inside a compact quantum circuit!
2. **Readout Wall (Projective Collapse):** After QFT finishes in $O(n^2)$ gates, measuring all $n$ qubits returns **1 single frequency bin index $k$** randomly weighted by $\lvert X_k\rvert^2$! Recovering all $N$ frequency spectrum bins or small harmonics requires $\Omega(N)$ repetitions—erasing the exponential speedup completely!

**Where QFT *IS* Transformative:** Inside algorithms like **Phase Estimation (QPE)**, **Shor's Period Finding**, and **HHL** where a single dominant **hidden eigenphase or period** carries high probability and can be read out cleanly in **one or a few shots**!

---

## 2. Quantum Phase Estimation (QPE): The Vernier Eigenvalue Clock

In Lesson 5.2 (HHL) and quantum chemistry, we are given a unitary matrix $U$ and an unknown eigenstate $\lvert\psi\rangle$ satisfying:

$$U\lvert\psi\rangle = e^{2\pi i \phi}\lvert\psi\rangle, \qquad \phi \in [0, 1)$$

How do we extract the continuous phase $\phi$ onto $m$ classical digital bits? **Kitaev / Cleve–Ekert Quantum Phase Estimation** works like an $m$-dial **binary gear-ratio vernier clock**:

1. **Superpose $m$ Counting Qubits:** Prepare $\lvert +\rangle^{\otimes m} \otimes \lvert\psi\rangle$.
2. **Apply Controlled Powers $U^{2^j}$ ($j = 0, \dots, m-1$):** By **Phase Kickback** from Lesson 4.1, whenever counting qubit $j$ is $\lvert 1\rangle$, applying $U^{2^j}$ to $\lvert\psi\rangle$ kicks $(e^{2\pi i \phi})^{2^j} = e^{2\pi i (2^j \phi)}$ backward onto counting qubit $j$!
   - Qubit $m-1$ controls $U^{2^{m-1}}$ (fastest spinning gear—resolves the least significant fractional bit $0.\phi_m$!).
   - Qubit $0$ controls $U^{2^0} = U$ (slowest gear—resolves $0.\phi_1$!).
   Combined across all $m$ counting qubits, the state becomes **identically**:
   $$\frac{1}{\sqrt{2^m}}\sum_{x=0}^{2^m - 1} e^{2\pi i \phi x}\lvert x\rangle \otimes \lvert\psi\rangle$$
3. **Apply Inverse $\text{QFT}^\dagger$ to Counting Register:** Look at that sum! It is the **exact QFT of phase $\phi$**! Running $\text{QFT}^\dagger$ collapses the frequency spectrum right onto binary integer $k \approx 2^m \phi$ with Dirichlet-kernel probability:

$$P(k) = \frac{1}{2^{2m}} \left\lvert \sum_{x=0}^{2^m - 1} e^{2\pi i (\phi - k/2^m)x} \right\rvert^2 = \frac{\sin^2\!\big(\pi (2^m \phi - k)\big)}{2^{2m}\sin^2\!\big(\pi(\phi - k/2^m)\big)}$$

### 2.1 Worked Example 2 & 3: Exact Dyadic ($\phi = 3/8$) vs. Non-Dyadic ($\phi = 1/3$) Leakage

Verify both regimes in Project 2B (`simulate_qpe_phase`) with $m = 3$ counting qubits ($2^m = 8$ bins):

**Worked Example 2 (Exact Binary Fraction $\phi = \frac{3}{8} = 0.011_2$):**
Because $2^3 \phi = 3$ is an **exact integer**, the phase matches bin $k = 3$ cleanly:
$$P(3) = \mathbf{1.0000} \quad (100.0\%\text{ in bin } 011_2 \implies \hat{\phi} = 3/8 = 0.375)$$
Every other bin $k \neq 3$ receives exact destructive interference $P(k) = 0$!

**Worked Example 3 (Non-Dyadic Phase $\phi = \frac{1}{3} \approx 0.3333$):**
No 3-bit integer equals $8/3 = 2.6667$, so spectral leakage spreads weight across neighboring bins! Evaluate the exact Dirichlet formula for nearest bin $k = 3$ ($\hat{\phi} = 0.375$, difference $\phi - 3/8 = -1/24$):

$$P(3) = \frac{\sin^2(\pi \cdot (-1/3))}{64\sin^2(-\pi/24)} = \frac{0.75}{64 \times 0.017037} \approx \mathbf{0.6878} \quad (68.78\%)$$

Neighbor bin $k = 2$ ($\hat{\phi} = 0.250$, residual $\phi - 2/8 = 1/12$) captures $P(2) = \frac{\sin^2(2\pi/3)}{64\sin^2(\pi/12)} \approx \mathbf{17.49\%}$. Notice the **standard QPE precision bound** (**MIT 8.370** / **Nielsen–Chuang**): to read $\phi$ to **$t$ accurate bits** with success probability at least $1 - \epsilon$, allocate:

$$m = t + \left\lceil \log_2\!\left(2 + \frac{1}{2\epsilon}\right)\right\rceil$$

- High precision $\delta \ll 1$ pushes circuit depth linearly in $1/\delta$ (QSVT in Module 5, Lesson 5.3 removes the QPE register and achieves error $\varepsilon$ in matrix functions such as inversion at polynomial degree $O(\kappa \log(\kappa/\varepsilon))$—logarithmic in $1/\varepsilon$, near-linear in $\kappa$; optimal $O(\kappa \log(1/\varepsilon))$ query cost is due to Costa et al., 2022, and naive AA on QSVT adds an extra $O(\kappa)$ factor—where $\varepsilon$ is matrix-function approximation error, distinct from the QPE failure probability above, whereas resolving an unknown eigenphase to additive precision $\delta$ still requires $\Omega(1/\delta)$ total $U$-evolution by the Heisenberg limit).

---

## 3. Shor's Order-Finding & Factoring Algorithm

Why did **Peter Shor (1994)** ignite modern quantum computing? Because public-key RSA encryption protecting online banking and HTTPS relies on the classical hardness of factoring a huge $L$-bit composite integer $N = p \cdot q$ (sub-exponential $O(e^{c L^{1/3}})$ classically vs. $O(L^3)$ quantum!).

Look at **Shor's reduction** from factoring to modular period finding (**UC Berkeley CS 191**, **Caltech Ph 219**):
1. Pick a random integer $a < N$ coprime to $N$ ($\text{gcd}(a, N) = 1$, otherwise $\text{gcd}$ already factored $N$!).
2. Consider the periodic modular exponentiation sequence:
   $$f(x) = a^x \bmod N, \qquad f(x + r) = f(x)$$
   Notice that because modular multiplication $U_a\lvert y\rangle = \lvert a y \bmod N\rangle$ is reversible whenever $\text{gcd}(a, N) = 1$, its eigenvalues are exact $r$-th roots of unity $e^{2\pi i s / r}$ ($s = 0, \dots, r-1$)!
3. Run QPE on $U_a$ (initialized on $\lvert 1\rangle$—because $\lvert 1\rangle = \frac{1}{\sqrt{r}}\sum_{s=0}^{r-1}\lvert u_s\rangle$ is automatically an exact equal superposition of all $r$ eigenstates, QPE needs **zero prior knowledge of $r$** and randomly samples one harmonic $s/r$ cleanly!). Measuring the counting register yields an integer $k$ close to $2^m \frac{s}{r}$.
4. Run the fast classical **Continued Fractions algorithm** (repeating integer-floor division + inversion steps to generate the closest rational convergent $p_n/q_n$) on $k / 2^m$ to recover fraction $s/r$, extracting period $r$.
5. Whenever $r$ is **even** AND $a^{r/2} ≢ -1 \pmod N$:
   $$(a^{r/2} - 1)(a^{r/2} + 1) \equiv a^r - 1 \equiv 0 \pmod N \implies \text{factors } = \mathbf{\text{gcd}(a^{r/2} \pm 1,\, N)}$$

### 3.1 Worked Example 4: Factoring $N = 15$ by Hand (Period $r = 4$)

Walk through the classic textbook demonstration ($N = 15$, random base $a = 7$, $\text{gcd}(7, 15) = 1$):
1. Compute modular powers $7^x \bmod 15$:
   - $x=0: 7^0 = \mathbf{1}$
   - $x=1: 7^1 = \mathbf{7}$
   - $x=2: 7^2 = 49 \equiv \mathbf{4}$ ($49 = 3\times 15 + 4$)
   - $x=3: 7^3 = 7 \cdot 7^2 \equiv 7\cdot 4 = 28 \equiv \mathbf{13}$ ($28 = 15 + 13$)
   - $x=4: 7^4 = 7 \cdot 7^3 \equiv 7\cdot 13 = 91 \equiv \mathbf{1}$ ($91 = 6\times 15 + 1$)!
   Period is **$r = 4$**.
2. Suppose an $m=4$ ($2^4 = 16$) QPE circuit measures $k = 12$, giving rational phase $12/16 = 3/4 \implies$ denominator reads period **$r = 4$**!
3. Check factoring conditions: $r = 4$ is even, and $a^{r/2} = 7^2 = 49 \equiv 4 ≢ -1 \pmod{15}$.
4. Compute Euclidean greatest common divisors:
   $$\text{gcd}(7^2 - 1,\, 15) = \text{gcd}(48,\, 15) = \mathbf{3}, \qquad \text{gcd}(7^2 + 1,\, 15) = \text{gcd}(50,\, 15) = \mathbf{5}$$
   $15 = 3 \times 5$ factored cleanly!

### 3.2 Honest Cryptographic & Mechanical Reality Check

Does Shor's algorithm factor RSA-2048 keys on today's NISQ hardware? **Nowhere close!**
- **Record Hardware Runs vs. RSA-2048:** Even factoring $N = 21$ on physical qubits required pre-compiled shortcuts. Under standard superconducting surface-code assumptions ($10^{-3}$ physical gate error, $1\,\mu\text{s}$ cycle time, $10\,\mu\text{s}$ classical reaction time), general-purpose fault-tolerant RSA-2048 factoring (**Gidney & Ekerå, 2021**) requires roughly **~20 million noisy physical qubits** for **~8 hours** using $3n + 0.002n\log_2 n \approx 6{,}189$ logical qubits (for modulus bit length $n = 2048$, compared with ~4,098–4,099 logical qubits in older $2n+2 / 2n+3$ space-minimized circuits). Using the same hardware assumptions plus approximate residue arithmetic, yoked surface codes, and magic state cultivation, **Gidney (2025)** lowered this estimate to **under 1 million noisy physical qubits** running for **under 1 week**.
- **Zero Impact on Finite Element Acceleration:** Shor's algorithm relies on special cyclic group structure ($\mathbb{Z}_N^\times$); mechanical engineering continuum PDEs ($\mathbf{K}\mathbf{u}=\mathbf{f}$ or Navier–Stokes) do not hide modular periods for Shor to exploit!

### 3.3 Iterative QPE (Single-Ancilla Kitaev Readout) & Eigenenergy Applications

Look at a practical circuit-compression trick taught in **MIT 8.370** and **Stanford CS 269Q**: do you actually *need* $m = 11$ wide counting qubits alongside your target molecule or FEA stiffness register?

**Kitaev's Iterative QPE** replaces all $m$ counting qubits with **1 single reusable ancilla qubit**, extracting binary digits of $\phi = 0.\phi_1\phi_2\dots\phi_m$ **backward one bit at a time** from least significant ($\phi_m$) to most significant ($\phi_1$)!
- **Step 1 (LSB $\phi_m$):** Apply $H$, controlled-$U^{2^{m-1}}$, rotate away zero prior fractional phase, $H$, measure classical bit $b_m$.
- **Step $k$ (Higher Bits):** Apply $H$, controlled-$U^{2^{m-k}}$, cancel the already-measured tail $0.0b_{m-k+2}\dots b_m$ using a classical software-conditioned single-qubit $R_Z$ rotation, $H$, measure $b_{m-k+1}$!

Iterative QPE cuts qubit width drastically (saving $m - 1$ expensive error-corrected registers) while preserving the identical $O(1/\delta)$ sequential $U$-power depth—and still serves as a workhorse inside fault-tolerant molecular ground-state chemistry ($U = e^{-i\hat{H}\tau}$, where $\phi = -E_j\tau / (2\pi\hbar)$ yields ground-state energy $E_0$ to sub-millihartree accuracy, i.e., $< 0.001$ atomic Hartree energy units!) and early HHL prototypes. Meanwhile, **Iterative Classical FFT vs. QPE** reinforces the exact engineering boundary: whenever you seek **one scalar eigenphase** generated by an operator exponential $e^{-i\hat{H}t}$ acting on a prepared eigenstate, QPE delivers logarithmic spatial registers and polynomial frequency accuracy; whenever you seek **all $N$ vibration amplitudes** of an arbitrary time signal, classical NumPy/GPU FFT wins cleanly.

---

## 4. Chapter Cheat Sheet & Common Pitfalls

| Concept | Core Formula | Mechanical Engineering Meaning |
| :--- | :--- | :--- |
| **QFT Definition** | $\text{QFT}\lvert j\rangle = \frac{1}{\sqrt{N}}\sum_k e^{2\pi i jk/N}\lvert k\rangle$ | Unitary spectral transform in $O(n^2)$ gates |
| **QFT vs. FFT Readout** | $O(n^2)$ gates vs. $\Omega(2^n)$ full-spectrum reads | Cannot replace classical FFT for multi-peak vibration spectra |
| **QPE Precision** | $m = t + \lceil\log_2(2 + \frac{1}{2\epsilon})\rceil$ | Binary vernier gear-ratio clock resolving $e^{2\pi i\phi}$ |
| **Dirichlet Peak** | $P(k) = \frac{\sin^2(\pi(2^m\phi - k))}{2^{2m}\sin^2(\pi(\phi - k/2^m))}$ | Exact $1.000$ on dyadic fractions; spreads around nearest bin otherwise |
| **Shor Period Trick** | $a^r \equiv 1 \pmod N \implies \text{gcd}(a^{r/2}\pm 1, N)$ | Extracts hidden group period via QPE + continued fractions |

| Common Misconception | Reality Check |
| :--- | :--- |
| *"QFT makes general signal-processing vibration FFTs exponentially faster."* | False! Measuring QFT outputs 1 single random bin; loading $N$ samples + reading $N$ frequencies still takes $\Omega(N)$. |
| *"QPE always returns the exact phase on a single shot."* | Only when $\phi = k/2^m$ is an exact dyadic fraction! Arbitrary $\phi$ exhibits Dirichlet spectral leakage unless extra precision ancillas are added. |
| *"Shor's algorithm works for speeding up any optimization or FEA problem."* | Never! Shor exploits cyclic modular arithmetic order-finding—completely separate from structural mechanics. |
| *"Today's 100-qubit chips can factor RSA-2048."* | False! Compiled fault-tolerant RSA-2048 estimates ($10^{-3}$ gate error, $1\,\mu\text{s}$ cycle, $10\,\mu\text{s}$ reaction time) stand at ~20 million noisy physical qubits for ~8 hours (Gidney–Ekerå, 2021), reduced to <1 million noisy physical qubits in <1 week (Gidney, 2025). |

---

## 5. Self-Check Practice Problems

**Problem 1 (QFT Gate Count & Matrix):** How many Hadamard (`H`), controlled-phase (`CP`), and `SWAP` gates does our explicit QFT circuit use on $n = 5$ qubits? Also evaluate $F_4\lvert 2\rangle$ directly from the $4\times 4$ QFT matrix.
<details>
<summary>Show Step-by-Step Solution</summary>

1. Gates for $n=5$: $5$ Hadamards $+ \frac{5(4)}{2} = 10$ controlled-phase gates $+ \lfloor 5/2\rfloor = 2$ SWAPs $= \mathbf{17\text{ gates}}$ total.
2. Reading column $j=2$ of $F_4$: $F_4\lvert 2\rangle = \frac{1}{2}(\lvert 0\rangle - \lvert 1\rangle + \lvert 2\rangle - \lvert 3\rangle) = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle) \otimes \frac{1}{\sqrt{2}}(\lvert 0\rangle - \lvert 1\rangle) = \lvert +\rangle \otimes \lvert -\rangle$!

</details>

**Problem 2 (QPE Allocation Budget):** You need $t = 8$ bits of phase precision ($\delta = 2^{-8} \approx 0.0039$) with at least $90\%$ success probability ($\epsilon = 0.10$). Using $m = t + \lceil\log_2(2 + \frac{1}{2\epsilon})\rceil$, how many total counting qubits $m$ are required?
<details>
<summary>Show Step-by-Step Solution</summary>

1. Evaluate $2 + \frac{1}{2(0.10)} = 2 + 5 = 7$. Since $\log_2(7) \approx 2.807$, $\lceil 2.807\rceil = 3$ extra guard qubits.
2. Total counting qubits: $m = 8 + 3 = \mathbf{11\text{ counting qubits}}$ (requiring controlled-$U^{1024}$ in the deepest stage!).

</details>

**Problem 3 (Dirichlet Spectral Leakage):** Suppose a $m = 2$-qubit QPE circuit ($2^2 = 4$ bins) measures eigenphase $\phi = 1/8 = 0.125$ (halfway between bin $0$ and bin $1$). Using the Dirichlet formula, compute $P(0)$ and $P(1)$.
<details>
<summary>Show Step-by-Step Solution</summary>

1. For $k=0$ ($\phi - 0 = 1/8$), $\sin^2(\pi/8) = \frac{1 - \cos(\pi/4)}{2} = \frac{2-\sqrt{2}}{4} \approx 0.14645$, giving $P(0) = \frac{\sin^2(\pi/2)}{16\sin^2(\pi/8)} = \frac{1}{16 \times 0.14645} \approx \mathbf{42.68\%}$.
2. By symmetry at $k=1$ ($\phi - 1/4 = -1/8$), $P(1) = P(0) \approx \mathbf{42.68\%}$, while bins $2$ and $3$ split the remaining tails ($\frac{1}{16\sin^2(3\pi/8)} \approx \mathbf{7.32\%}$ each): $2(42.68\% + 7.32\%) = \mathbf{100.00\%}$.

</details>

**Problem 4 (Shor's Factoring Arithmetic):** Factor $N = 21$ using base $a = 2$ by finding the period $r$ of $2^x \bmod 21$ and computing $\text{gcd}(2^{r/2} \pm 1,\, 21)$.
<details>
<summary>Show Step-by-Step Solution</summary>

1. Compute powers of $2 \bmod 21$: $2^1=2,\, 2^2=4,\, 2^3=8,\, 2^4=16,\, 2^5=32 \equiv 11,\, 2^6 = 2\cdot 2^5 \equiv 2\cdot 11 = 22 \equiv \mathbf{1} \pmod{21}$! So period is **$r = 6$**.
2. Since $r = 6$ is even and $2^3 = 8 ≢ -1 \pmod{21}$, evaluate $\text{gcd}(8 - 1, 21) = \text{gcd}(7, 21) = \mathbf{7}$ and $\text{gcd}(8 + 1, 21) = \text{gcd}(9, 21) = \mathbf{3}$, factoring $21 = 3 \times 7$!

</details>
