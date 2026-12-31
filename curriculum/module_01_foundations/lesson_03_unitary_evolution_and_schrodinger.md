# Module 1, Lesson 3: Unitary Evolution & the Schrödinger Equation

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 1 — Foundations (Linear Algebra, Modal Analysis Bridge, State Vectors & Unitary Evolution)  
**Estimated Reading & Problem Time:** 65–80 minutes  
**Paired Interactive Lab:** `web/lesson_03.html` (`Exact Qiskit Verification & Lab`)

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Contrast **observables** ($\hat{A} = \hat{A}^\dagger$, measurement instruments with real eigenvalues) with **unitary operators** ($U^\dagger U = U U^\dagger = I$, reversible, probability-preserving motions in Hilbert space), anchored to orthogonal coordinate rotations $R^T R = I$.
2. Prove step by step why unitary evolution preserves vector norms, pairwise inner products $\langle \phi'\vert\psi'\rangle = \langle\phi\vert\psi\rangle$, and $90^\circ$ orthogonality, and distinguish lossless gates ($H, S, T, R_x, R_y, R_z$) from non-unitary contraction matrices ($D = \text{diag}(1, 0.5)$).
3. Derive from the infinite Taylor series why $e^{-i\theta\,\hat{\mathbf{n}}\cdot\vec{\sigma}} = (\cos\theta) I - i(\sin\theta)(\hat{\mathbf{n}}\cdot\vec{\sigma})$ holds for any Pauli unit axis $\hat{\mathbf{n}}$, and evaluate composed $R_z(\beta)R_x(\gamma)$ gate chains cleanly.
4. Connect 2-DOF undamped coupled spring-mass modal propagation ($M\ddot{\mathbf{u}} + K\mathbf{u} = 0$) to the quantum **time-dependent Schrödinger equation** $i\hbar \frac{d}{dt}\lvert\psi(t)\rangle = \hat{H}\lvert\psi(t)\rangle$, linking Project 1's Rabi oscillation $P_1(t) = \sin^2(\Omega t/2)$ directly to $e^{-i(\Omega t/2)X}$.
5. Explain cleanly why global phase $e^{-iE_0 t/\hbar}$ leaves stationary eigenstates invariant in time, while multi-mode superpositions oscillate at difference beat frequencies $\omega_{21} = (E_2 - E_1)/\hbar$, and explain why real NISQ $T_1/T_2$ damping departs from ideal unitarity.

---

## 0. Basic Algebra Warm-Up: Rotating Arrows Without Stretching

In Lesson 1.1, we introduced normalized state arrows whose squared component lengths sum to $100\%$. In Lesson 1.2, we saw Hermitian matrices ($\hat{A} = \hat{A}^\dagger$) that describe physical measurements. Now we answer the next core engineering question: **what makes a legal time-evolution step?**

Every valid quantum logic gate or closed physical time step moves an input arrow $\lvert\psi(0)\rangle$ to an output arrow $\lvert\psi(t)\rangle = U\lvert\psi(0)\rangle$. Because probabilities before and after the step must both sum to exactly $1.0000$, a closed quantum evolution operator can **rotate or twist** an arrow in Hilbert space, **never shrink or stretch it**!

### 0.1 Engineering Bridge: 2D Rigid-Body Rotation ($R^T R = I$)

Consider rotating a 2D planar bracket or stress rosette counterclockwise by angle $\theta$ using ordinary $2\times 2$ trigonometry from engineering statics:

$$R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

Plug in our favorite Pythagorean $3\text{–}4\text{–}5$ right triangle ($\cos\theta = 3/5$, $\sin\theta = 4/5$, $\theta \approx 53.13^\circ$):

$$R = \frac{1}{5}\begin{bmatrix} 3 & -4 \\ 4 & 3 \end{bmatrix} = \begin{bmatrix} 3/5 & -4/5 \\ 4/5 & 3/5 \end{bmatrix}$$

Let us test what $R$ does to the East unit vector $\mathbf{e}_1 = [1,\; 0]^T$ and North unit vector $\mathbf{e}_2 = [0,\; 1]^T$:

$$R\mathbf{e}_1 = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix}, \qquad R\mathbf{e}_2 = \begin{bmatrix} -4/5 \\ 3/5 \end{bmatrix}$$

Check **two geometric invariants** directly with basic arithmetic:
1. **Unit lengths are unchanged:**
   $$\lVert R\mathbf{e}_1 \rVert^2 = \left(\frac{3}{5}\right)^2 + \left(\frac{4}{5}\right)^2 = \frac{9 + 16}{25} = \mathbf{1}, \qquad \lVert R\mathbf{e}_2 \rVert^2 = \left(-\frac{4}{5}\right)^2 + \left(\frac{3}{5}\right)^2 = \frac{16 + 9}{25} = \mathbf{1}$$
2. **The $90^\circ$ angle between East and North stays $90^\circ$:**
   $$(R\mathbf{e}_1)^T (R\mathbf{e}_2) = \left(\frac{3}{5}\right)\!\left(-\frac{4}{5}\right) + \left(\frac{4}{5}\right)\!\left(\frac{3}{5}\right) = -\frac{12}{25} + \frac{12}{25} = \mathbf{0}$$

Now check how you **undo** (invert) this rotation. Transpose $R$ by swapping rows and columns:

$$R^T = \frac{1}{5}\begin{bmatrix} 3 & 4 \\ -4 & 3 \end{bmatrix}$$

Multiply $R^T R$ entry by entry:

$$R^T R = \frac{1}{25}\begin{bmatrix} 3 & 4 \\ -4 & 3 \end{bmatrix}\begin{bmatrix} 3 & -4 \\ 4 & 3 \end{bmatrix} = \frac{1}{25}\begin{bmatrix} 9 + 16 & -12 + 12 \\ -12 + 12 & 16 + 9 \end{bmatrix} = \frac{1}{25}\begin{bmatrix} 25 & 0 \\ 0 & 25 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I$$

Look at the mechanical engineering payoff: solving $A^{-1}$ for a general FEA stiffness matrix can cost $O(N^3)$ arithmetic operations, yet inverting an **orthogonal coordinate transformation** $R$ costs **zero division or elimination**—its exact inverse is literally its transpose ($R^{-1} = R^T$)! Notice also that $\det(R) = (3/5)^2 - (-4/5)(4/5) = +1$, preserving oriented area without crushing or expanding material volume.

### 0.2 Worked Example 1: Verifying Orthogonality on Any Rigid Vector Pair

Let two arbitrary displaced truss vectors be $\mathbf{a} = [2,\; -1]^T$ ($\lVert\mathbf{a}\rVert^2 = 5$) and $\mathbf{b} = [1,\; 2]^T$ ($\mathbf{a}^T\mathbf{b} = 2 - 2 = 0$). Apply $R = \frac{1}{5}\begin{bmatrix}3 & -4 \\ 4 & 3\end{bmatrix}$ to both:
- $\mathbf{a}' = R\mathbf{a} = \frac{1}{5}\begin{bmatrix} 6 + 4 \\ 8 - 3 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} 10 \\ 5 \end{bmatrix} = \begin{bmatrix} 2 \\ 1 \end{bmatrix} \implies \lVert\mathbf{a}'\rVert^2 = 2^2 + 1^2 = \mathbf{5}$ (unchanged!).
- $\mathbf{b}' = R\mathbf{b} = \frac{1}{5}\begin{bmatrix} 3 - 8 \\ 4 + 6 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} -5 \\ 10 \end{bmatrix} = \begin{bmatrix} -1 \\ 2 \end{bmatrix} \implies \lVert\mathbf{b}'\rVert^2 = 1 + 4 = \mathbf{5}$ (unchanged!).
- Dot product after rotation: $(\mathbf{a}')^T\mathbf{b}' = (2)(-1) + (1)(2) = -2 + 2 = \mathbf{0}$ (perpendicularity preserved!).

---

## 1. Unitary Operators ($U^\dagger U = I$): The Complex Twin of Orthogonal Rotations

When vector components hold complex phases (amplitude sizes plus clock-hand angles), ordinary real matrix transpose $(\cdot)^T$ upgrades to the **Hermitian adjoint** $(\cdot)^\dagger$: **mirror entries across the main diagonal AND flip $+i \leftrightarrow -i$**.

> **Definition — Unitary Matrix:**  
> A square complex matrix $U \in \mathbb{C}^{d\times d}$ is **unitary** if and only if its Hermitian adjoint is its exact two-sided inverse:
> $$U^\dagger U = U U^\dagger = I \iff U^{-1} = U^\dagger$$

### 1.1 Algebraic Proof: Norm Preservation, Inner Products & Eigenvalues

Suppose any two normalized quantum states $\lvert\psi\rangle$ and $\lvert\phi\rangle$ evolve through the **same** unitary gate $U$:
$$\lvert\psi'\rangle = U\lvert\psi\rangle, \qquad \lvert\phi'\rangle = U\lvert\phi\rangle$$

1. **Inner-Product Conservation (Line-by-Line):**  
   Remember the adjoint "socks-and-shoes" reversal rule: $\langle\phi'\rvert = (U\lvert\phi\rangle)^\dagger = \langle\phi\rvert U^\dagger$. Therefore:
   $$\langle\phi'\vert\psi'\rangle = \langle\phi\rvert U^\dagger U \lvert\psi\rangle = \langle\phi\rvert I \lvert\psi\rangle = \langle\phi\vert\psi\rangle$$
   Setting $\lvert\phi\rangle = \lvert\psi\rangle$ immediately locks probability normalization:
   $$\langle\psi'\vert\psi'\rangle = \langle\psi\vert\psi\rangle = 1 \quad (100\% \text{ stays } 100\%!)$$
   Setting $\langle\phi\vert\psi\rangle = 0$ shows orthogonal states ($\lvert 0\rangle$ and $\lvert 1\rangle$, or $\lvert +\rangle$ and $\lvert -\rangle$) ALWAYS stay strictly orthogonal under unitary gates.
2. **Column & Row Orthonormality Test:**  
   Because $U^\dagger U = I$, every column vector $\mathbf{u}_j$ of $U$ must have unit norm ($\sum_k \lvert U_{kj}\rvert^2 = 1$), and distinct columns $\mathbf{u}_j, \mathbf{u}_m$ satisfy $\mathbf{u}_j^\dagger \mathbf{u}_m = 0$. The same holds for rows because $U U^\dagger = I$.
3. **Unitary Eigenvalues Sit on the Unit Circle ($\lvert\lambda\rvert = 1$):**  
   If $U\lvert v\rangle = \lambda\lvert v\rangle$ ($\lvert v\rangle \neq 0$), take the squared norm of both sides:
   $$\langle v\rvert U^\dagger U \lvert v\rangle = \lvert\lambda\rvert^2 \langle v\vert v\rangle \implies \langle v\vert v\rangle = \lvert\lambda\rvert^2 \langle v\vert v\rangle \implies \lvert\lambda\rvert = 1 \implies \lambda = e^{i\theta}$$
   Contrast this cleanly with Lesson 1.2! A **Hermitian** observable ($\hat{A}^\dagger = \hat{A}$) has **real** eigenvalues ($\lambda \in \mathbb{R}$) representing instrument meter readings; a **unitary** evolution matrix ($U^\dagger U = I$) has **unit-modulus** eigenvalues ($\lambda = e^{i\theta}$) representing pure clock-hand phase shifts!
4. **Closure Under Multiplication:**  
   Stacking two lossless gates $U_{\text{total}} = U_2 U_1$ produces another lossless unitary gate because:
   $$U_{\text{total}}^\dagger U_{\text{total}} = (U_2 U_1)^\dagger (U_2 U_1) = U_1^\dagger (U_2^\dagger U_2) U_1 = U_1^\dagger I U_1 = I$$

### 1.2 Worked Example 2: Testing Standard Gates ($H, S, T$) Against Viscous Damping ($D$)

Let us test four concrete $2\times 2$ operators carefully:

1. **Hadamard gate $H = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$:**  
   All entries are real and $H$ is symmetric, so $H^\dagger = H$. Multiply:
   $$H^\dagger H = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 1+1 & 1-1 \\ 1-1 & 1+1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I \quad (\text{Unitary! }\checkmark)$$
   Notice $H$ is **simultaneously Hermitian and unitary**, with eigenvalues $+1$ and $-1 = e^{i\pi}$. It maps $\lvert 0\rangle \leftrightarrow \lvert +\rangle$ and $\lvert 1\rangle \leftrightarrow \lvert -\rangle$ without losing probability.
2. **Quarter-Turn Phase Gate $S = \begin{bmatrix} 1 & 0 \\ 0 & i \end{bmatrix}$ and $T = \begin{bmatrix} 1 & 0 \\ 0 & e^{i\pi/4} \end{bmatrix}$:**  
   Compute $S^\dagger$ by mirroring and flipping $+i \to -i$: $S^\dagger = \begin{bmatrix} 1 & 0 \\ 0 & -i \end{bmatrix}$. Multiply:
   $$S^\dagger S = \begin{bmatrix} 1 & 0 \\ 0 & -i \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 0 & i \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & -i^2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I \quad (\text{Unitary! }\checkmark)$$
   Similarly $T^\dagger T = \text{diag}(1, e^{-i\pi/4}e^{+i\pi/4}) = I$ ($\checkmark$). Notice $S \neq S^\dagger$ and $T \neq T^\dagger$—so $S$ and $T$ are valid **unitary clock-twist gates**, **NOT** Hermitian observables!
3. **Counterexample — Viscous / Amplitude Contraction $D = \begin{bmatrix} 1 & 0 \\ 0 & 0.5 \end{bmatrix}$:**  
   Compute $D^\dagger D$:
   $$D^\dagger D = \begin{bmatrix} 1 & 0 \\ 0 & 0.5 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 0 & 0.5 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 0.25 \end{bmatrix} \neq I \quad (\text{NOT Unitary! }\times)$$
   Test $D$ on normalized state $\lvert +\rangle = \frac{1}{\sqrt{2}}[1,\; 1]^T$: output is $\frac{1}{\sqrt{2}}[1,\; 0.5]^T$, whose squared length collapses from $1.00$ to $\frac{1^2 + 0.5^2}{2} = \frac{1.25}{2} = \mathbf{0.625}$ ($62.5\% \neq 100\%$)! In mechanical vibrations, losing amplitude corresponds to **viscous damping dissipation** ($\mathbf{C}\dot{\mathbf{u}}$) turning coherent mechanical energy into heat inside a dashpot.

<!-- FLOW_VISUAL: Unitary Preservation vs Non-Unitary Damping | Duration: 8s | Conceptual visualization contrasting a length-preserving unitary rotation on the unit probability circle against a non-unitary damping contraction spiraling inward toward lost amplitude -->

---

## 2. Euler Clock Exponentials & Step-by-Step Pauli Rotations

Discrete logic gates like $X$, $H$, and $S$ jump instantaneously from input to output. Real quantum hardware (microwave pulses on transmon chips or magnetic torques in Stern–Gerlach chambers) generates continuous motion over time $t$ via a **matrix exponential** $U(\theta) = e^{-i\theta \hat{G}}$ driven by a Hermitian generator $\hat{G} = \hat{G}^\dagger$.

### 2.1 Why $e^{-i\theta \hat{G}}$ Is Guaranteed Unitary Whenever $\hat{G} = \hat{G}^\dagger$

Every matrix exponential is defined by its ordinary calculus Taylor power series:

$$e^M \equiv I + M + \frac{1}{2!}M^2 + \frac{1}{3!}M^3 + \frac{1}{4!}M^4 + \dots$$

Substitute $M = -i\theta \hat{G}$ with real angle $\theta \in \mathbb{R}$ and Hermitian $\hat{G}^\dagger = \hat{G}$. Taking $(\cdot)^\dagger$ term by term reverses signs on $i$:

$$(e^{-i\theta \hat{G}})^\dagger = I + (+i\theta \hat{G}^\dagger) + \frac{1}{2!}(+i\theta \hat{G}^\dagger)^2 + \dots = e^{+i\theta \hat{G}}$$

Because $-i\theta\hat{G}$ and $+i\theta\hat{G}$ are scalar multiples of the same matrix $\hat{G}$, they **commute**, so exponents add cleanly just like ordinary numbers:

$$U^\dagger U = e^{+i\theta \hat{G}} e^{-i\theta \hat{G}} = e^{(+i\theta - i\theta)\hat{G}} = e^0 = I \quad \checkmark$$

That single check explains the deep physical bridge: **every Hermitian energy operator $\hat{H}$ automatically generates a continuous, lossless unitary family $U(t) = e^{-i\hat{H}t/\hbar}$!**

### 2.2 Complete Taylor-Series Proof of $e^{-i\theta\,\hat{\mathbf{n}}\cdot\vec{\sigma}} = (\cos\theta)I - i(\sin\theta)(\hat{\mathbf{n}}\cdot\vec{\sigma})$

Let $\hat{\mathbf{n}} = (n_x, n_y, n_z)$ be any real 3D unit vector ($n_x^2 + n_y^2 + n_z^2 = 1$), let $\vec{\sigma} \equiv (X, Y, Z)$ denote the 3-vector of Pauli matrices, and form the directional Pauli matrix $A = \hat{\mathbf{n}}\cdot\vec{\sigma} = n_x X + n_y Y + n_z Z$. First compute $A^2$: because $\{X, Y\} = XY + YX = 0$, $\{Y, Z\} = 0$, $\{Z, X\} = 0$, and $X^2 = Y^2 = Z^2 = I$:

$$A^2 = (n_x^2 + n_y^2 + n_z^2) I + n_x n_y(XY+YX) + n_y n_z(YZ+ZY) + n_z n_x(ZX+XZ) = I$$

Because $A^2 = I$, ALL higher powers collapse into two alternating buckets:
- **Even powers:** $A^0 = I,\; A^2 = I,\; A^4 = I,\; A^{2k} = I$
- **Odd powers:** $A^1 = A,\; A^3 = A,\; A^5 = A,\; A^{2k+1} = A$

Now plug $M = -i\theta A$ directly into the Taylor series and separate even vs. odd terms (remembering $i^2 = -1$, $(-i)^3 = +i$, $(-i)^4 = +1$):

$$e^{-i\theta A} = \underbrace{\left(1 - \frac{\theta^2}{2!} + \frac{\theta^4}{4!} - \dots\right)}_{\cos\theta} I - i\underbrace{\left(\theta - \frac{\theta^3}{3!} + \frac{\theta^5}{5!} - \dots\right)}_{\sin\theta} A$$

$$\boxed{e^{-i\theta(\hat{\mathbf{n}}\cdot\vec{\sigma})} = (\cos\theta)\, I - i(\sin\theta)(\hat{\mathbf{n}}\cdot\vec{\sigma})}$$

Setting half-angle $\theta = \phi/2$ yields the three canonical single-qubit **Euler axis rotation gates** used throughout Qiskit and Module 3:

$$R_x(\phi) = e^{-i(\phi/2)X} = \begin{bmatrix} \cos(\phi/2) & -i\sin(\phi/2) \\ -i\sin(\phi/2) & \cos(\phi/2) \end{bmatrix}$$

$$R_y(\phi) = e^{-i(\phi/2)Y} = \begin{bmatrix} \cos(\phi/2) & -\sin(\phi/2) \\ \sin(\phi/2) & \cos(\phi/2) \end{bmatrix}$$

$$R_z(\phi) = e^{-i(\phi/2)Z} = \begin{bmatrix} e^{-i\phi/2} & 0 \\ 0 & e^{+i\phi/2} \end{bmatrix}$$

### 2.3 Worked Example 3: Rabi Rotation $R_x(\Omega t)$ & Project 1's Benchmark Checkpoints

In **Project 1**, a symmetric 2-DOF coupled spring-mass oscillator swaps vibrational energy smoothly between mass 1 and mass 2 at beat envelope $\sin^2(\Omega_{\text{beat}} t)$, while a driven qubit evolves from $\lvert\psi(0)\rangle = \lvert 0\rangle = [1,\; 0]^T$ under $U(t) = R_x(\Omega t) = e^{-i(\Omega t/2)X}$. Pick off the first column directly:

$$\lvert\psi(t)\rangle = R_x(\Omega t)\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} \cos(\Omega t/2) \\ -i\sin(\Omega t/2) \end{bmatrix} = \cos\!\left(\frac{\Omega t}{2}\right)\lvert 0\rangle - i\sin\!\left(\frac{\Omega t}{2}\right)\lvert 1\rangle$$

Check total probability conservation at EVERY time $t$:
$$P_0(t) + P_1(t) = \cos^2\!\left(\frac{\Omega t}{2}\right) + \left\lvert -i\sin\!\left(\frac{\Omega t}{2}\right)\right\rvert^2 = \cos^2\!\left(\frac{\Omega t}{2}\right) + \sin^2\!\left(\frac{\Omega t}{2}\right) = \mathbf{1.0000}$$

Now compute four exact numerical checkpoints used in `projects/project_01_coupled_oscillator_vs_qubit/test_simulation.py`:
1. **$t = 0$ ($\Omega t = 0$):** $\lvert\psi(0)\rangle = \lvert 0\rangle \implies P_0 = 100\%,\; P_1 = 0\%$.
2. **Quarter cycle ($\Omega t = \pi/2$, $90^\circ$ pulse):** $\cos(\pi/4) = \sin(\pi/4) = \frac{1}{\sqrt{2}} \implies \lvert\psi\rangle = \frac{1}{\sqrt{2}}\lvert 0\rangle - \frac{i}{\sqrt{2}}\lvert 1\rangle = \lvert -i\rangle \implies P_0 = 50\%,\; P_1 = \mathbf{50\%}$.
3. **Full bit-flip $\pi$-pulse ($\Omega t = \pi$, $180^\circ$ pulse):** $\cos(\pi/2) = 0,\; \sin(\pi/2) = 1 \implies \lvert\psi\rangle = -i\lvert 1\rangle \implies P_0 = 0\%,\; P_1 = \mathbf{100\%}$. Complete energy transfer to $\lvert 1\rangle$—identical to mass 2 absorbing $100\%$ of the energy in our symmetric coupled oscillator!
4. **Full $2\pi$-pulse ($\Omega t = 2\pi$, $360^\circ$ state spin):** $\cos(\pi) = -1,\; \sin(\pi) = 0 \implies \lvert\psi\rangle = -\lvert 0\rangle \implies P_0 = \mathbf{100\%}$. Notice the famous **spinor $-1$ sign**: rotating $2\pi$ flips state sign ($\lvert 0\rangle \to -\lvert 0\rangle$), requiring a full $4\pi$ rotation to restore $+1$—unobservable globally, yet directly measurable via two-path interference!

### 2.4 Worked Example 4: Sequential Gate Composition $U_{\text{seq}} = R_z(\pi/2)\,R_x(\pi/2)\,\lvert 0\rangle$

In real quantum circuits, gates act right-to-left (just like FEA rotation chains). Let us evolve $\lvert 0\rangle$ first by $R_x(\pi/2)$, then by $R_z(\pi/2)$, verifying all amplitudes and Bloch expectations step by step:

1. **First step ($\phi = \pi/2 \implies \phi/2 = \pi/4$):**
   $$\lvert\psi_1\rangle = R_x(\pi/2)\lvert 0\rangle = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -i \end{bmatrix}$$
   Compute $\langle X\rangle = 0$, $\langle Y\rangle = -1$, $\langle Z\rangle = 0$ (points cleanly along $-Y$!).
2. **Second step ($R_z(\pi/2) = \begin{bmatrix} e^{-i\pi/4} & 0 \\ 0 & e^{+i\pi/4} \end{bmatrix}$):**
   $$\lvert\psi_2\rangle = \frac{1}{\sqrt{2}}\begin{bmatrix} e^{-i\pi/4}(1) \\ e^{+i\pi/4}(-i) \end{bmatrix} = \frac{e^{-i\pi/4}}{\sqrt{2}}\begin{bmatrix} 1 \\ (-i) e^{+i\pi/2} \end{bmatrix} = \frac{e^{-i\pi/4}}{\sqrt{2}}\begin{bmatrix} 1 \\ (-i)(+i) \end{bmatrix} = e^{-i\pi/4}\frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = e^{-i\pi/4}\lvert +\rangle$$
3. **Physical interpretation:** Applying a $+90^\circ$ rotation about $Z$ swung the spin vector from $-Y$ counterclockwise by $90^\circ$ straight onto **$+X$** ($\langle X\rangle = +1,\; \langle Y\rangle = 0,\; \langle Z\rangle = 0$), up to an unobservable global phase $e^{-i\pi/4}$!

---

## 3. The Schrödinger Equation: Quantum Twin of $\mathbf{M}\ddot{\mathbf{u}} + \mathbf{K}\mathbf{u} = \mathbf{0}$

In mechanical vibrations, an undamped $N$-DOF structure obeys Newton's second-order matrix ODE:

$$\mathbf{M}\ddot{\mathbf{u}} + \mathbf{K}\mathbf{u} = \mathbf{0}$$

You solve it by finding the normal-mode eigenfrequencies $\omega_n = \sqrt{\lambda_n}$ from $\mathbf{K}\boldsymbol{\phi}_n = \lambda_n \mathbf{M}\boldsymbol{\phi}_n$. Each pure normal mode oscillates harmonically at its own single frequency $\omega_n$, and total mechanical energy $E = \frac{1}{2}\dot{\mathbf{u}}^T\mathbf{M}\dot{\mathbf{u}} + \frac{1}{2}\mathbf{u}^T\mathbf{K}\mathbf{u}$ stays strictly conserved forever.

Its first-order complex quantum counterpart for any isolated system is the **time-dependent Schrödinger equation**:

$$i\hbar \frac{d}{dt}\lvert\psi(t)\rangle = \hat{H}\lvert\psi(t)\rangle$$

where every symbol has a concrete physical job:
- $\hat{H} = \hat{H}^\dagger$ is the Hermitian **Hamiltonian** (total-energy operator, units of Joules $\text{J}$ or $\text{eV}$, with real energy eigenvalues $E_n$ solving $\hat{H}\lvert E_n\rangle = E_n\lvert E_n\rangle$),
- $\hbar = h/(2\pi) \approx 1.0546 \times 10^{-34}\text{ J}\cdot\text{s}$ is the reduced Planck constant, converting energy into angular clock frequency via $\omega_n = E_n / \hbar$ ($\text{rad/s}$),
- The factor $i$ on the left is essential: dividing by $i\hbar$ puts $-i/\hbar$ in the exponent, guaranteeing **unitary** probability-conserving rotation rather than exponential blowup or decay!

### 3.1 Exact Propagator Expansion $U(t) = \sum_n e^{-iE_n t/\hbar}\lvert E_n\rangle\langle E_n\rvert$

Whenever $\hat{H}$ does not depend on time $t$, integrating $d\lvert\psi\rangle/dt = -(i/\hbar)\hat{H}\lvert\psi\rangle$ gives the exact unitary propagator:

$$\lvert\psi(t)\rangle = U(t)\lvert\psi(0)\rangle, \qquad U(t) = e^{-i\hat{H}t/\hbar}$$

Use Lesson 1.2's spectral decomposition $\hat{H} = \sum_n E_n \lvert E_n\rangle\langle E_n\rvert$ with orthogonal energy projectors ($P_n P_m = \delta_{nm} P_n$). Raising $\hat{H}$ to any power simply raises each eigenvalue $E_n$:

$$U(t) = \sum_n e^{-i E_n t / \hbar}\lvert E_n\rangle\langle E_n\rvert \implies \lvert\psi(t)\rangle = \sum_n c_n\, e^{-i E_n t / \hbar}\lvert E_n\rangle$$

Look at the clean **3-step recipe** that solves ANY constant-Hamiltonian quantum dynamics problem cleanly without numerical ODE stepping:
1. Diagonalize $\hat{H}$ to find energy eigenvalues $E_n$ and eigenstates $\lvert E_n\rangle$ (just like solving $\mathbf{K}\boldsymbol{\phi}_n = \omega_n^2 \mathbf{M}\boldsymbol{\phi}_n$ once!).
2. Expand the initial state into energy coefficients $c_n = \langle E_n\vert\psi(0)\rangle$.
3. Spin each coefficient by its own unit clock $e^{-i E_n t / \hbar}$.

### 3.2 Mechanical Twin: Undamped Modal Oscillator vs. Rayleigh Damping

Why does a symmetric 2-DOF mechanical system mirror a qubit? Take two identical masses $m$ joined by two ground springs $k$ and a **weak coupling spring $k_c \ll k$** (`project_01_coupled_oscillator_vs_qubit/simulation.py`):
- Even mode (symmetric in-phase): $\omega_- = \sqrt{k/m}$.
- Odd mode (antisymmetric out-of-phase): $\omega_+ = \sqrt{(k + 2k_c)/m} \approx \omega_- + \Omega_{\text{coupling}}$.
Exciting mass 1 at $t=0$ creates a 50/50 superposition of both normal modes with average carrier frequency $\omega_{\text{avg}} = (\omega_+ + \omega_-)/2$ and slow beat-envelope frequency $\Omega_{\text{beat}} = (\omega_+ - \omega_-)/2$:
$$u_1(t) = \cos(\omega_{\text{avg}} t)\cos(\Omega_{\text{beat}} t), \qquad u_2(t) = \sin(\omega_{\text{avg}} t)\sin(\Omega_{\text{beat}} t)$$
Notice the slow envelope $\lvert\text{env}_2(t)\rvert^2 = \sin^2(\Omega_{\text{beat}} t)$ matches our qubit probability $P_1(t) = \sin^2(\Omega t/2)$ identically! By contrast, turning on structural viscous damping $\mathbf{C} = \alpha \mathbf{M} + \beta \mathbf{K}$ adds modal damping ratios $\zeta_n \ge 0$ producing decaying factors $e^{-\zeta_n\omega_n t}$ that shrink total norm cleanly—matching non-unitary contraction $D$ rather than closed Schrödinger dynamics.

### 3.3 Worked Example 5: Energy Eigenstate ($\lvert 0\rangle$) vs. Multi-Mode Beating ($\lvert +\rangle$)

Take the standard qubit Zeeman/detuning Hamiltonian $\hat{H} = \frac{\hbar\omega}{2} Z = \begin{bmatrix} +\hbar\omega/2 & 0 \\ 0 & -\hbar\omega/2 \end{bmatrix}$ ($\Delta E = E_0 - E_1 = \hbar\omega$). Its exact propagator is:

$$U(t) = e^{-i(\omega t/2)Z} = \begin{bmatrix} e^{-i\omega t/2} & 0 \\ 0 & e^{+i\omega t/2} \end{bmatrix}$$

Compare two initial preparations side by side:

1. **Case A — Start in a pure energy eigenstate $\lvert\psi(0)\rangle = \lvert 0\rangle$ ($E_0 = +\frac{\hbar\omega}{2}$):**
   $$\lvert\psi(t)\rangle = e^{-i\omega t/2}\lvert 0\rangle$$
   Check ANY measurement outcome probability, say in the Hadamard basis $\lvert +\rangle$:
   $$P(+; t) = \lvert\langle +\vert\psi(t)\rangle\rvert^2 = \left\lvert e^{-i\omega t/2} \frac{1}{\sqrt{2}}\right\rvert^2 = 1^2 \cdot \frac{1}{2} = \mathbf{50\%} \quad (\text{strictly constant for all } t!)$$
   And $P(0; t) = 100\%$ forever. Because $e^{-i\omega t/2}$ multiplies the entire vector by a single common scalar, it is purely a **global phase**: **single energy eigenstates are stationary states** whose measurable statistics are completely frozen in time!
2. **Case B — Start in an equal superposition $\lvert\psi(0)\rangle = \lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$:**
   $$\lvert\psi(t)\rangle = \frac{1}{\sqrt{2}}\!\left(e^{-i\omega t/2}\lvert 0\rangle + e^{+i\omega t/2}\lvert 1\rangle\right) = e^{-i\omega t/2}\cdot\frac{1}{\sqrt{2}}\!\left(\lvert 0\rangle + e^{+i\omega t}\lvert 1\rangle\right)$$
   Now $\lvert 0\rangle$ and $\lvert 1\rangle$ run at **different** clock speeds ($-\omega/2$ vs. $+\omega/2$), creating an observable **relative phase** $\Delta\phi(t) = (E_0 - E_1)t/\hbar = \omega t$! Evaluate all three expectation values and Hadamard probabilities:
   - $\langle Z(t)\rangle = \frac{1}{2}(1 - 1) = \mathbf{0}$ (probabilities in $Z$ stay $50\%/50\%$!).
   - $\langle +\vert\psi(t)\rangle = \frac{1}{2}(e^{-i\omega t/2} + e^{+i\omega t/2}) = \cos\!\left(\frac{\omega t}{2}\right) \implies P(+; t) = \cos^2\!\left(\frac{\omega t}{2}\right),\; P(-; t) = \sin^2\!\left(\frac{\omega t}{2}\right)$.
   - $\langle X(t)\rangle = P(+; t) - P(-; t) = \cos(\omega t)$, and $\langle Y(t)\rangle = \sin(\omega t)$.
   Pick $\omega = 2\text{ rad/s}$ at $t = \pi/2\text{ s}$ ($\omega t = \pi$): $P(+; \pi/2) = \cos^2(\pi/2) = \mathbf{0\%}$, $P(-; \pi/2) = \mathbf{100\%}$, and $\langle X\rangle = -1$! Two stationary energy levels interfere purely via relative phase speed $\Delta E/\hbar$ to oscillate smoothly from $\lvert +\rangle \to \lvert +i\rangle \to \lvert -\rangle \to \lvert -i\rangle \to \lvert +\rangle$!

<!-- FLOW_VISUAL: Schrodinger Phase Beating on Eigenstate vs Superposition | Duration: 9s | Conceptual visualization contrasting a stationary energy eigenstate spinning only a single global clock against a two-mode superposition accumulating relative phase e^{i*omega*t} to beat cleanly from |+> to |-> -->

---

## 4. Physics Integrity Check: Reversible Gates vs. Damped Reality

| Feature | Closed Quantum Evolution ($U(t) = e^{-i\hat{H}t/\hbar}$) | Undamped FEA ($M\ddot{u} + Ku = 0$) | Real NISQ Hardware / Damped Structure ($M\ddot{u} + C\dot{u} + Ku = 0$) |
| :--- | :--- | :--- | :--- |
| **Governing Rule** | First-order unitary $U^\dagger U = I$ | Second-order lossless energy ODE | Open non-unitary channels ($T_1, T_2$) / structural damping $\zeta$ |
| **Time Reversibility** | Strictly reversible ($U^{-1} = U^\dagger$); $\det\lvert U\rvert = 1$ | Time-reversible conservative modes | **Irreversible** thermal dissipation & phase scrambling |
| **Carrier vs. Beat** | Global phase $e^{-iE_0 t/\hbar}$ invisible; only $\Delta E/\hbar$ relative beat visible | Fast carrier $\omega_{\text{avg}}$ inside slow beat envelope $\Delta\omega$ | Decoherence kills relative phase coherence before deep circuits finish |
| **Classical Speed Check** | Simulating $1$–$5$ qubits takes microseconds on any laptop | Classical modal/FEA solvers handle millions of DOFs cleanly | Real advantage demands large fault-tolerant depth, never small toys |

**Bottom Line:** Ideal quantum logic gates are **always** reversible ($U^\dagger U = I$)—which is why even irreversible classical operations like `AND` or `ADD` must be implemented inside reversible ancilla circuits (e.g., Toffoli gates) before uncomputing scratch qubits—whereas real cryogenic hardware leaks energy ($T_1$) and scrambles relative phase ($T_2$) continuously into its environment.

---

## 5. Formula & Concept Quick-Reference Cheat Sheet

| Quantity / Law | Mathematical Formula | Plain-English Meaning & Units | Mechanical Engineering Twin |
| :--- | :--- | :--- | :--- |
| **Unitary Gate Condition** | $U^\dagger U = U U^\dagger = I$ ($U^{-1} = U^\dagger$) | Norm- and inner-product-preserving lossless rotation (dimensionless) | Orthogonal rotation matrix $R^T R = I$ |
| **Pauli Rotation Identity** | $e^{-i\theta(\hat{\mathbf{n}}\cdot\vec{\sigma})} = (\cos\theta)I - i(\sin\theta)(\hat{\mathbf{n}}\cdot\vec{\sigma})$ | Exact closed form for continuous rotation about 3D axis $\hat{\mathbf{n}}$ | Rodrigues 3D finite rotation formula |
| **Rabi Oscillation Probability** | $U(t) = R_x(\Omega t) \implies P_1(t) = \sin^2(\Omega t / 2)$ | Continuous bit-flip probability driven at Rabi rate $\Omega$ ($\text{rad/s}$) | Coupled-pendulum beat energy transfer $\sin^2(\Omega_{\text{beat}} t)$ |
| **Schrödinger Equation** | $i\hbar\frac{d}{dt}\lvert\psi(t)\rangle = \hat{H}\lvert\psi(t)\rangle$ | First-order unitary time-evolution PDE/ODE ($\hbar \approx 1.055\times 10^{-34}\text{ J}\cdot\text{s}$) | Undamped modal dynamics $M\ddot{u} + Ku = 0$ |
| **Stationary Propagator** | $\lvert\psi(t)\rangle = \sum_n c_n e^{-iE_n t/\hbar}\lvert E_n\rangle$ | Each energy eigenmode rotates its own complex clock at $E_n/\hbar$ | Normal-mode harmonic expansion $\sum_n c_n e^{i\omega_n t}\boldsymbol{\phi}_n$ |
| **Relative Beat Frequency** | $\omega_{mn} = (E_m - E_n)/\hbar$ | Only energy differences generate observable time oscillation ($\text{rad/s}$) | Beat frequency $\Delta\omega = \omega_2 - \omega_1$ between close modes |

---

## 6. Common Engineering Misconceptions & Pitfalls

| Pitfall / Mistake | Why It Breaks Math or Physics | Safe Engineering Habit |
| :--- | :--- | :--- |
| Assuming every unitary gate is Hermitian ($U = U^\dagger$) | False! Phase gate $S = \text{diag}(1, i)$ and $R_x(\pi/2)$ are unitary yet $S^\dagger \neq S$. | Remember: Hermitian = real measurement dial; Unitary = reversible motion ($U^{-1}=U^\dagger$). |
| Dropping the factor of $1/2$ inside $R_x(\phi) = e^{-i(\phi/2)X}$ | Causes off-by-$2\times$ error in Rabi $\pi$-pulse times ($t_\pi = \pi/\Omega$, NOT $2\pi/\Omega$!). | Always check spinor half-angles: $2\pi$ gate angle gives $-\lvert 0\rangle$, $4\pi$ restores $+\lvert 0\rangle$. |
| Multiplying gates left-to-right instead of right-to-left | Reverses non-commuting order ($R_z R_x \neq R_x R_z$) and yields the wrong final state! | Write the leftmost matrix as the **last** gate applied to ket $\lvert\psi\rangle$ on the right. |
| Thinking a stationary state $\lvert E_0\rangle$ violates $i\hbar\dot{\psi} = H\psi$ | $\lvert E_0\rangle$ DOES evolve in phase ($e^{-iE_0 t/\hbar}\lvert E_0\rangle$); only $\lvert\psi(t)\rvert^2$ is constant! | Check whether two or more distinct $E_n$ values have non-zero $c_n$ before expecting motion. |

---

## 7. Self-Check Practice Problems

### Problem 1 — Unitary Verification & Inverse Reconstruction
Test whether $U = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & -i \\ -i & 1 \end{bmatrix}$ is unitary. Then find $U^{-1}$ without Gaussian elimination and compute $U\lvert 0\rangle$ and $\langle Z\rangle$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Compute Hermitian adjoint $U^\dagger$:** Mirror across diagonal (symmetric) and flip $-i \to +i$:
   $$U^\dagger = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & +i \\ +i & 1 \end{bmatrix}$$
2. **Verify $U^\dagger U = I$:**
   $$U^\dagger U = \frac{1}{2}\begin{bmatrix} 1 & i \\ i & 1 \end{bmatrix}\begin{bmatrix} 1 & -i \\ -i & 1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 1 + 1 & -i + i \\ i - i & 1 + 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I \quad (\text{Unitary! }\checkmark)$$
3. **Inverse:** $U^{-1} = U^\dagger = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & i \\ i & 1 \end{bmatrix}$ (i.e., $R_x(-\pi/2)$, the inverse rotation of $U = R_x(\pi/2)$ by the same angle in the opposite sense).
4. **Action on $\lvert 0\rangle$:** $U\lvert 0\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle - i\lvert 1\rangle) \implies P(0) = 50\%,\; P(1) = 50\%,\; \langle Z\rangle = \mathbf{0}$.

</details>

### Problem 2 — Rabi Pulse Timing on a Coupled Qubit
A microwave drive implements $U(t) = R_x(\Omega t)$ with $\Omega = 4.0 \times 10^7\text{ rad/s}$ starting from $\lvert\psi(0)\rangle = \lvert 0\rangle$. Compute the exact minimum times $t_{\pi/2}$ (equal $50/50$ split) and $t_{\pi}$ ($100\%$ inversion to $\lvert 1\rangle$), plus $P_1$ at $t = 26.18\text{ ns}$ ($\Omega t \approx \pi/3$).

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Equal $50/50$ split ($\Omega t_{\pi/2} = \pi/2$):**
   $$t_{\pi/2} = \frac{\pi}{2 \times 4.0\times 10^7} = \mathbf{39.27\text{ ns}}$$
2. **Full bit-flip $\pi$-pulse ($\Omega t_\pi = \pi$):**
   $$t_\pi = \frac{\pi}{4.0\times 10^7} = \mathbf{78.54\text{ ns}}$$
3. **Checkpoint at $\Omega t = \pi/3$ ($t \approx 26.18\text{ ns}$):** Half-angle $\Omega t/2 = \pi/6 = 30^\circ$:
   $$P_1(t) = \sin^2(30^\circ) = (0.5)^2 = \mathbf{0.2500 \; (25.0\%)}$$

</details>

### Problem 3 — Schrödinger Propagator With Diagonal Energies
A two-level system has Hamiltonian $\hat{H} = \begin{bmatrix} E_a & 0 \\ 0 & E_b \end{bmatrix}$ with $E_a = 1.0\hbar\text{ s}^{-1}$ and $E_b = 5.0\hbar\text{ s}^{-1}$. Starting at $\lvert\psi(0)\rangle = \frac{3}{5}\lvert 0\rangle + \frac{4}{5}\lvert 1\rangle$, write $\lvert\psi(t)\rangle$, determine the relative phase speed $\omega_{ba}$, and evaluate $P_+(t) = \lvert\langle +\vert\psi(t)\rangle\rvert^2$ at $t = \frac{\pi}{4}\text{ s}$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Time-evolved state:**
   $$\lvert\psi(t)\rangle = \frac{3}{5}e^{-i(1.0)t}\lvert 0\rangle + \frac{4}{5}e^{-i(5.0)t}\lvert 1\rangle = e^{-it}\left(\frac{3}{5}\lvert 0\rangle + \frac{4}{5}e^{-i 4 t}\lvert 1\rangle\right)$$
2. **Relative beat frequency:** $\omega_{ba} = (E_b - E_a)/\hbar = 5.0 - 1.0 = \mathbf{4.0\text{ rad/s}}$.
3. **Evaluate at $t = \pi/4\text{ s}$:** Relative phase angle $4t = \pi$, so $e^{-i\pi} = -1$:
   $$\langle +\vert\psi(\pi/4)\rangle = \frac{e^{-i\pi/4}}{\sqrt{2}}\left(\frac{3}{5} - \frac{4}{5}\right) = \frac{-e^{-i\pi/4}}{5\sqrt{2}} \implies P_+(\pi/4) = \frac{1}{50} = \mathbf{0.020 \; (2.0\%)}$$
   Compare $t=0$ where $P_+(0) = (\frac{7}{5\sqrt{2}})^2 = 49/50 = 98.0\%$—relative phase swung constructive interference ($98\%$) straight into destructive interference ($2\%$) in $\pi/4$ seconds!

</details>

### Problem 4 — Non-Unitary Viscous Damping Loss Check
Compare applying ideal $R_y(\pi/2)$ vs. non-unitary contraction $D = \begin{bmatrix} 1 & 0 \\ 0 & 0.6 \end{bmatrix}$ onto $\lvert\psi_0\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$. Compute output norm $\langle\psi'\vert\psi'\rangle$ in both cases.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Ideal unitary $R_y(\pi/2) = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$:**
   $$R_y(\pi/2)\lvert\psi_0\rangle = \frac{1}{2}\begin{bmatrix} 1 - 1 \\ 1 + 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \end{bmatrix} = \lvert 1\rangle \implies \text{Norm}^2 = 0^2 + 1^2 = \mathbf{1.000}\;\checkmark$$
2. **Damped contraction $D$:**
   $$D\lvert\psi_0\rangle = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 0.6 \end{bmatrix} \implies \text{Norm}^2 = \frac{1^2 + 0.6^2}{2} = \frac{1.36}{2} = \mathbf{0.680 \neq 1.000}\;\times$$
   $32\%$ of probability norm vanished because $D^\dagger D \neq I$ models open-system relaxation rather than unitary evolution!

</details>

---

## 8. Summary & Next Steps

- **Core Takeaways:** Closed quantum systems evolve purely via **unitary** operators ($U^\dagger U = I$, $\lvert\lambda\rvert = 1$), generated continuously from Hermitian energy operators via $U(t) = e^{-i\hat{H}t/\hbar}$. Energy eigenstates spin only an unobservable global phase, whereas energy superpositions interfere at beat frequencies $\Delta E/\hbar$.
- **Check Your Understanding:** Complete Quiz 3 (`curriculum/module_01_foundations/quiz_03.json`) and test the interactive Unitary Clock vs. Viscous Damping + Rabi Explorer inside `web/lesson_03.html`.
- **Up Next (`Lesson 1.4`):** Projective measurement collapse, shot-noise error scaling ($\propto 1/\sqrt{N}$), and the three-line algebraic proof of the **No-Cloning Theorem**!
