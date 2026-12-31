# Module 5: Scientific Computing & Mechanical Engineering Quantum Algorithms

**University Alignment:** UC Berkeley Math 275 (Lin Lin: Lessons 5.1–5.3), MIT 8.370 / 18.435, Stanford CS 269Q (Lessons 5.4–5.5), UC Berkeley CS 191, Caltech ACM 221 / Gilyén et al. (STOC 2019) (Lesson 5.3); QLBM/Carleman anchored to research literature (e.g., Liu et al., *PNAS* 2021)
**Paired Numerical Suites:** `projects/project_03_truss_fea_hhl_qaoa/` & `projects/project_03b_trotter_qsvt_scientific_computing/`

---

## Module Overview

This capstone module bridges modern fault-tolerant quantum linear algebra & Hamiltonian simulation (**UC Berkeley Math 275**, Lessons 5.1–5.3), variational algorithms (**Stanford CS 269Q**, **Cerezo et al. 2021**, Lessons 5.4–5.5), and Carleman-linearized CFD literature (**Liu et al., *PNAS* 2021**, Lesson 5.6) directly to mechanical engineering numerical methods—benchmarking every proposed quantum solver honestly against mature classical FEA, MILP, and GPU CFD solvers:

1. **Lesson 5.1 (`lesson_00_hamiltonian_simulation_trotter.md` / `web/lesson_sci_01.html`):** Hamiltonian Simulation ($e^{-iHt}$), Baker–Campbell–Hausdorff commutator error, 1st-order Lie–Trotter ($O(\Delta t)$) vs. 2nd-order symmetric Strang–Suzuki ($O(\Delta t^2)$) operator splitting, Pauli-string `CNOT` staircases, and symplectic PDE splitting bridges.
2. **Lesson 5.2 (`lesson_01_hhl_linear_systems.md` / `web/lesson_09.html`):** HHL Linear Systems ($\mathbf{K}\mathbf{u} = \mathbf{f}$) on our toy 2-bar truss, $\kappa^2$ condition-number cost, QRAM state-prep assumptions, and the *"microscopic straw"* readout bottleneck.
3. **Lesson 5.3 (`lesson_05_lcu_block_encoding_qsvt.md` / `web/lesson_sci_02.html`):** Linear Combinations of Unitaries (`PREPARE`/`SELECT`), Block Encoding of $K = 3I - X$, Quantum Signal Processing (QSP) & QSVT polynomial matrix inversion (post-HHL lineage through Ambainis 2012, Childs–Kothari–Somma 2017, GSLW19 degree $O(\kappa\log(\kappa/\epsilon))$, and Costa et al. 2022 optimal $O(\kappa\log(1/\epsilon))$), contrasted honestly with Conjugate Gradient's $O(\sqrt{\kappa}\log(1/\epsilon))$ polynomial filtering.
4. **Lesson 5.4 (`lesson_02_vqe_minimum_potential_energy.md` / `web/lesson_10.html`):** VQE & VQLS Rayleigh–Ritz potential energy minimization ($\min \Pi(\mathbf{u})$), parameter-shift gradients, shot-noise budgets, and barren plateaus.
5. **Lesson 5.5 (`lesson_03_qaoa_truss_sizing.md` / `web/lesson_11.html`):** QAOA discrete truss cross-section sizing (QUBO $\to$ Ising) benchmarked against classical MILP branch-and-bound.
6. **Lesson 5.6 (`lesson_04_qlbm_cfd_overview.md` / `web/lesson_12.html`):** Quantum Lattice Boltzmann Method (QLBM), D2Q9 cavity streaming vs. quadratic collision, and the Carleman linearization Reynolds threshold ($R u_0 < 1$).
