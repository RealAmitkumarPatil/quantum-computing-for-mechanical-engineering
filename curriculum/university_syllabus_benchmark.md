# University Syllabus Benchmark & Curriculum Alignment Matrix

This document benchmarks **Quantum Physics & Computing for Mechanical Engineers** (5 Modules, 24 Lessons, 6 Verified Python/SciPy/Qiskit Projects) directly against leading university courses across physics, electrical engineering, computer science, and scientific computation.

Every university topic is explicitly mapped to a **mechanical engineering bridge** (continuum mechanics, vibrations, FEA, heat transfer, structural optimization, or fluid dynamics) so engineers acquire authentic university-level rigor without losing intuitive physical grounding.

---

## 1. Benchmark University Courses Consulted

| Institution & Course | Primary Emphasis | Flagship Modules & Topics Benchmarked |
| :--- | :--- | :--- |
| **MIT 8.04** (*Quantum Physics I*, Adams / Zwiebach) | Experimental origins & wave mechanics | Photoelectric/double-slit, Stern–Gerlach, 1D wells, tunneling, QHO ladder, **3D angular momentum & Hydrogen atom**, **identical particles**, **periodic lattices (band gaps)** |
| **MIT 8.05** (*Quantum Physics II*, Zwiebach) | Rigorous linear-algebraic formulation | Dirac bra-ket, **generalized uncertainty & CSCO**, **Schrödinger vs. Heisenberg picture & conservation laws**, Bloch sphere, tensor products, **orbital angular momentum $L^2, L_z$** |
| **MIT 8.370 / 18.435** (*Quantum Information Science*) | Quantum circuits, algorithms & security | **Reversible classical computation**, **POVMs**, density matrices, teleportation/Bell pairs, **Deutsch–Jozsa, Grover, QFT, Shor**, quantum simulation, QEC, **BB84 QKD** |
| **Stanford EE 222 / EE 223** (*Applied Quantum Mechanics for Engineers*, David A.B. Miller) | Quantum mechanics for engineering devices | Wave mechanics, tunneling devices, QHO **coherent states**, **time-independent perturbation theory**, **crystal Bloch bands**, density matrices & open systems |
| **Stanford CS 269Q** (*Elements of Quantum Computer Programming*) | Algorithm-to-circuit engineering | Single/multi-qubit gates, **phase kickback, DJ/BV, Grover**, **QFT & QPE**, **Hamiltonian simulation (Trotterization)**, VQE/QAOA in Qiskit/Cirq |
| **UC Berkeley CS 191 / Physics 191** | Core quantum algorithms & physical qubits | Bell inequalities, **Fourier sampling, QPE, Shor, Grover**, **physical qubit platforms** (superconducting transmons, trapped ions, neutral atoms, spins) |
| **UC Berkeley Math 275** (*Quantum Algorithms for Scientific Computation*, Lin Lin) | Quantum PDEs & numerical linear algebra | Grover & amplitude amplification, QFT/QPE, **HHL**, **Trotter–Suzuki & product formulas**, **LCU, Block Encoding, QSP & QSVT**, VQE & barren plateaus |
| **Caltech Ph 219 / CS 219** (Preskill / Kitaev) | Quantum information & fault tolerance | **POVMs**, density operators, No-Cloning, Solovay–Kitaev, Shor/Grover, QEC codes, fault-tolerant overhead & QSVT unification |
| **Yale PHYS 201** (R. Shankar) | Conceptual clarity & derivations | Photoelectric/double-slit paradoxes, $[\hat{x}, \hat{p}]=i\hbar$, continuity equation, infinite/finite wells, **3D Hydrogen & Pauli exclusion** |
| **TU Delft (QuTech)** (*Quantum Computing*) | Engineering & hardware-aware workflows | Gates, **Grover & QFT/QPE**, **BB84 quantum internet**, **hardware comparison** (transmons vs. ions vs. spins vs. optics) |

---

## 2. Full 24-Lesson University Coverage Matrix

### Module 1: Foundations — Vectors, Observables, Unitarity, Collapse & Pictures (`curriculum/module_01_foundations/`)
| Lesson | File & Web Portal | University Syllabus Anchors | Mechanical Engineering Bridge |
| :--- | :--- | :--- | :--- |
| **1.1** | `web/lesson_01.html` | **MIT 8.05**, **Stanford EE 222** — Hilbert space, Dirac bra-ket, normalization, Born's rule, relative phase | FEA modal vectors ($\mathbf{K}\boldsymbol{\phi}=\lambda\mathbf{M}\boldsymbol{\phi}$), 3D Cauchy stress eigenvectors |
| **1.2** | `web/lesson_02.html` | **MIT 8.05**, **Caltech Ph 219** — Hermitian operators, spectral theorem, Pauli $X/Y/Z$, commutators, Robertson uncertainty | Principal stress axes $\boldsymbol{\sigma}\mathbf{n}=\sigma\mathbf{n}$, non-commuting 3D rigid-body rotations |
| **1.3** | `web/lesson_03.html` | **MIT 8.05**, **Yale PHYS 201** — Unitary operators $U^\dagger U = I$, Stone's generator $U=e^{-iHt/\hbar}$, Rabi oscillations | Orthogonal coordinate rotations $\mathbf{R}^T\mathbf{R}=\mathbf{I}$, lossless gyroscopic & coupled spring-mass beats (Project 1) |
| **1.4** | `web/lesson_04.html` | **MIT 8.370**, **Caltech Ph 219** — Projective measurement $P_0, P_1$, sequential collapse, $1/\sqrt{N}$ shot noise, No-Cloning | Modal projection filters, Monte Carlo strain sampling tolerance, non-linear copier contradiction |
| **1.5** | `web/lesson_01e.html` | **MIT 8.05**, **MIT 8.370**, **Caltech Ph 219** — Schrödinger vs. Heisenberg picture, conservation $[A,H]=0$, Ehrenfest, CSCO simultaneous eigenbases, **POVMs ($\sum E_m = I$)** | Eulerian vs. Lagrangian frame kinematics, Noether symmetry conservation, commuting stiffness/mass diagonalization, non-orthogonal strain-rosette sensor fusion |

### Module 2: Quantum Mechanics Core — Experiments, Spin, Schrödinger, Tunneling, 3D & Solids (`curriculum/module_01b_quantum_mechanics/`)
| Lesson | File & Web Portal | University Syllabus Anchors | Mechanical Engineering Bridge |
| :--- | :--- | :--- | :--- |
| **2.1** | `web/lesson_qm_01.html` | **MIT 8.04**, **Yale PHYS 201** — Photoelectric threshold, de Broglie $\lambda=h/p$, double-slit fringes, which-way loss, Fourier $\Delta x\,\Delta p \ge \hbar/2$ | Piezoelectric work thresholds, acoustic diffraction slits, FFT time–frequency bandwidth |
| **2.2** | `web/lesson_qm_02.html` | **Stanford Theoretical Minimum**, **MIT 8.04** — Stern–Gerlach gradient force, sequential analyzers, coherent recombination, Larmor precession | Magnetic gradient deflection, spinning gyroscope precession under torque |
| **2.3** | `web/lesson_qm_03.html` | **Yale PHYS 201**, **Stanford EE 222** — $[\hat{x},\hat{p}]=i\hbar$, TDSE, probability continuity $\partial_t\rho+\partial_x J=0$, infinite/finite wells | 1D fluid mass conservation, taut guitar-string harmonics ($1:4:9$), waveguide evanescent cutoff (Project 1B) |
| **2.4** | `web/lesson_qm_04.html` | **MIT 8.04**, **Stanford EE 222** — Rectangular barrier tunneling $T\propto e^{-2\kappa a}$, STM, QHO $\hat{a}/\hat{a}^\dagger$ ladders, Josephson transmons | Thermal/elastic barrier decay, STM surface metrology, harmonic spring vs. softening-spring cosine anharmonicity |
| **2.5** | `web/lesson_qm_05.html` | **MIT 8.04/8.05**, **Yale PHYS 201**, **Stanford EE 222** — 3D spherical coordinates, $[L_i, L_j]=i\hbar\epsilon_{ijk}L_k$, $Y_\ell^m$, **Hydrogen atom ($E_n = -13.6\text{ eV}/n^2$)**, **identical fermions/bosons & Pauli exclusion** | Spherical pressure-vessel/acoustic shell modes, central-force orbit dynamics, bulk compressive stiffness of structural metals from Fermi degeneracy pressure |
| **2.6** | `web/lesson_qm_06.html` | **Stanford EE 222/223**, **MIT 8.04/8.05** — **Rayleigh–Schrödinger time-independent perturbation theory ($E_n^{(1)}, E_n^{(2)}$)**, **QHO coherent states $\lvert\alpha\rangle$**, **Bloch's theorem & periodic crystal band gaps** | Stiffness/mass matrix eigenvalue sensitivity $\delta \mathbf{K}$, classical pendulum Gaussian wavepacket, periodic spring-mass chain dispersion & phononic stop-bands |

### Module 3: Qubits, Gates, Entanglement, NISQ Noise & Quantum Walks (`curriculum/module_02_qubits_and_circuits/`)
| Lesson | File & Web Portal | University Syllabus Anchors | Mechanical Engineering Bridge |
| :--- | :--- | :--- | :--- |
| **3.1** | `web/lesson_05.html` | **MIT 8.05**, **Stanford CS 269Q** — 3D Bloch sphere, $SU(2) \to SO(3)$ $720^\circ$ spinor rotation, Hadamard, $S, T$ universal single-qubit gates | 3D Rodrigues axis-angle rotation, gimbal kinematics & quaternion double cover |
| **3.2** | `web/lesson_06.html` | **MIT 8.370**, **Caltech Ph 219** — Tensor products, $2^n$ state explosion, CNOT, Schmidt rank / $ad-bc\neq 0$ test, Bell inequalities & no-signaling | Multi-DOF tensor mesh explosion, coupled degree-of-freedom modes vs. separable constraints |
| **3.3** | `web/lesson_07.html` | **MIT 8.370**, **Stanford EE 223**, **Caltech Ph 219** — Density matrices $\text{Tr}(\rho^2)$, $T_1$ amplitude damping, $T_2$ dephasing, $(1-p)^D$ fidelity decay, QEC overhead | Viscous dashpot energy dissipation ($T_1$) vs. random stiffness drift ($T_2$), structural reliability budgets |
| **3.4** | `web/lesson_08.html` | **MIT 8.370**, **Stanford CS 269Q** — Discrete-time coin-shift quantum walks vs. classical Markov random walk & FTCS heat equation | 1D diffusive heat conduction ($\sigma \propto \sqrt{t}$) vs. coherent ballistic wave transport ($\sigma \propto t$) (Project 2) |

### Module 4: Core Quantum Algorithms, Cryptography & Physical Hardware (`curriculum/module_02b_core_algorithms/`)
| Lesson | File & Web Portal | University Syllabus Anchors | Mechanical Engineering Bridge |
| :--- | :--- | :--- | :--- |
| **4.1** | `web/lesson_algo_01.html` | **MIT 8.370**, **UC Berkeley CS 191**, **Stanford CS 269Q**, **Caltech Ph 219** — Reversible gates & uncomputation, **Phase Kickback**, **Deutsch–Jozsa / Bernstein–Vazirani**, **Grover's $O(\sqrt{N})$ geometric reflection search** & BBBV lower bound | Lossless mechanical gear trains, lock-in phase tagging, unstructured discrete catalog lookup vs. structured gradient/MILP solvers (Project 2B) |
| **4.2** | `web/lesson_algo_02.html` | **MIT 8.370**, **UC Berkeley CS 191**, **Stanford CS 269Q**, **Caltech Ph 219** — **Quantum Fourier Transform ($O(n^2)$ gates)** vs. FFT readout reality, **Quantum Phase Estimation (QPE)** precision/Dirichlet leakage, **Shor's order-finding** & continued fractions | FFT modal frequency extraction caveat, binary vernier gear-ratio phase clock, periodic resonance detection (Project 2B) |
| **4.3** | `web/lesson_algo_03.html` | **MIT 8.370**, **UC Berkeley CS 191**, **TU Delft QuTech** — **BB84 Quantum Key Distribution** & 25% intercept-resend QBER, post-quantum cryptography; **physical hardware comparison** (transmons, trapped ions, neutral atoms, spins, photonics) | Tamper-evident break-seal inspection, `15 mK` dilution cryostat thermal budgets, UHV RF Paul trap mechanics & laser shuttling |

### Module 5: Scientific Computing & Mechanical Engineering Quantum Algorithms (`curriculum/module_03_me_algorithms/`)
| Lesson | File & Web Portal | University Syllabus Anchors | Mechanical Engineering Bridge |
| :--- | :--- | :--- | :--- |
| **5.1** | `web/lesson_sci_01.html` | **UC Berkeley Math 275 (Lin Lin)**, **Stanford CS 269Q**, **MIT 8.370** — **Hamiltonian Simulation ($e^{-iHt}$)**, BCH commutator error, **1st-order Lie–Trotter** & **2nd-order Strang–Suzuki operator splitting**, Pauli-string CNOT staircases | Symplectic / leapfrog & Strang operator splitting in explicit time-domain PDE/structural dynamics (Project 3B) |
| **5.2** | `web/lesson_09.html` | **UC Berkeley Math 275**, **MIT 8.370** — **HHL Linear Systems Algorithm**, $\kappa^2$ scaling, QRAM & microscopic straw readout bottleneck | Static FEA stiffness matrix inversion $\mathbf{K}\mathbf{u}=\mathbf{f}$ on 2-bar truss (Project 3) |
| **5.3** | `web/lesson_sci_02.html` | **UC Berkeley Math 275 (Lin Lin)**, **Caltech Ph 219** — **LCU (`PREPARE`/`SELECT`)**, **Block Encoding** with subnormalization $\alpha$, **QSP & QSVT Chebyshev matrix inversion** achieving optimal $O(\kappa\log(1/\epsilon))$ | Chebyshev polynomial spectral preconditioners in Conjugate Gradient FEA solvers (Project 3B) |
| **5.4** | `web/lesson_10.html` | **UC Berkeley Math 275**, **Stanford CS 269Q** — **VQE & VQLS**, Rayleigh–Ritz principle, parameter-shift gradients, shot-noise budgets & barren plateaus | Minimum Total Potential Energy ($\min \Pi(\mathbf{u})$) variational mechanics (Project 3) |
| **5.5** | `web/lesson_11.html` | **Stanford CS 269Q**, **UC Berkeley CS 191** — **QAOA**, QUBO-to-Ising mapping, alternating cost/mixer layers vs. classical branch-and-bound | Discrete truss catalog sizing optimization vs. MILP benchmarks (Project 3) |
| **5.6** | `web/lesson_12.html` | **UC Berkeley Math 275 (PDE track)** — **Quantum Lattice Boltzmann (QLBM)**, D2Q9 streaming/collision, linearity wall & **Carleman linearization threshold** | Lid-driven cavity CFD vs. multi-GPU classical LBM limits |

---

## 3. Verification & Pedagogical Coverage Summary
1. Every core undergraduate/graduate physics concept (**MIT 8.04/8.05**, **Stanford EE 222/223**, **Yale PHYS 201**) through **3D angular momentum, Hydrogen, Pauli exclusion, perturbation theory, coherent states, and Bloch bands** is now covered sequentially with analytical + Python derivations.
2. Every core quantum information and algorithm cornerstone (**MIT 8.370**, **Berkeley CS 191**, **Caltech Ph 219**, **Stanford CS 269Q**, **TU Delft**) — including **POVMs, reversible uncomputation, phase kickback, Deutsch–Jozsa, Grover, QFT, QPE, Shor, BB84 QKD, and physical qubit cryogenic/hardware engineering** — is taught explicitly before FEA/CFD applications.
3. Every modern scientific-computing linear-algebra primitive (**UC Berkeley Math 275**: **Lie–Trotter / Strang–Suzuki Hamiltonian simulation**, **LCU**, **Block Encoding**, **QSP/QSVT**) bridges classical operator splitting and Chebyshev FEA preconditioning cleanly into HHL, VQE, QAOA, and QLBM.
