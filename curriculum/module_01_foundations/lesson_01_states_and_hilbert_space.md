# Module 1, Lesson 1: Quantum State Vectors, Hilbert Space & Bra-Ket Notation

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 1 — Foundations (Linear Algebra, Modal Analysis Bridge, State Vectors & Unitary Evolution)  
**Estimated Reading & Problem Time:** 60–75 minutes  
**Paired Hands-On Project:** `projects/project_01_coupled_oscillator_vs_qubit/`

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Map finite element modal analysis ($\mathbf{K}\boldsymbol{\phi}_n = \lambda_n \mathbf{M}\boldsymbol{\phi}_n$) and 3D Cauchy stress eigenvectors directly to orthonormal bases and Hermitian spectral decompositions in quantum mechanics.
2. Define a finite-dimensional complex Hilbert space $\mathcal{H} = \mathbb{C}^d$, compute Hermitian inner products $\langle \phi | \psi \rangle$, and normalize quantum state vectors.
3. Translate fluently between matrix/index engineering notation and Dirac bra-ket notation (kets, bras, inner products, outer products, and projectors).
4. Apply Born's rule ($P(j) = |\langle j | \psi \rangle|^2$) and prove numerically why **relative complex phase** produces observable interference while **global phase** does not.
5. State clearly where classical mechanical analogies hold and where quantum measurement and multi-qubit scaling depart fundamentally from classical mechanics.

---

## 0. Basic Algebra Warm-Up (No Linear Algebra Required)

New to matrix notation or eigenvalues? Start right here. Every single idea in this lesson rests on three pieces of basic high-school algebra.

### 0.1 A Vector Is Just a List of Numbers

Imagine walking $3\text{ m}$ East and $4\text{ m}$ North. You can package those two instructions into a single stacked list (a **vector**):

$$\mathbf{v} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}$$

How far are you from the starting point? By the **Pythagorean theorem**, the total length (or **norm**) is:

$$\|\mathbf{v}\| = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5\text{ m}$$

To keep track of *direction* only (a **unit vector** of total length $1$), simply divide every slot by the length $5$:

$$\hat{\mathbf{v}} = \frac{1}{5}\begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix}$$

Check its squared components:

$$\left(\frac{3}{5}\right)^2 + \left(\frac{4}{5}\right)^2 = \frac{9}{25} + \frac{16}{25} = 0.36 + 0.64 = 1.00 \quad (36\% + 64\% = 100\%)$$

That's **normalization**—making sure the squared parts always add up to $100\%$.

### 0.2 Measuring Overlap (Dot Product = Multiply & Add)

How much do two lists $\mathbf{a} = [a_1, a_2]^T$ and $\mathbf{b} = [b_1, b_2]^T$ point in the same direction? Multiply matching slots and add them up:

$$\mathbf{a} \cdot \mathbf{b} = a_1 b_1 + a_2 b_2$$

- **Everyday intuition:** If you push horizontally on a crate while it slides horizontally, $100\%$ of your push does work (**parallel**, unit dot product $= 1$). If you push straight *down* on the crate while it slides horizontally, $0\%$ of your push moves it forward (**perpendicular / orthogonal** at $90^\circ$, dot product $= 0$).
- **Quick check:** Take $[1/\sqrt{2},\; 1/\sqrt{2}]$ and $[1/\sqrt{2},\; -1/\sqrt{2}]$. Multiply and add: $\frac{1}{2}(1) + \frac{1}{2}(-1) = 0$. Zero overlap means $90^\circ$ perpendicular!

### 0.3 Complex Numbers as a Size + Clock-Hand Angle

In basic algebra, the imaginary unit $i$ is defined by $i^2 = -1$. A complex number $z = a + bi$ has two parts:
- a **size (magnitude)** $|z| = \sqrt{a^2 + b^2}$, and
- a **direction angle** (like the hand on a clock: $1$ points at 3 o'clock, $i$ points $90^\circ$ upward at 12 o'clock, $-1$ points left at 9 o'clock).

Wait—if we want the length of a list containing $i$, like $[3, 4i]^T$, what happens if we just square and add naively?
$$3^2 + (4i)^2 = 9 + 16 i^2 = 9 - 16 = -7 < 0 \quad (\text{negative length makes no sense!})$$

To get a positive length, we first flip the sign of $i$ on one copy ($+i \to -i$, called the **complex conjugate** $z^* = a - bi$) before multiplying:

$$3 \cdot 3 + (-4i)(4i) = 9 - 16 i^2 = 9 + 16 = 25 \implies \sqrt{25} = 5$$

Now dividing by $5$ gives $[3/5,\; 4i/5]^T$, whose squared sizes again sum to $0.36 + 0.64 = 1.00$ ($100\%$). That single sign-flip rule is the entire secret behind the Hermitian inner product below!

---

## 1. The Mechanical Engineering Bridge: You Already Work in Orthonormal Vector Spaces

Quantum mechanics is often introduced through unfamiliar wavefunctions and notation that make it feel disconnected from engineering. Yet as a mechanical engineer, you already rely on its exact mathematical backbone every time you run a **modal analysis** in Finite Element Analysis (FEA) or compute **principal stresses** in continuum mechanics.

### 1.1 FEA Modal Analysis ($\mathbf{K}\boldsymbol{\phi} = \lambda \mathbf{M}\boldsymbol{\phi}$)

Consider an undamped $N$-degree-of-freedom (DOF) linear elastic structure governed by Newton's second law:

$$\mathbf{M}\ddot{\mathbf{u}}(t) + \mathbf{K}\mathbf{u}(t) = \mathbf{0}$$

where:
- $\mathbf{u}(t) \in \mathbb{R}^N$ is the nodal displacement vector as a function of time $t$ (in meters, $\text{m}$),
- $\ddot{\mathbf{u}}(t) = \frac{d^2 \mathbf{u}}{dt^2}$ is the nodal acceleration vector ($\text{m/s}^2$),
- $\mathbf{M} \in \mathbb{R}^{N \times N}$ is the real symmetric **positive-definite** mass matrix ($\mathbf{M} = \mathbf{M}^T \succ 0$, meaning any nonzero velocity vector $\dot{\mathbf{u}} \neq \mathbf{0}$ carries strictly positive kinetic energy $\frac{1}{2}\dot{\mathbf{u}}^T\mathbf{M}\dot{\mathbf{u}} > 0$),
- $\mathbf{K} \in \mathbb{R}^{N \times N}$ is the real symmetric **positive semi-definite** stiffness matrix ($\mathbf{K} = \mathbf{K}^T \succeq 0$, meaning elastic strain energy $\frac{1}{2}\mathbf{u}^T\mathbf{K}\mathbf{u} \ge 0$, or strictly positive definite $\mathbf{K} \succ 0$ once rigid-body modes are constrained).

Assuming harmonic motion $\mathbf{u}(t) = \boldsymbol{\phi} \cos(\omega t)$ (where $\boldsymbol{\phi} \in \mathbb{R}^N$ is a time-independent mode shape vector and $\omega \in \mathbb{R}_{\ge 0}$ is the angular frequency) leads to the generalized eigenvalue problem:

$$\mathbf{K}\boldsymbol{\phi}_n = \lambda_n \mathbf{M}\boldsymbol{\phi}_n, \qquad \lambda_n = \omega_n^2 \quad (n = 1, 2, \dots, N)$$

where:
- $\boldsymbol{\phi}_n \in \mathbb{R}^N$ is the $n$-th **mode shape** (eigenvector),
- $\lambda_n \in \mathbb{R}_{\ge 0}$ is the $n$-th **eigenvalue**, and $\omega_n = \sqrt{\lambda_n}$ is the $n$-th natural angular frequency ($\text{rad/s}$).

Because $\mathbf{K}$ and $\mathbf{M}$ are real symmetric (and $\mathbf{M}$ is positive definite), the eigenvectors can be chosen to satisfy **mass-orthonormality**:

$$\boldsymbol{\phi}_m^T \mathbf{M} \boldsymbol{\phi}_n = \delta_{mn} = \begin{cases} 1, & m = n \\ 0, & m \neq n \end{cases}$$

where $\delta_{mn}$ is the Kronecker delta and $(\cdot)^T$ denotes matrix transpose.

Because $\{\boldsymbol{\phi}_1, \dots, \boldsymbol{\phi}_N\}$ spans $\mathbb{R}^N$, **any** displacement field $\mathbf{u}(t)$ can be expanded as a linear superposition of normal modes:

$$\mathbf{u}(t) = \sum_{n=1}^{N} q_n(t)\boldsymbol{\phi}_n$$

where the scalar **modal coordinate** (participation coefficient) $q_n(t)$ is extracted by taking the mass-weighted inner product with $\boldsymbol{\phi}_n$:

$$q_n(t) = \boldsymbol{\phi}_n^T \mathbf{M} \mathbf{u}(t)$$

Notice the operational pattern:
1. A symmetric physical operator defines real eigenvalues and an orthonormal basis.
2. Any system state is written as a weighted sum of basis states.
3. Each weight is extracted by projecting the state onto a basis vector via an inner product.

### 1.2 3D Cauchy Stress Tensor & Principal Directions

Now consider the 3D Cauchy stress tensor $\boldsymbol{\sigma} \in \mathbb{R}^{3 \times 3}$ at a material point. Balance of angular momentum ensures $\boldsymbol{\sigma} = \boldsymbol{\sigma}^T$ (real symmetric). Solving the standard eigenvalue problem:

$$\boldsymbol{\sigma}\mathbf{n}_j = \sigma_j \mathbf{n}_j \qquad (j = 1, 2, 3)$$

yields three real **principal stresses** $\sigma_1, \sigma_2, \sigma_3$ and three mutually orthogonal unit **principal directions** $\mathbf{n}_1, \mathbf{n}_2, \mathbf{n}_3 \in \mathbb{R}^3$ satisfying $\mathbf{n}_i^T \mathbf{n}_j = \delta_{ij}$.

By the **spectral theorem**, the stress tensor can be reconstructed from rank-1 outer products of its eigenvectors:

$$\boldsymbol{\sigma} = \sum_{j=1}^{3} \sigma_j \mathbf{n}_j \mathbf{n}_j^T$$

Furthermore, if we slice the continuum along an arbitrary plane with unit normal vector $\mathbf{v} \in \mathbb{R}^3$ (Euclidean 2-norm $\|\mathbf{v}\|_2 = \sqrt{\mathbf{v}^T \mathbf{v}} = 1$), the normal stress component $\sigma_{nn}$ on that plane is:

$$\sigma_{nn} = \mathbf{v}^T \boldsymbol{\sigma} \mathbf{v} = \sum_{j=1}^{3} \sigma_j (\mathbf{n}_j^T \mathbf{v})^2$$

Keep this formula in mind—it is the real-space twin of the quantum **expectation value** $\langle \psi | \hat{A} | \psi \rangle = \sum_j a_j |\langle a_j | \psi \rangle|^2$, where $\hat{A}$ is a Hermitian observable operator with real eigenvalues $a_j$ and orthonormal eigenstates $|a_j\rangle$ (formalized in Section 3).

### 1.3 Side-by-Side Concept Bridge

| Mechanical Engineering ($\mathbb{R}^N$) | Quantum Mechanics ($\mathcal{H} = \mathbb{C}^d$) |
| :--- | :--- |
| Real displacement / unit normal vector $\mathbf{u}, \mathbf{v}$ | Quantum state vector (ket) $\vert\psi\rangle$ |
| Mass-weighted / Euclidean inner product $\mathbf{u}^T \mathbf{M} \mathbf{v}$ or $\mathbf{u}^T \mathbf{v}$ | Hermitian inner product $\langle \phi \vert \psi \rangle = \boldsymbol{\phi}^\dagger \boldsymbol{\psi}$ |
| Mass-normalized mode shapes $\{\boldsymbol{\phi}_n\}$ or principal axes $\{\mathbf{n}_j\}$ | Orthonormal eigenbasis $\{\vert n\rangle\}$ |
| Real symmetric stiffness / stress matrix ($\mathbf{K} = \mathbf{K}^T$, $\boldsymbol{\sigma} = \boldsymbol{\sigma}^T$) | Hermitian observable operator ($\hat{A} = \hat{A}^\dagger$) |
| Rank-1 projection matrix $\mathbf{n}_j \mathbf{n}_j^T$ | Outer-product projector $\hat{P}_j = \vert j\rangle\langle j\vert$ |
| Modal coordinate $q_n = \boldsymbol{\phi}_n^T \mathbf{M} \mathbf{u}$ | Complex probability amplitude $c_n = \langle n \vert \psi \rangle \in \mathbb{C}$ |
| Normal stress $\mathbf{v}^T \boldsymbol{\sigma} \mathbf{v} = \sum_j \sigma_j (\mathbf{n}_j^T \mathbf{v})^2$ | Expectation value $\langle \psi \vert \hat{A} \vert \psi \rangle = \sum_j a_j \lvert\langle a_j \vert \psi \rangle\rvert^2$ |

---

## 2. From Real $\mathbb{R}^N$ to Complex Hilbert Space $\mathcal{H}$

Why do quantum state vectors live in a **complex** vector space $\mathbb{C}^d$ rather than $\mathbb{R}^N$?

In mechanical vibrations, engineers already use complex phasors $\tilde{u} = A e^{i(\omega t + \varphi)}$ (where $i = \sqrt{-1}$ is the imaginary unit, $A \ge 0$ is amplitude, and $\varphi$ is phase) to compute Frequency Response Functions (FRFs) conveniently—taking $\operatorname{Re}(\tilde{u})$ at the end. In quantum mechanics, however, **complex phase is not merely algebraic shorthand**. Relative phases between basis components directly govern constructive and destructive interference in observable probabilities.

### 2.1 Definition of a Finite-Dimensional Hilbert Space

For discrete quantum systems such as qubits (or finite-level systems), a **Hilbert space** $\mathcal{H} = \mathbb{C}^d$ of dimension $d$ is a complex vector space equipped with the **Hermitian inner product** (also called the sesquilinear inner product). Given two column vectors $\boldsymbol{\phi}, \boldsymbol{\psi} \in \mathbb{C}^d$:

$$\boldsymbol{\phi} = \begin{bmatrix} \phi_1 \\ \phi_2 \\ \vdots \\ \phi_d \end{bmatrix}, \qquad \boldsymbol{\psi} = \begin{bmatrix} \psi_1 \\ \psi_2 \\ \vdots \\ \psi_d \end{bmatrix}$$

their Hermitian inner product is defined as:

$$\langle \phi | \psi \rangle \equiv \boldsymbol{\phi}^\dagger \boldsymbol{\psi} = \sum_{j=1}^{d} \phi_j^* \psi_j$$

where:
- $(\cdot)^*$ denotes complex conjugation (for $z = a + bi$ with $a, b \in \mathbb{R}$, $z^* = a - bi$),
- $(\cdot)^\dagger = ((\cdot)^*)^T$ denotes the **conjugate transpose** (Hermitian adjoint).

Why must we conjugate the first vector? If we forgot the complex conjugate and took $\boldsymbol{\psi}^T \boldsymbol{\psi}$ for $\boldsymbol{\psi} = [1, i]^T$, we would get $1^2 + i^2 = 0$ for a non-zero vector! Using $\boldsymbol{\psi}^\dagger \boldsymbol{\psi}$ guarantees a strictly positive-definite squared norm:

$$\|\psi\|^2 = \langle \psi | \psi \rangle = \sum_{j=1}^{d} |\psi_j|^2 \ge 0, \qquad \|\psi\| = 0 \iff |\psi\rangle = \mathbf{0}$$

where $|z|^2 = z^* z = a^2 + b^2$ is the squared modulus of $z \in \mathbb{C}$.

Key properties of the Hermitian inner product (for any complex scalars $c_1, c_2 \in \mathbb{C}$):
1. **Conjugate symmetry:** $\langle \phi | \psi \rangle = \langle \psi | \phi \rangle^*$.
2. **Linearity in the second argument (ket):** $\langle \phi | (c_1 |\psi_1\rangle + c_2 |\psi_2\rangle) = c_1 \langle \phi | \psi_1 \rangle + c_2 \langle \phi | \psi_2 \rangle$.
3. **Antilinearity in the first argument (bra):** $\langle (c_1 \phi_1 + c_2 \phi_2) | \psi \rangle = c_1^* \langle \phi_1 | \psi \rangle + c_2^* \langle \phi_2 | \psi \rangle$.
4. **Orthogonality:** $|\phi\rangle$ and $|\psi\rangle$ are orthogonal if and only if $\langle \phi | \psi \rangle = 0$.

### 2.2 Normalization Condition

Every valid pure quantum state vector $|\psi\rangle \in \mathcal{H}$ must be normalized to unit length:

$$\langle \psi | \psi \rangle = 1$$

Just as FEA codes mass-normalize mode shapes ($\boldsymbol{\phi}_n^T \mathbf{M} \boldsymbol{\phi}_n = 1$) to remove arbitrary scale ambiguity, normalizing $|\psi\rangle$ ensures total probability sums to $100\%$.

---

## 3. Dirac Bra-Ket Notation: An Engineer's Rosetta Stone

Paul Dirac split the inner product "bracket" $\langle \phi | \psi \rangle$ into two halves: a **bra** $\langle \phi |$ and a **ket** $|\psi\rangle$. Every symbol in Dirac notation has an exact matrix-algebra translation:

| Dirac Object | Name | Matrix Representation ($\mathbb{C}^d$) | Dimensions | Mechanical Engineering Parallel |
| :--- | :--- | :--- | :--- | :--- |
| $\vert\psi\rangle$ | **Ket** | Column vector $\boldsymbol{\psi}$ | $d \times 1$ | Nodal displacement vector $\mathbf{u}$ or mode shape $\boldsymbol{\phi}_n$ |
| $\langle \phi \vert$ | **Bra** | Conjugate-transpose row vector $\boldsymbol{\phi}^\dagger$ | $1 \times d$ | Transposed mode shape $\boldsymbol{\phi}_n^T$ (or $\boldsymbol{\phi}_n^T \mathbf{M}$) |
| $\langle \phi \vert \psi \rangle$ | **Inner product** | Scalar $\boldsymbol{\phi}^\dagger \boldsymbol{\psi} = \sum_j \phi_j^* \psi_j$ | $1 \times 1$ ($\in \mathbb{C}$) | Modal projection $q_n = \boldsymbol{\phi}_n^T \mathbf{M} \mathbf{u}$ |
| $\vert\phi\rangle\langle \psi\vert$ | **Outer product** | Matrix $\boldsymbol{\phi}\boldsymbol{\psi}^\dagger$ with entries $\phi_j \psi_k^*$ | $d \times d$ | Rank-1 dyadic product $\mathbf{n}_j \mathbf{n}_j^T$ in stress tensor |
| $\hat{A}\vert\psi\rangle$ | **Operator action** | Matrix-vector product $\mathbf{A}\boldsymbol{\psi}$ | $d \times 1$ | Traction vector $\mathbf{t} = \boldsymbol{\sigma}\mathbf{n}$ or elastic force $\mathbf{f} = \mathbf{K}\mathbf{u}$ |
| $\langle \phi \vert \hat{A} \vert \psi \rangle$ | **Matrix element** | Scalar $\boldsymbol{\phi}^\dagger \mathbf{A} \boldsymbol{\psi}$ | $1 \times 1$ ($\in \mathbb{C}$) | Normal stress $\mathbf{v}^T \boldsymbol{\sigma} \mathbf{v}$ or modal stiffness $\boldsymbol{\phi}_m^T \mathbf{K} \boldsymbol{\phi}_n$ |

### 3.1 Projection Operators & Resolution of the Identity

For any orthonormal basis $\{|e_1\rangle, |e_2\rangle, \dots, |e_d\rangle\}$ satisfying $\langle e_j | e_k \rangle = \delta_{jk}$, the outer product $\hat{P}_j = |e_j\rangle\langle e_j|$ is a **projection operator** onto basis state $|e_j\rangle$:

$$\hat{P}_j |\psi\rangle = |e_j\rangle\langle e_j | \psi \rangle = (\langle e_j | \psi \rangle)\,|e_j\rangle$$

Summing all orthogonal projectors recovers the $d \times d$ identity operator $\mathbf{I}$ (**completeness relation** or **resolution of the identity**):

$$\sum_{j=1}^{d} |e_j\rangle\langle e_j| = \mathbf{I}$$

Multiplying any state $|\psi\rangle$ on the left by $\mathbf{I}$ automatically produces its basis expansion:

$$|\psi\rangle = \mathbf{I}|\psi\rangle = \sum_{j=1}^{d} |e_j\rangle\langle e_j | \psi \rangle = \sum_{j=1}^{d} c_j |e_j\rangle, \qquad c_j = \langle e_j | \psi \rangle$$

In continuum mechanics, the exact same completeness relation holds for the principal stress unit vectors: $\sum_{j=1}^{3} \mathbf{n}_j \mathbf{n}_j^T = \mathbf{I}_3$ (the $3 \times 3$ identity matrix).

<!-- FLOW_VISUAL: 3D Principal Stress Eigenvectors to Bra-Ket Projection | Duration: 8s | Conceptual visualization comparing Cauchy stress spectral decomposition (sum sigma_j n_j n_j^T) to Hilbert-space outer-product projectors (|n_j><n_j|); unlike deterministic stress tractions, quantum measurement collapses probabilistically by Born's rule -->

---

## 4. The Qubit State Space ($\mathbb{C}^2$) & Born's Rule

The simplest non-trivial quantum system is a **qubit** (quantum bit), whose state lives in the two-dimensional complex Hilbert space $\mathcal{H} = \mathbb{C}^2$.

### 4.1 Computational Basis and Superposition

We define the **computational basis** (also called the $Z$-basis, the eigenbasis of the Pauli-$\sigma_z$ operator introduced in Lesson 1.2):

$$|0\rangle = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad |1\rangle = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$$

These vectors are orthonormal: $\langle 0 | 0 \rangle = \langle 1 | 1 \rangle = 1$ and $\langle 0 | 1 \rangle = \langle 1 | 0 \rangle = 0$.

A general normalized single-qubit state is a complex linear combination (**superposition**) of $|0\rangle$ and $|1\rangle$:

$$|\psi\rangle = \alpha |0\rangle + \beta |1\rangle = \begin{bmatrix} \alpha \\ \beta \end{bmatrix}, \qquad \alpha, \beta \in \mathbb{C}, \qquad |\alpha|^2 + |\beta|^2 = 1$$

where $\alpha = \langle 0 | \psi \rangle$ and $\beta = \langle 1 | \psi \rangle$ are complex **probability amplitudes**.

Another ubiquitous orthonormal basis is the **Hadamard ($X$) basis** (eigenbasis of the Pauli-$\sigma_x$ operator):

$$|+\rangle = \frac{1}{\sqrt{2}}\big(|0\rangle + |1\rangle\big) = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad |-\rangle = \frac{1}{\sqrt{2}}\big(|0\rangle - |1\rangle\big) = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}$$

Look closely at $|+\rangle$ and $|-\rangle$: they are algebraically identical to the **symmetric (in-phase)** and **antisymmetric (out-of-phase)** normal modes of two identical coupled spring-mass oscillators!

<!-- FLOW_VISUAL: Coupled 2-DOF Modal Superposition to Qubit State Space | Duration: 8s | Conceptual visualization linking real symmetric/antisymmetric vibration modes (phi_1, phi_2) to orthonormal basis states (|+>, |->); exact dynamics require solving M*x_ddot + K*x = 0 and U(t) = exp(-i*H*t) -->

### 4.2 Born's Rule (Connecting Amplitudes to Probabilities)

When we measure a qubit in an orthonormal basis $\{|b_0\rangle, |b_1\rangle\}$, **Born's rule** states that the probability of obtaining outcome $b_k$ is the squared modulus of the inner product:

$$P(b_k) = |\langle b_k | \psi \rangle|^2$$

In the computational basis $\{|0\rangle, |1\rangle\}$:

$$P(0) = |\langle 0 | \psi \rangle|^2 = |\alpha|^2, \qquad P(1) = |\langle 1 | \psi \rangle|^2 = |\beta|^2, \qquad P(0) + P(1) = |\alpha|^2 + |\beta|^2 = 1$$

Immediately after yielding outcome $0$, the post-measurement state collapses to $|0\rangle$; if it yields $1$, it collapses to $|1\rangle$.

### 4.3 Global Phase vs. Relative Phase

Because any normalized qubit satisfies $|\alpha|^2 + |\beta|^2 = 1$, we can parameterize it using polar angles $\theta \in [0, \pi]$, relative phase $\varphi \in [0, 2\pi)$, and global phase $\gamma \in [0, 2\pi)$:

$$|\psi\rangle = e^{i\gamma}\!\left(\cos\!\frac{\theta}{2}\,|0\rangle + e^{i\varphi}\sin\!\frac{\theta}{2}\,|1\rangle\right)$$

- **Global phase $e^{i\gamma}$ is physically unobservable:** For any measurement basis vector $|b\rangle$, $|\langle b | (e^{i\gamma}|\psi\rangle)|^2 = |e^{i\gamma}|^2 |\langle b | \psi \rangle|^2 = 1 \cdot |\langle b | \psi \rangle|^2$.
- **Relative phase $e^{i\varphi}$ IS physically observable:** Although $|\cos(\theta/2)|^2$ and $|e^{i\varphi}\sin(\theta/2)|^2$ are independent of $\varphi$ in the computational basis $\{|0\rangle, |1\rangle\}$, measuring in a rotated basis such as $\{|+\rangle, |-\rangle\}$ mixes the amplitudes and causes constructive or destructive interference depending on $\varphi$!

<!-- FLOW_VISUAL: Relative Complex Phase Interference in Rotated Bases | Duration: 9s | Conceptual visualization illustrating why two states with identical computational-basis magnitudes (|3/5|, |4/5|) yield different Hadamard-basis probabilities (0.50 vs 0.98) due to relative phase phi = pi/2 vs 0 -->

---

## 5. Worked Numerical Examples

Every numerical result below can be reproduced in Python using NumPy/SciPy (see Project 1 for executable code).

### Worked Example 1: 2-DOF Coupled Spring-Mass Oscillator & the Hadamard Basis

**Problem:** Consider two identical masses $m = 1.0\text{ kg}$ anchored to rigid walls by springs of stiffness $k = 1.0\text{ N/m}$ and linked by a coupling spring $k_c = 0.5\text{ N/m}$.
1. Construct $\mathbf{M}$ and $\mathbf{K}$ and solve $\mathbf{K}\boldsymbol{\phi}_n = \lambda_n \mathbf{M}\boldsymbol{\phi}_n$.
2. Decompose the initial state $\mathbf{u}(0) = [1.0, 0.0]^T\text{ m}$ (with $\dot{\mathbf{u}}(0) = \mathbf{0}$) into the mass-orthonormal modal basis and compare with expanding $|0\rangle$ in the $\{|+\rangle, |-\rangle\}$ basis.

**Solution:**

1. **System matrices:**
   $$\mathbf{M} = \begin{bmatrix} 1.0 & 0 \\ 0 & 1.0 \end{bmatrix}\text{ kg}, \qquad \mathbf{K} = \begin{bmatrix} k + k_c & -k_c \\ -k_c & k + k_c \end{bmatrix} = \begin{bmatrix} 1.5 & -0.5 \\ -0.5 & 1.5 \end{bmatrix}\text{ N/m}$$

2. **Eigenvalues:** Solve $\det(\mathbf{K} - \lambda \mathbf{M}) = 0$:
   $$(1.5 - \lambda)^2 - (-0.5)^2 = (1.0 - \lambda)(2.0 - \lambda) = 0$$
   - $\lambda_1 = 1.0\text{ rad}^2/\text{s}^2 \implies \omega_1 = 1.0\text{ rad/s}$ (symmetric mode)
   - $\lambda_2 = 2.0\text{ rad}^2/\text{s}^2 \implies \omega_2 = \sqrt{2} \approx 1.4142\text{ rad/s}$ (antisymmetric mode)

3. **Mass-orthonormal eigenvectors:**
   $$\boldsymbol{\phi}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix} \equiv |+\rangle, \qquad \boldsymbol{\phi}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix} \equiv |-\rangle$$
   Verification: $\boldsymbol{\phi}_1^T \mathbf{M} \boldsymbol{\phi}_1 = 1$, $\boldsymbol{\phi}_2^T \mathbf{M} \boldsymbol{\phi}_2 = 1$, and $\boldsymbol{\phi}_1^T \mathbf{M} \boldsymbol{\phi}_2 = \frac{1}{2}(1 - 1) = 0$.

4. **Modal decomposition of $\mathbf{u}(0) = [1, 0]^T$:**
   $$q_1(0) = \boldsymbol{\phi}_1^T \mathbf{M} \mathbf{u}(0) = \frac{1}{\sqrt{2}}, \qquad q_2(0) = \boldsymbol{\phi}_2^T \mathbf{M} \mathbf{u}(0) = \frac{1}{\sqrt{2}}$$
   Thus:
   $$\mathbf{u}(0) = \frac{1}{\sqrt{2}}\boldsymbol{\phi}_1 + \frac{1}{\sqrt{2}}\boldsymbol{\phi}_2 \quad \Longleftrightarrow \quad |0\rangle = \frac{1}{\sqrt{2}}|+\rangle + \frac{1}{\sqrt{2}}|-\rangle$$
   As time evolves freely, the two modes oscillate at slightly different frequencies $\omega_1$ and $\omega_2$. Applying the sum-to-product trig identities $\cos A + \cos B = 2\cos\!\frac{A-B}{2}\cos\!\frac{A+B}{2}$ and $\cos A - \cos B = 2\sin\!\frac{B-A}{2}\sin\!\frac{A+B}{2}$ splits each displacement into a slow beat envelope times a fast carrier:
   $$u_1(t) = \frac{1}{2}\big(\cos(\omega_1 t) + \cos(\omega_2 t)\big) = \cos\!\left(\frac{\omega_2 - \omega_1}{2}t\right)\cos\!\left(\frac{\omega_2 + \omega_1}{2}t\right)$$
   $$u_2(t) = \frac{1}{2}\big(\cos(\omega_1 t) - \cos(\omega_2 t)\big) = \sin\!\left(\frac{\omega_2 - \omega_1}{2}t\right)\sin\!\left(\frac{\omega_2 + \omega_1}{2}t\right)$$
   Total mechanical energy stays strictly constant at $E_{\text{tot}} = \frac{1}{2}(k + k_c)u_1(0)^2 = \frac{1}{2}(1.0 + 0.5)(1.0)^2 = 0.75\text{ J}$, while energy sloshes periodically between Mass 1 and Mass 2 at beat angular frequency $\Omega_{\text{beat}} = \omega_2 - \omega_1$. In **Project 1**, you will compare this classical beat envelope directly to a 1-qubit Rabi oscillation!

---

### Worked Example 2: 3D Cauchy Stress Spectral Decomposition in Bra-Ket Form

**Problem:** A structural component experiences the following 3D Cauchy stress state (in $\text{MPa}$):

$$\boldsymbol{\sigma} = \begin{bmatrix} 50 & 40 & 0 \\ 40 & 110 & 0 \\ 0 & 0 & 20 \end{bmatrix}\text{ MPa}$$

1. Find the principal stresses $\sigma_j$ and orthonormal principal directions $|n_j\rangle$.
2. Express $\boldsymbol{\sigma}$ in Dirac outer-product form $\hat{\boldsymbol{\sigma}} = \sum_{j=1}^3 \sigma_j |n_j\rangle\langle n_j|$.
3. Compute the normal stress $\langle v | \hat{\boldsymbol{\sigma}} | v \rangle$ along $|v\rangle = [1, 0, 0]^T$ using the spectral expansion.

**Solution:**

1. **Eigenvalues:** Because the $z$-direction is decoupled, $\sigma_3 = 20\text{ MPa}$ with $|n_3\rangle = [0, 0, 1]^T$. For the upper-left $2 \times 2$ block, the mean stress is $\frac{50 + 110}{2} = 80\text{ MPa}$, half-difference is $\frac{110 - 50}{2} = 30\text{ MPa}$, and shear is $40\text{ MPa}$, giving Mohr's circle radius $R = \sqrt{30^2 + 40^2} = 50\text{ MPa}$:
   $$\sigma_1 = 80 + 50 = 130\text{ MPa}, \qquad \sigma_2 = 80 - 50 = 30\text{ MPa}$$
   Trace check (first stress invariant): $I_1 = 50 + 110 + 20 = 180 = 130 + 30 + 20\text{ MPa}$.

2. **Principal eigenvectors:**
   - For $\sigma_1 = 130\text{ MPa}$: $(\boldsymbol{\sigma} - 130\mathbf{I})\mathbf{n}_1 = \mathbf{0} \implies -80 n_{1x} + 40 n_{1y} = 0 \implies |n_1\rangle = \frac{1}{\sqrt{5}}\begin{bmatrix} 1 \\ 2 \\ 0 \end{bmatrix}$.
   - For $\sigma_2 = 30\text{ MPa}$: $(\boldsymbol{\sigma} - 30\mathbf{I})\mathbf{n}_2 = \mathbf{0} \implies 20 n_{2x} + 40 n_{2y} = 0 \implies |n_2\rangle = \frac{1}{\sqrt{5}}\begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix}$.
   - For $\sigma_3 = 20\text{ MPa}$: $|n_3\rangle = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}$.

3. **Outer-product spectral reconstruction:**
   $$\hat{\boldsymbol{\sigma}} = 130\,|n_1\rangle\langle n_1| + 30\,|n_2\rangle\langle n_2| + 20\,|n_3\rangle\langle n_3|$$
   $$= \frac{130}{5}\begin{bmatrix} 1 & 2 & 0 \\ 2 & 4 & 0 \\ 0 & 0 & 0 \end{bmatrix} + \frac{30}{5}\begin{bmatrix} 4 & -2 & 0 \\ -2 & 1 & 0 \\ 0 & 0 & 0 \end{bmatrix} + 20\begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 50 & 40 & 0 \\ 40 & 110 & 0 \\ 0 & 0 & 20 \end{bmatrix}\text{ MPa}$$

4. **Expectation-value parallel (normal stress along $|v\rangle = [1, 0, 0]^T$):**
   Projections: $\langle n_1 | v \rangle = \frac{1}{\sqrt{5}}$, $\langle n_2 | v \rangle = -\frac{2}{\sqrt{5}}$, $\langle n_3 | v \rangle = 0$.
   $$\sigma_{nn} = \langle v | \hat{\boldsymbol{\sigma}} | v \rangle = \sum_{j=1}^{3} \sigma_j |\langle n_j | v \rangle|^2 = 130\!\left(\frac{1}{5}\right) + 30\!\left(\frac{4}{5}\right) + 20(0) = 26 + 24 = 50\text{ MPa} = \sigma_{xx}$$

---

### Worked Example 3: Normalization, Complex Inner Products & Relative Phase Interference

**Problem:** Consider the unnormalized qubit ket $|\tilde{\psi}\rangle = \begin{bmatrix} 3 \\ 4i \end{bmatrix}$.
1. Normalize $|\tilde{\psi}\rangle$ to obtain $|\psi\rangle$ and compute measurement probabilities $P(0)$ and $P(1)$.
2. Compute $P(+)$ and $P(-)$ in the Hadamard basis $\{|+\rangle, |-\rangle\}$.
3. Compare with $|\phi\rangle = \frac{3}{5}|0\rangle + \frac{4}{5}|1\rangle$ (identical computational-basis probabilities, zero relative phase).

**Solution:**

1. **Normalization:**
   $$\langle \tilde{\psi} | \tilde{\psi} \rangle = (3^*)(3) + (4i)^*(4i) = 9 + (-4i)(4i) = 9 + 16 = 25 \implies \|\tilde{\psi}\| = 5$$
   $$|\psi\rangle = \frac{1}{5}\begin{bmatrix} 3 \\ 4i \end{bmatrix} = \frac{3}{5}|0\rangle + \frac{4i}{5}|1\rangle$$
   Check Born's rule in the computational basis:
   $$P(0) = \left|\frac{3}{5}\right|^2 = \frac{9}{25} = 0.36, \qquad P(1) = \left|\frac{4i}{5}\right|^2 = \frac{16}{25} = 0.64, \qquad P(0) + P(1) = 1.00$$

2. **Measurement of $|\psi\rangle$ in the $\{|+\rangle, |-\rangle\}$ basis:**
   $$\langle + | \psi \rangle = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \end{bmatrix}\begin{bmatrix} 3/5 \\ 4i/5 \end{bmatrix} = \frac{3 + 4i}{5\sqrt{2}}$$
   $$P_{\psi}(+) = |\langle + | \psi \rangle|^2 = \frac{3^2 + 4^2}{50} = \frac{25}{50} = 0.50, \qquad P_{\psi}(-) = \left|\frac{3 - 4i}{5\sqrt{2}}\right|^2 = \frac{25}{50} = 0.50$$

3. **Comparison with $|\phi\rangle = \frac{3}{5}|0\rangle + \frac{4}{5}|1\rangle$:**
   In the computational basis, $|\phi\rangle$ has the **exact same probabilities**: $P_{\phi}(0) = 0.36$ and $P_{\phi}(1) = 0.64$.
   Yet in the Hadamard basis:
   $$\langle + | \phi \rangle = \frac{3 + 4}{5\sqrt{2}} = \frac{7}{5\sqrt{2}} \implies P_{\phi}(+) = \frac{49}{50} = 0.98, \qquad P_{\phi}(-) = \left|\frac{3 - 4}{5\sqrt{2}}\right|^2 = \frac{1}{50} = 0.02$$

**Engineering Takeaway:** A classical probability table $[0.36, 0.64]$ cannot distinguish $|\psi\rangle$ from $|\phi\rangle$. Only the complex relative phase ($\varphi = \pi/2$ vs. $\varphi = 0$) explains why $|\phi\rangle$ constructively interferes along $|+\rangle$ ($98\%$) while $|\psi\rangle$ splits evenly ($50\%/50\%$).

---

## 6. Where the Classical Analogy Breaks Down (Physics Integrity Check)

Engineering analogies accelerate intuition, but honest engineers always check where a model loses validity:

1. **Deterministic Continuous Readout vs. Probabilistic Collapse:**
   - In simulation, a numerical ODE solver computes $u_1(t)$ and $u_2(t)$ simultaneously to solver/floating-point precision; on physical hardware, accelerometers measure both channels' continuous accelerations simultaneously (yielding displacements via drift-prone double integration, limited by sensor noise, ADC quantization, and finite bandwidth rather than quantum collapse).
   - Measuring a single qubit yields only one binary bit ($0$ or $1$) and collapses $|\psi\rangle$. Estimating $|\alpha|^2$ to statistical precision $\epsilon$ requires repeating the entire state preparation and measurement $N_{\text{shots}} = O(1/\epsilon^2)$ times (shot noise scales as $1/\sqrt{N_{\text{shots}}}$).
2. **Linear vs. Exponential State-Space Scaling:**
   - Coupling $N$ classical spring-mass oscillators gives an $N$-dimensional displacement space (or $2N$-dimensional phase space). Adding one oscillator adds 1 DOF.
   - Combining $n$ qubits via the tensor product (Module 2) creates a Hilbert space of dimension $2^n$. Adding one qubit **doubles** the state-space dimension—enabling entanglement, which has no classical spring-mass counterpart.
3. **Ideal State Vectors vs. Real NISQ Hardware:**
   - This lesson models ideal, isolated pure states $|\psi\rangle \in \mathbb{C}^d$. Real Noisy Intermediate-Scale Quantum (NISQ) processors suffer from amplitude damping ($T_1$), dephasing ($T_2$), gate errors, and readout errors. Reaching fault-tolerant quantum computation requires quantum error correction with substantial physical-to-logical qubit overhead—meaning today's classical FEA and dynamics solvers remain far faster and more accurate for practical engineering simulations.

---

## 7. Formula & Concept Quick-Reference Cheat Sheet

| Quantity / Law | Mathematical Formula | Plain-English Meaning & Units | Mechanical Engineering Twin |
| :--- | :--- | :--- | :--- |
| **Normalized State Ket** | $\lvert\psi\rangle = \alpha\lvert 0\rangle + \beta\lvert 1\rangle$, $\lvert\alpha\rvert^2 + \lvert\beta\rvert^2 = 1$ | Unit column vector of complex probability amplitudes (dimensionless) | Unit-norm normalized mode-shape vector $\boldsymbol{\phi}^T\mathbf{M}\boldsymbol{\phi} = 1$ |
| **Bra Dual Vector** | $\langle\phi\rvert = (\lvert\phi\rangle)^\dagger = [\phi_1^*,\; \phi_2^*,\;\dots]$ | Transpose to row vector AND flip $+i \leftrightarrow -i$ | Row mode vector $\boldsymbol{\phi}_m^T$ |
| **Inner Product (Overlap)** | $\langle\phi\vert\psi\rangle = \sum_j \phi_j^* \psi_j \in \mathbb{C}$ | Measures directional alignment; zero iff orthogonal | Generalized modal inner product $\boldsymbol{\phi}_m^T \mathbf{M} \mathbf{u}$ |
| **Born's Probability Rule** | $P(j) = \lvert\langle j\vert\psi\rangle\rvert^2$ | Measurement probability equals squared amplitude magnitude | Mass-weighted squared-displacement share $q_j^2 / \sum_n q_n^2$ (when all velocities $\dot{q}_j = 0$, this equals the modal energy fraction if all $\omega_j > 0$ are equal, or approximately for weak coupling $k_c \ll k$; in general, $E_j / E_{\text{tot}} = \omega_j^2 A_j^2 / \sum_n \omega_n^2 A_n^2$ where $A_j^2 = q_j^2 + \dot{q}_j^2 / \omega_j^2$ for $\omega_j > 0$) |
| **Projector & Identity** | $\hat{P}_j = \lvert j\rangle\langle j\rvert$, $\sum_j \lvert j\rangle\langle j\rvert = \mathbf{I}$ | Rank-1 directional shadow; completeness decomposes any vector | Modal expansion matrix $\sum_j \boldsymbol{\phi}_j \boldsymbol{\phi}_j^T \mathbf{M} = \mathbf{I}$ |
| **Relative Phase Shift** | $\lvert\psi\rangle \sim \lvert\alpha\rvert\lvert 0\rangle + \lvert\beta\rvert e^{i\varphi}\lvert 1\rangle$ | Physically observable phase difference $\varphi$ driving interference | Relative phase lag between two coupled spring-mass modes |

---

## 8. Common Engineering Misconceptions & Pitfalls

| Pitfall / Mistake | Why It Breaks Math or Physics | Safe Engineering Habit |
| :--- | :--- | :--- |
| Forgetting complex conjugation in $\langle\phi\vert\psi\rangle$ | Produces $\alpha^2 + \beta^2$ instead of $\lvert\alpha\rvert^2 + \lvert\beta\rvert^2$; squared norm can even go negative! | Always flip signs on all $i$'s whenever converting a ket $\lvert\phi\rangle$ to a bra $\langle\phi\rvert$. |
| Dropping normalization denominator $\sqrt{\lvert\alpha\rvert^2+\lvert\beta\rvert^2}$ | Probabilities sum to $N \neq 1$, breaking Born's rule conservation law. | Check $\sum P(j) = 1.0000$ at the end of every vector step. |
| Treating global phase $e^{i\gamma}\lvert\psi\rangle$ as measurable | Cancels identically inside every probability $\lvert e^{i\gamma}\langle j\vert\psi\rangle\rvert^2 = \lvert\langle j\vert\psi\rangle\rvert^2$. | Ignore overall constant phase factors, but NEVER drop relative phase differences between $\lvert 0\rangle$ and $\lvert 1\rangle$! |
| Confusing classical bit array $[p_0, p_1]$ with quantum superposition | Loses cross-interference $2\,\text{Re}(\alpha^*\beta)$ measured in rotated bases such as $\lvert\pm\rangle$. | Track complex amplitudes $(\alpha, \beta)$ right up until final Born squaring. |

---

## 9. Self-Check Practice Problems

### Problem 1 — Complex Normalization & Born Odds
Given the unnormalized state $\lvert\tilde{\psi}\rangle = (1 + i)\lvert 0\rangle + 2i\lvert 1\rangle$, normalize it to $\lvert\psi\rangle$ and compute $P(0)$, $P(1)$, and $P(+)$ in the Hadamard basis $\lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Squared norm:**
   $$\langle\tilde{\psi}\vert\tilde{\psi}\rangle = \lvert 1+i\rvert^2 + \lvert 2i\rvert^2 = (1^2 + 1^2) + (0^2 + 2^2) = 2 + 4 = 6$$
2. **Normalized state:**
   $$\lvert\psi\rangle = \frac{1 + i}{\sqrt{6}}\lvert 0\rangle + \frac{2i}{\sqrt{6}}\lvert 1\rangle$$
3. **Computational probabilities:**
   $$P(0) = \frac{2}{6} = \frac{1}{3} \approx 33.3\%, \qquad P(1) = \frac{4}{6} = \frac{2}{3} \approx 66.7\%, \qquad P(0)+P(1) = 1.000\;\checkmark$$
4. **Hadamard probability $P(+)$:**
   $$\langle +\vert\psi\rangle = \frac{1}{\sqrt{2}}\left(\frac{1+i}{\sqrt{6}} + \frac{2i}{\sqrt{6}}\right) = \frac{1 + 3i}{\sqrt{12}} \implies P(+) = \frac{1^2 + 3^2}{12} = \frac{10}{12} = \mathbf{\frac{5}{6} \approx 83.3\%}$$

</details>

### Problem 2 — Modal Basis Expansion in $\mathbb{R}^2$
An engineering displacement vector is $\mathbf{u} = [5,\; 1]^T$. Expand $\mathbf{u}$ in the orthonormal Hadamard basis $\boldsymbol{\phi}_+ = \frac{1}{\sqrt{2}}[1, 1]^T$ and $\boldsymbol{\phi}_- = \frac{1}{\sqrt{2}}[1, -1]^T$, verify reconstruction $\mathbf{u} = c_+\boldsymbol{\phi}_+ + c_-\boldsymbol{\phi}_-$, and check Parseval's energy equality $\mathbf{u}^T\mathbf{u} = c_+^2 + c_-^2$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Modal coefficients:**
   $$c_+ = \boldsymbol{\phi}_+^T \mathbf{u} = \frac{5 + 1}{\sqrt{2}} = \frac{6}{\sqrt{2}} = 3\sqrt{2}, \qquad c_- = \boldsymbol{\phi}_-^T \mathbf{u} = \frac{5 - 1}{\sqrt{2}} = \frac{4}{\sqrt{2}} = 2\sqrt{2}$$
2. **Reconstruction:**
   $$3\sqrt{2}\cdot\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix} + 2\sqrt{2}\cdot\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix} = \begin{bmatrix}3\\3\end{bmatrix} + \begin{bmatrix}2\\-2\end{bmatrix} = \begin{bmatrix}5\\1\end{bmatrix} = \mathbf{u}\;\checkmark$$
3. **Parseval length check:** $\mathbf{u}^T\mathbf{u} = 5^2 + 1^2 = 26$, and $c_+^2 + c_-^2 = 18 + 8 = \mathbf{26}\;\checkmark$.

</details>

### Problem 3 — Outer-Product Projector & Completeness
Form the $2\times 2$ outer-product projector matrix $\hat{P}_+ = \lvert +\rangle\langle +\rvert$ and verify $\hat{P}_+^2 = \hat{P}_+$ and $\hat{P}_+ + \hat{P}_- = \mathbf{I}$ where $\hat{P}_- = \lvert -\rangle\langle -\rvert$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Explicit matrices:**
   $$\hat{P}_+ = \frac{1}{2}\begin{bmatrix}1\\1\end{bmatrix}[1,\; 1] = \frac{1}{2}\begin{bmatrix}1 & 1\\ 1 & 1\end{bmatrix}, \qquad \hat{P}_- = \frac{1}{2}\begin{bmatrix}1\\-1\end{bmatrix}[1,\; -1] = \frac{1}{2}\begin{bmatrix}1 & -1\\ -1 & 1\end{bmatrix}$$
2. **Idempotence check:**
   $$\hat{P}_+^2 = \frac{1}{4}\begin{bmatrix}1 & 1\\ 1 & 1\end{bmatrix}\begin{bmatrix}1 & 1\\ 1 & 1\end{bmatrix} = \frac{1}{4}\begin{bmatrix}2 & 2\\ 2 & 2\end{bmatrix} = \frac{1}{2}\begin{bmatrix}1 & 1\\ 1 & 1\end{bmatrix} = \hat{P}_+\;\checkmark$$
3. **Resolution of identity:**
   $$\hat{P}_+ + \hat{P}_- = \frac{1}{2}\begin{bmatrix}2 & 0\\ 0 & 2\end{bmatrix} = \begin{bmatrix}1 & 0\\ 0 & 1\end{bmatrix} = \mathbf{I}\;\checkmark$$

</details>

### Problem 4 — Relative Phase Interference Sensitivity
Compare $\lvert\psi_a\rangle = \frac{1}{\sqrt{5}}\lvert 0\rangle + \frac{2}{\sqrt{5}}\lvert 1\rangle$ and $\lvert\psi_b\rangle = \frac{1}{\sqrt{5}}\lvert 0\rangle - \frac{2}{\sqrt{5}}\lvert 1\rangle$. Show both yield identical computational probabilities $P(0), P(1)$, yet opposite probabilities $P(+)$ and $P(-)$ in the Hadamard basis.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Computational basis:** Both satisfy $P(0) = 1/5 = 20\%$ and $P(1) = 4/5 = 80\%$.
2. **For $\lvert\psi_a\rangle$:**
   $$P_a(+) = \left\lvert\frac{1 + 2}{\sqrt{10}}\right\rvert^2 = \frac{9}{10} = \mathbf{90\%}, \qquad P_a(-) = \left\lvert\frac{1 - 2}{\sqrt{10}}\right\rvert^2 = \frac{1}{10} = \mathbf{10\%}$$
3. **For $\lvert\psi_b\rangle$:**
   $$P_b(+) = \left\lvert\frac{1 - 2}{\sqrt{10}}\right\rvert^2 = \frac{1}{10} = \mathbf{10\%}, \qquad P_b(-) = \left\lvert\frac{1 + 2}{\sqrt{10}}\right\rvert^2 = \frac{9}{10} = \mathbf{90\%}$$
   Flipping relative phase $\pi$ completely reverses constructive vs. destructive interference along $\lvert\pm\rangle$!

</details>

---

## 10. Summary & Next Steps

- **Key Equations to Keep Handy:**
  - Hermitian inner product: $\langle \phi | \psi \rangle = \sum_j \phi_j^* \psi_j$
  - Normalization & Born's rule: $\sum_j |\langle j | \psi \rangle|^2 = 1$, $P(j) = |\langle j | \psi \rangle|^2$
  - Resolution of the identity: $\sum_j |j\rangle\langle j| = \mathbf{I}$
- **Check Your Understanding:** Complete the 5-question self-grading quiz in `curriculum/module_01_foundations/quiz_01.json`.
- **Hands-On Verification:** Open and run `projects/project_01_coupled_oscillator_vs_qubit/notebook.ipynb` (and `simulation.py`) to compare the exact 2-DOF coupled oscillator against a Qiskit 1-qubit Rabi oscillation, including finite-shot sampling noise!
