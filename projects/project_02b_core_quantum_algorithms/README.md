# Project 2B — Core Quantum Algorithms: Grover Search, QFT vs. FFT, QPE & BB84 QKD

**Module:** 4 — Core Quantum Algorithms, Cryptography & Physical Hardware (`curriculum/module_02b_core_algorithms/`)  
**University Benchmarks:** MIT 8.370 / 18.435, UC Berkeley CS 191, Stanford CS 269Q, Caltech Ph 219, DelftX / TU Delft QIST4310

---

## Engineering Overview

This project provides exact NumPy + Qiskit `Statevector` / `StatevectorSampler` verification for the four flagship primitives of quantum algorithms and quantum cryptography:

1. **Grover's Unstructured Search & 2D Reflection Amplitude Amplification (`N = 8, 16`):**
   - Verifies the exact closed-form amplification formula $P_w(k) = \sin^2\!\big((2k+1)\theta\big)$ where $\sin\theta = 1/\sqrt{N}$ against full Qiskit Oracle + Diffuser circuits.
   - Demonstrates both the quadratic $O(\sqrt{N})$ peak ($k^* = \lfloor \frac{\pi}{4}\sqrt{N}\rfloor$) AND **over-rotation decay** past $k^*$, plus why BBBV optimality beats classical brute force only when no gradient or tree structure exists.
2. **Quantum Fourier Transform (QFT) vs. Classical FFT:**
   - Constructs an explicit recursive Hadamard + controlled-$R_k$ QFT circuit on $n$ qubits ($O(n^2)$ gates) and proves exact statevector equality ($\ell_\infty < 10^{-12}$) against `np.fft.ifft(..., norm="ortho")`.
   - Quantifies the **readout wall**: extracting all $N = 2^n$ vibration spectrum amplitudes from QFT still costs $\Omega(2^n)$ measurement shots.
3. **Quantum Phase Estimation (QPE) — Dyadic vs. Spectral Leakage:**
   - Demonstrates $100\%$ single-bin accuracy for exact dyadic phases ($\phi = 3/8 = 0.011_2$ on $m=3$ counting qubits) vs. **Dirichlet-kernel spectral leakage** for non-dyadic phases ($\phi = 1/3$).
4. **BB84 Quantum Key Distribution & Intercept-Resend Eavesdropper QBER:**
   - Simulates Alice/Bob random $Z/X$ basis preparation, sifting ($\sim 50\%$ key retention), and Eve's intercept-resend disturbance proving exact convergence to **$25\%$ QBER** (crossing the $11\%$ Shor–Preskill security abort threshold).

---

## Quickstart & Verification
```powershell
python projects/project_02b_core_quantum_algorithms/simulation.py --plots
pytest -v projects/project_02b_core_quantum_algorithms/test_simulation.py
```
