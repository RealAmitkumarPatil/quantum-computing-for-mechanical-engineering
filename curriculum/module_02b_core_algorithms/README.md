# Module 4: Core Quantum Algorithms, Cryptography & Physical Hardware

**University Alignment:** MIT 8.370 / 18.435, UC Berkeley CS 191 / Physics C191, Stanford CS 269Q, Caltech Ph 219, TU Delft (QIST4310/4320 & DelftX QuTech MOOCs)  
**Paired Numerical Suite:** `projects/project_02b_core_quantum_algorithms/`

---

## Module Overview

Before applying quantum computing to finite element solvers (HHL, VQE) or discrete structural sizing (QAOA), mechanical and systems engineers need complete command of the **core algorithmic engines** that make quantum computers work—and the physical cryogenic/vacuum hardware that executes them:

1. **Lesson 4.1 (`lesson_01_phase_kickback_dj_grover.md` / `web/lesson_algo_01.html`):** Reversible classical computing & Landauer uncomputation, Phase Kickback, Deutsch–Jozsa & Bernstein–Vazirani, Grover's $O(\sqrt{N})$ geometric reflection proof, over-rotation pitfalls, and the BBBV lower bound.
2. **Lesson 4.2 (`lesson_02_qft_qpe_shor.md` / `web/lesson_algo_02.html`):** Quantum Fourier Transform ($O(n^2)$ circuit vs. $O(n 2^n)$ FFT readout limits), Quantum Phase Estimation (QPE) dyadic precision vs. Dirichlet leakage, and Shor's order-finding via continued fractions & Gidney–Ekerå (2021) / Gidney (2025) fault-tolerant qubit budgets.
3. **Lesson 4.3 (`lesson_03_bb84_qkd_and_qubit_hardware.md` / `web/lesson_algo_03.html`):** BB84 Quantum Key Distribution (No-Cloning & 25% intercept-resend QBER signature), post-quantum cryptography, and physical qubit engineering across superconducting transmons (`15 mK` dilution cryostats), trapped ions, neutral atoms, silicon spins, and photonics.
