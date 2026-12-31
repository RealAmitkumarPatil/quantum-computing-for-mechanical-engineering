# Course Syllabus — Quantum Physics & Computing for Mechanical Engineers

## 1. Course Mission & Audience

This self-paced, open-access course is built for **mechanical engineers** (undergraduates, graduate students, and practicing simulation engineers) who already understand classical linear algebra, structural dynamics, finite element analysis (FEA), and continuum mechanics—and want a rigorous, hype-free entry into quantum mechanics, core quantum algorithms, and quantum scientific computing.

Benchmarked against **MIT (8.04, 8.05, 8.370/18.435)**, **Stanford (EE 222/223, CS 269Q)**, **UC Berkeley (CS 191, Math 275)**, **Caltech (Ph 219)**, **Yale (PHYS 201, QM Lectures 19–25)**, and **TU Delft (MSc QIST4310/4320 & DelftX QuTech MOOCs)** (see [university_syllabus_benchmark.md](university_syllabus_benchmark.md)), every concept is anchored directly to a mechanical engineering counterpart and paired with exact numerical simulations in Python/NumPy/SciPy and Qiskit across **5 modules, 24 lessons, and 6 hands-on simulation projects**.

### Prerequisites
- **Linear Algebra:** Vectors, matrices, inner products, eigenvalues/eigenvectors, symmetric matrices.
- **Mechanical Engineering Core:** Undamped multi-DOF vibrations ($\mathbf{K}\boldsymbol{\phi} = \lambda \mathbf{M}\boldsymbol{\phi}$), stress tensors, introductory FEA ($\mathbf{K}\mathbf{u} = \mathbf{f}$), and basic heat conduction / dynamics.
- **Programming:** Basic Python and NumPy familiarity.

---

## 2. Mechanical Engineering $\leftrightarrow$ Quantum Concept Map

| Mechanical Engineering Concept | Quantum Equivalent | Key Difference to Watch |
| :--- | :--- | :--- |
| Mode shapes $\boldsymbol{\phi}_n$ of $\mathbf{K}\boldsymbol{\phi}_n = \lambda_n \mathbf{M}\boldsymbol{\phi}_n$ | Orthonormal eigenstates $\lvert n\rangle$ in Hilbert space $\mathcal{H}$ | Complex amplitudes $\alpha_n \in \mathbb{C}$ instead of real modal coordinates |
| Real symmetric stiffness/stress matrices ($\mathbf{K}, \boldsymbol{\sigma}$) | Hermitian operators ($\mathbf{A} = \mathbf{A}^\dagger$) & commuting CSCOs | Measurement collapses state probabilistically via Born's rule or POVMs |
| Eulerian vs. Lagrangian frame kinematics | Schrödinger vs. Heisenberg picture ($\frac{d}{dt}A_H = \frac{i}{\hbar}[H, A_H]$) | Symmetry generators $[A,H]=0$ guarantee conserved expectation moments |
| Acoustic interference, gyros, strings, shell modes, crystal lattices | Double-slit, Stern–Gerlach spin-1/2, Schrödinger wells, 3D Hydrogen, Pauli exclusion & Bloch bands | Fermion antisymmetry creates solid-matter degeneracy pressure; Bragg gaps create semiconductors |
| Structural damping ratio $\zeta$ & thermal noise | Decoherence ($T_1$ amplitude damping, $T_2$ dephasing) & gate error | Destroys superposition and entanglement on microsecond timescales |
| Lossless gear trains & optical/spectral FFT clocks | Reversible gates, Phase Kickback, Grover $O(\sqrt{N})$ reflection, QFT ($O(n^2)$) & QPE | QFT cannot emit all $2^n$ classical FFT spectrum bins in $O(\text{poly}(n))$ reads |
| Symplectic / Strang operator splitting ($\mathbf{K}+\mathbf{M}$) | Lie–Trotter & Strang–Suzuki Hamiltonian simulation ($e^{-iHt}$) | Non-commuting $[H_A, H_B] \neq 0$ error shrinks quadratically in Strang step size |
| Static FEA linear solve $\mathbf{K}\mathbf{u} = \mathbf{f}$ & Chebyshev polynomial spectral filtering | HHL ($\kappa^2/\epsilon$), QSVT (degree $O(\kappa\log(\kappa/\epsilon))$), & Costa et al. 2022 (optimal $O(\kappa\log(1/\epsilon))$) | Output is quantum state $\lvert u\rangle$, not an explicit classical nodal displacement array |
| Minimum Total Potential Energy ($\min \Pi$) & discrete truss sizing | Variational Quantum Eigensolver (VQE) & QAOA | Barren plateaus, shot noise, and strong classical AMG/CG/MILP competition |
| Classical Lattice Boltzmann CFD (lid-driven cavity) | Quantum Lattice Boltzmann Method (QLBM) | Nonlinear Navier–Stokes advection hits Carleman threshold $R u_0 < 1$ |

---

## 3. Curriculum Roadmap (5 Modules · 24 Lessons · 6 Projects)

### Module 1: Foundations — Vectors, Observables, Unitarity, Collapse & Pictures (`module_01_foundations/`)
- **Lesson 1.1: State Vectors, Hilbert Space & Bra-Ket Notation** — `lesson_01_states_and_hilbert_space.md` (`web/lesson_01.html`, `quiz_01.json`)
- **Lesson 1.2: Hermitian Operators, Observables & Expectation Values** — `lesson_02_hermitian_operators_and_observables.md` (`web/lesson_02.html`, `quiz_02.json`)
- **Lesson 1.3: Unitary Evolution & the Schrödinger Equation** — `lesson_03_unitary_evolution_and_schrodinger.md` (`web/lesson_03.html`, `quiz_03.json`)
- **Lesson 1.4: Measurement Postulate & Classical vs. Quantum Probability** — `lesson_04_measurement_and_no_cloning.md` (`web/lesson_04.html`, `quiz_04.json`)
- **Lesson 1.5: Heisenberg Picture, Conservation Laws, CSCO & POVMs** — `lesson_05_heisenberg_csco_povms.md` (`web/lesson_01e.html`, `quiz_01e.json`)
- **Hands-On Project 1:** *2-DOF Coupled Spring-Mass Oscillator vs. 1-Qubit Rabi Oscillation* (`projects/project_01_coupled_oscillator_vs_qubit/`)

### Module 2: Quantum Mechanics Core — Experiments, Spin-1/2, Schrödinger, 3D Atoms & Solids (`module_01b_quantum_mechanics/`)
- **Lesson 2.1: Wave–Particle Duality, Photoelectric Effect & Double-Slit Interference** — `lesson_01_wave_particle_duality_double_slit.md` (`web/lesson_qm_01.html`, `quiz_qm_01.json`)
- **Lesson 2.2: The Stern–Gerlach Experiment, Spin-1/2 & Larmor Precession** — `lesson_02_stern_gerlach_and_spin.md` (`web/lesson_qm_02.html`, `quiz_qm_02.json`)
- **Lesson 2.3: The Schrödinger Equation, Probability Current & Potential Wells** — `lesson_03_schrodinger_equation_and_wells.md` (`web/lesson_qm_03.html`, `quiz_qm_03.json`)
- **Lesson 2.4: Quantum Tunneling, the Harmonic Oscillator & Bridge to Qubits** — `lesson_04_tunneling_harmonic_oscillator_and_qubits.md` (`web/lesson_qm_04.html`, `quiz_qm_04.json`)
- **Lesson 2.5: 3D Orbital Angular Momentum, Hydrogen Atom & Pauli Exclusion** — `lesson_05_angular_momentum_hydrogen_pauli.md` (`web/lesson_qm_05.html`, `quiz_qm_05.json`)
- **Lesson 2.6: Perturbation Theory, Coherent States & Bloch Band Structure** — `lesson_06_perturbation_coherent_bloch_bands.md` (`web/lesson_qm_06.html`, `quiz_qm_06.json`)
- **Hands-On Project 1B:** *Wavefunctions, Spin-1/2, Potential Wells, Hydrogen, Perturbation & Bloch Bands* (`projects/project_01b_quantum_mechanics_waves_and_spin/`)

### Module 3: Qubits, Gates & Circuits — Bloch Sphere, Entanglement, Noise & Quantum Walks (`module_02_qubits_and_circuits/`)
- **Lesson 3.1: The Bloch Sphere & Single-Qubit Gates** — `lesson_01_bloch_sphere_and_gates.md` (`web/lesson_05.html`, `quiz_05.json`)
- **Lesson 3.2: Multi-Qubit Tensor Products & Entanglement** — `lesson_02_tensor_products_and_entanglement.md` (`web/lesson_06.html`, `quiz_06.json`)
- **Lesson 3.3: Noise, Decoherence & NISQ Hardware Reality** — `lesson_03_noise_decoherence_and_nisq.md` (`web/lesson_07.html`, `quiz_07.json`)
- **Lesson 3.4: Quantum Random Walks & Diffusive Transport** — `lesson_04_quantum_walks_and_diffusion.md` (`web/lesson_08.html`, `quiz_08.json`)
- **Hands-On Project 2:** *Discrete-Time Quantum Walk vs. 1D Finite-Difference Heat Diffusion* (`projects/project_02_quantum_walk_heat_diffusion/`)

### Module 4: Core Quantum Algorithms, Cryptography & Physical Hardware (`module_02b_core_algorithms/`)
- **Lesson 4.1: Reversible Computing, Phase Kickback, Deutsch–Jozsa & Grover Search** — `lesson_01_phase_kickback_dj_grover.md` (`web/lesson_algo_01.html`, `quiz_algo_01.json`)
- **Lesson 4.2: Quantum Fourier Transform, Phase Estimation (QPE) & Shor's Algorithm** — `lesson_02_qft_qpe_shor.md` (`web/lesson_algo_02.html`, `quiz_algo_02.json`)
- **Lesson 4.3: BB84 Quantum Cryptography & Physical Qubit Hardware Engineering** — `lesson_03_bb84_qkd_and_qubit_hardware.md` (`web/lesson_algo_03.html`, `quiz_algo_03.json`)
- **Hands-On Project 2B:** *Grover Reflection Amplification, QFT vs. FFT, QPE Precision & BB84 QBER* (`projects/project_02b_core_quantum_algorithms/`)

### Module 5: Scientific Computing & Mechanical Engineering Quantum Algorithms (`module_03_me_algorithms/`)
- **Lesson 5.1: Hamiltonian Simulation & Trotter–Suzuki Operator Splitting** — `lesson_00_hamiltonian_simulation_trotter.md` (`web/lesson_sci_01.html`, `quiz_sci_01.json`)
- **Lesson 5.2: HHL Algorithm for Linear Systems ($\mathbf{K}\mathbf{u} = \mathbf{f}$)** — `lesson_01_hhl_linear_systems.md` (`web/lesson_09.html`, `quiz_09.json`)
- **Lesson 5.3: LCU, Block Encoding & Quantum Singular Value Transformation (QSVT)** — `lesson_05_lcu_block_encoding_qsvt.md` (`web/lesson_sci_02.html`, `quiz_sci_02.json`)
- **Lesson 5.4: Variational Quantum Eigensolver (VQE) & Minimum Potential Energy** — `lesson_02_vqe_minimum_potential_energy.md` (`web/lesson_10.html`, `quiz_10.json`)
- **Lesson 5.5: QAOA for Discrete Truss Topology & Cross-Section Optimization** — `lesson_03_qaoa_truss_sizing.md` (`web/lesson_11.html`, `quiz_11.json`)
- **Lesson 5.6: Quantum Lattice Boltzmann Method (QLBM) Overview for CFD** — `lesson_04_qlbm_cfd_overview.md` (`web/lesson_12.html`, `quiz_12.json`)
- **Hands-On Project 3:** *Toy 2-Bar Truss Static FEA (HHL/VQE/VQLS) & Discrete Sizing (QAOA)* (`projects/project_03_truss_fea_hhl_qaoa/`)
- **Hands-On Project 3B:** *Lie–Trotter vs. Strang–Suzuki Operator Splitting, Block Encoding & QSVT* (`projects/project_03b_trotter_qsvt_scientific_computing/`)

---

## 4. Verification & Learning Philosophy
1. **Conceptual vs. Exact:** Google Flow video clips (in Lessons `1.1–1.4`, `2.1–2.4`, `3.1–3.4`, `5.2`, `5.4–5.6`) provide 6–10 second geometric intuition at tough conceptual bottlenecks; they are never substitutes for exact equations or verified Python/Qiskit simulations.
2. **Test-Driven Physics:** Every simulation project includes `pytest` verification of physical conservation laws (energy conservation, unitarity, probability conservation $\lvert\alpha\rvert^2 + \lvert\beta\rvert^2 = 1$, and analytical limits).
3. **No Quantum Hype:** Classical sparse direct/iterative FEA solvers (CHOLMOD, AMG-PCG), MILP solvers, and GPU CFD codes remain far superior for practical engineering meshes today. This course equips mechanical engineers to evaluate quantum computing claims with mathematical rigor and hands-on literacy.
