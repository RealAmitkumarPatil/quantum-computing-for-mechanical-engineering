# Project 3B — Quantum Scientific Computing: Trotter–Suzuki Simulation, LCU Block Encoding & QSVT

**Module:** 5 — Scientific Computing & Mechanical Engineering Quantum Algorithms (`curriculum/module_03_me_algorithms/`)  
**University Benchmarks:** UC Berkeley Math 275 (Lin Lin), MIT 8.370 / 18.435, Stanford CS 269Q, Caltech ACM 221 / Gilyén et al. (STOC 2019)

---

## Engineering Overview

This numerical benchmark suite implements and verifies the two algorithmic foundations of modern **quantum scientific computing** (bridging Lessons 5.1 & 5.3 with Lesson 5.2 HHL):

1. **Hamiltonian Simulation & Trotter–Suzuki Operator Splitting (`simulation.py`):**
   - Compares **1st-order Lie–Trotter** ($S_1(\Delta t) = e^{-iH_A\Delta t}e^{-iH_B\Delta t}$, global error $O(\Delta t) = O(t^2/r)$) against **2nd-order symmetric Strang–Suzuki** ($S_2(\Delta t) = e^{-iH_A\Delta t/2}e^{-iH_B\Delta t}e^{-iH_A\Delta t/2}$, global error $O(\Delta t^2) = O(t^3/r^2)$) on non-commuting Hamiltonians $[H_A, H_B] \neq 0$, cross-checked against exact `scipy.linalg.expm` and Qiskit `Statevector`.
   - Verifies empirical log-log convergence slopes ($\sim 1.0$ vs. $\sim 2.0$) and strict discrete unitarity ($\lVert U^\dagger U - I\rVert < 10^{-12}$).
2. **Explicit 2-Qubit LCU Block Encoding + QSVT Matrix Inversion (`K = 3I - X`):**
   - Builds the explicit `PREPARE` ($R_y(2\arccos\sqrt{3}/2)$) + `SELECT` ($C-(-X)$) + `PREPARE†` LCU circuit encoding $K/\alpha = (3I - X)/4$ directly into the top-left $\lvert 0\rangle_a\langle 0\rvert_a$ block of a unitary $4\times 4$ matrix in Qiskit, verified to $< 10^{-12}$.
   - Evaluates odd Chebyshev polynomial approximations $P_d(x)$ to $c_{\min}/x$ on $[1/\kappa, 1]$ and contrasts QSVT's leading degree scale $\kappa \ln(1/\epsilon)$ (full degree $O(\kappa \log(\kappa/\epsilon))$, with naive-AA $O(\kappa)$ overhead unless VTAA or Costa et al. 2022 adiabatic filtering is used; post-HHL `1/ε → polylog(1/ε)` originated in Childs–Kothari–Somma 2017) against HHL's $O(\kappa^2/\epsilon)$ baseline.

---

## Quickstart & Verification
```powershell
python projects/project_03b_trotter_qsvt_scientific_computing/simulation.py --plots
pytest -v projects/project_03b_trotter_qsvt_scientific_computing/test_simulation.py
```
