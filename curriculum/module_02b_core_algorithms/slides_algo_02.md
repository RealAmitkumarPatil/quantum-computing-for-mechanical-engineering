---
marp: true
theme: default
paginate: true
math: katex
---

# Module 4, Lesson 4.2: QFT, Phase Estimation (QPE) & Shor's Algorithm
**MIT 8.370 · UC Berkeley CS 191 · Stanford CS 269Q · Caltech Ph 219**
*O(n²) spectral circuits, FFT readout reality, vernier QPE clocks, and period finding*

---

## Slide 1: Basic Algebra Warm-Up — Roots of Unity & Clock Phases
- Quantum Fourier Transform: $|j\rangle \mapsto \frac{1}{\sqrt{N}}\sum_{k=0}^{N-1} e^{2\pi i j k/N}|k\rangle$
- Unit-circle clock step $\omega_N = e^{2\pi i/N}$ rotates phase around $N$ ticks
- $N = 2^n$ exponential basis handled inside $n$ physical qubits!

---

## Slide 2: Worked Example 1 — $N=4$ QFT Factorizes Cleanly
- Matrix $F_4 = \frac{1}{2}[i^{jk}]$ maps $|1\rangle \mapsto \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle) \otimes \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle)$
- Every computational basis input exits **unentangled**!
- Circuit uses only $n$ Hadamards + $\frac{n(n-1)}{2}$ CP + $\lfloor n/2\rfloor$ SWAPs = **$O(n^2)$ gates**

---

## Slide 3: Exact QFT Verification vs. Classical FFT (Project 2B)
- Explicit 3-qubit Qiskit QFT uses just 7 gates
- Matches `np.fft.ifft(..., norm="ortho")` to **$1.76 \times 10^{-16}$**!
- Exact inverse $\text{QFT}^\dagger$ restores state to machine precision

---

## Slide 4: Honest Engineering Reality — The Vibration FFT Myth
- Why doesn't $O(n^2)$ QFT replace classical $O(n 2^n)$ mechanical vibration FFTs?
- **Loading wall:** Putting $10^6$ time samples into amplitudes costs $\Omega(N)$
- **Readout wall:** Single shot returns 1 random frequency bin—reading all $N$ peaks costs $\Omega(N)$ shots!

---

## Slide 5: Quantum Phase Estimation (QPE) — Vernier Gear Clock
- Target eigenstate: $U|\psi\rangle = e^{2\pi i \phi}|\psi\rangle$ ($\phi \in [0, 1)$)
- Controlled-$U^{2^j}$ stamps $\frac{1}{\sqrt{2^m}}\sum_x e^{2\pi i \phi x}|x\rangle$ via Phase Kickback
- Apply $\text{QFT}^\dagger$ to collapse onto bin $k \approx 2^m\phi$

---

## Slide 6: Worked Example 2 — Exact Dyadic Phase ($\phi = 3/8$)
- With $m = 3$ counting qubits ($2^3 = 8$ bins), $\phi = 3/8 = 0.011_2$ matches integer $k = 3$
- Destructive cancellation zeros every other bin: $P(3) = \mathbf{1.0000}$ ($100\%$) on Shot 1!

---

## Slide 7: Worked Example 3 — Non-Dyadic Dirichlet Leakage ($\phi = 1/3$)
- $8/3 = 2.667$ sits between bins $2$ and $3$
- Closed-form Dirichlet peak: $P(3) = \mathbf{68.78\%}$ ($\hat{\phi}=0.375$), $P(2) \approx \mathbf{17.49\%}$
- Extra guard bits: $m = t + \lceil\log_2(2 + \frac{1}{2\epsilon})\rceil$ (depth still grows $O(1/\delta)$)

---

## Slide 8: Shor's Algorithm — Factoring as Period Finding
- Map composite $N = pq$ to periodic modular sequence $f(x) = a^x \bmod N$
- Eigenvalues of modular multiplier $U_a$ are $r$-th roots of unity $e^{2\pi i s/r}$
- QPE + Continued Fractions recovers period $r$ cleanly

---

## Slide 9: Worked Example 4 — Factoring $N = 15$ with $a = 7$
- Powers $7^x \bmod 15$: $1, 7, 4, 13, 1 \implies r = 4$ (even, $7^2 \equiv 4 \not\equiv -1$)
- QPE reading $12/16 = 3/4$ extracts denominator $r = 4$
- $\text{gcd}(7^2 - 1, 15) = \mathbf{3}$, $\text{gcd}(7^2 + 1, 15) = \mathbf{5} \implies 15 = 3 \times 5$!

---

## Slide 10: Cryptographic Scale vs. Hardware Reality
- Fault-tolerant RSA-2048 estimates ($10^{-3}$ gate error, $1\,\mu\text{s}$ cycle, $10\,\mu\text{s}$ reaction time): ~**20M noisy physical qubits / ~8 h** (Gidney–Ekerå 2021), reduced to **<1M / <1 week** (Gidney 2025)
- NISQ hardware cannot run full Shor; Post-Quantum Cryptography (ML-KEM/lattice crypto) defends classically
- FEA/CFD lacks modular cyclic periods for Shor

---

## Slide 11: Interactive QPE Dirichlet Precision Lab
- Adjust eigenphase $\phi \in [0, 1)$ and counting qubits $m \in \{2..6\}$
- Watch exact dyadic spikes vs. Dirichlet spectral leakage live in `web/lesson_algo_02.html`!

---

## Slide 12: Four QFT/QPE Pitfalls
- QFT never emits all $2^n$ FFT bins at once
- Arbitrary $\phi$ leaks across Dirichlet neighbors unless $m$ includes guard bits
- High precision $\delta$ costs $O(1/\delta)$ controlled-$U$ depth ($\Omega(1/\delta)$ Heisenberg limit; QSVT in Module 5 targets matrix-function approximation error $\varepsilon$ at polynomial degree $O(\kappa \log(\kappa/\varepsilon))$—near-linear in $\kappa$, logarithmic in $1/\varepsilon$—rather than beating phase-resolution bounds!)

---

## Slide 13: Summary, Quiz 4.2 & Path to Cryptography / Hardware
- QFT ($O(n^2)$), QPE vernier clocks, and Shor period finding mastered
- Next: Quiz 4.2, then **Lesson 4.3**: BB84 Quantum Cryptography & Physical Qubit Hardware!
