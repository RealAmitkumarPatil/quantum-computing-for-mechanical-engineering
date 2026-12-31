# Module 3, Lesson 1: The Bloch Sphere, Euler Decompositions & Universal Quantum Gates

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 3 — Qubits, Gates & Circuits (Bloch Geometry, Entanglement, Noise & Quantum Walks)  
**Estimated Reading & Problem Time:** 60–75 minutes  
**Paired Interactive Lab:** `web/lesson_05.html` (`Interactive Bloch Euler Lab & Exact Qiskit Verification`)

> **Pedagogy Anchor:** Bridges directly from Lesson 2.2's physical Stern–Gerlach spin-1/2 eigenstates and Larmor torque ($R_z(\omega_0 t)$) to **Qiskit Hardware Control**—deriving exact $SU(2) \to SO(3)$ Bloch sphere rotations (where $SU(2)$ denotes the group of $2\times 2$ unitary quantum spinor matrices with determinant $+1$, and $SO(3)$ denotes ordinary $3\times 3$ 3D spatial rigid-body rotations), complete $Z\text{--}Y\text{--}Z$ Euler decomposition for ANY single-qubit unitary gate, non-commuting gate order ($HS \neq SH$), and the $\{H, T\}$ universal Solovay–Kitaev compiler foundation.

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Map any pure single-qubit state $\lvert\psi(\theta, \phi)\rangle = \cos(\theta/2)\lvert 0\rangle + e^{i\phi}\sin(\theta/2)\lvert 1\rangle$ onto its exact 3D Bloch coordinate vector $\mathbf{r} = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$ on the unit sphere $x^2 + y^2 + z^2 = 1$.
2. Explain the **"spinor half-angle"** geometry ($\theta/2$ vs. $\theta$): why $90^\circ$-orthogonal kets $\lvert 0\rangle$ and $\lvert 1\rangle$ sit $180^\circ$ opposite at North and South Poles, and why $2\pi$ flips state sign $-\lvert\psi\rangle$ while $4\pi$ restores $+\lvert\psi\rangle$.
3. Apply single-qubit rotation matrices $R_x(\alpha), R_y(\alpha), R_z(\alpha)$ and discrete gates $H, S, T, \sqrt{X}$, and compute the exact **$Z\text{--}Y\text{--}Z$ Euler decomposition** ($U = e^{i\alpha} R_z(\beta) R_y(\gamma) R_z(\delta)$) for any $2\times 2$ unitary matrix!
4. Prove Clifford conjugation identities $H Z H = X$, $H X H = Z$, $S X S^\dagger = Y$, and explain why adding non-Clifford $T = \text{diag}(1, e^{i\pi/4})$ achieves **dense universal compilation** (Solovay–Kitaev).
5. Enforce the **single-qubit Bloch guardrail**: the Bloch sphere tracks **one unentangled qubit only**; an $n$-qubit entangled register lives in $\mathbb{C}^{2^n}$ where reduced single-qubit arrows shrink inside the ball toward $(0, 0, 0)$.

---

## 0. Warm-Up: Half-Angle Geometry, Rodrigues Axes & The $720^\circ$ Spinor Belt Trick

In Lesson 1.2 we computed Pauli expectation values on $\lvert\psi\rangle = \frac{3}{5}\lvert 0\rangle + \frac{4i}{5}\lvert 1\rangle$ and discovered a crisp geometric miracle—all three components obeyed the Pythagorean sphere constraint:

$$\langle X\rangle^2 + \langle Y\rangle^2 + \langle Z\rangle^2 = 0^2 + (0.96)^2 + (-0.28)^2 = 0.9216 + 0.0784 = \mathbf{1.0000}$$

That isn't coincidence! Take ANY normalized single-qubit state $\lvert\psi\rangle = \alpha\lvert 0\rangle + \beta\lvert 1\rangle$ ($\lvert\alpha\rvert^2 + \lvert\beta\rvert^2 = 1$). Because global phase is unobservable, factor out $\alpha$'s phase so $\alpha = \cos(\theta/2) \ge 0$ is real non-negative and $\beta = e^{i\phi}\sin(\theta/2)$ carries **relative phase** $\phi \in [0, 2\pi)$ ($\theta \in [0, \pi]$):

$$\lvert\psi(\theta, \phi)\rangle = \cos\!\left(\frac{\theta}{2}\right)\lvert 0\rangle + e^{i\phi}\sin\!\left(\frac{\theta}{2}\right)\lvert 1\rangle$$

In Lesson 2.2 Problem 2 we verified by direct $2\times 2$ multiplication that $\mathbf{r} \equiv (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$ equals exact 3D spherical unit coordinates:

$$x = \langle X\rangle = \sin\theta\cos\phi, \qquad y = \langle Y\rangle = \sin\theta\sin\phi, \qquad z = \langle Z\rangle = \cos\theta$$

Check the six cardinal landmarks on the **Bloch Sphere**:

| Bloch Compass Landmark | Angles $(\theta, \phi)$ | Ket State $\lvert\psi\rangle$ | $(x, y, z) = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$ | Measurement Behavior |
| :--- | :--- | :--- | :--- | :--- |
| North Pole ($+Z$) | $(0^\circ, 0^\circ)$ | $\lvert 0\rangle = [1, 0]^T$ | $(0,\; 0,\; +1)$ | $100\%$ $0$ in $Z$; $50/50$ in $X, Y$ |
| South Pole ($-Z$) | $(180^\circ, 0^\circ)$ | $\lvert 1\rangle = [0, 1]^T$ | $(0,\; 0,\; -1)$ | $100\%$ $1$ in $Z$; $50/50$ in $X, Y$ |
| Front Equator ($+X$) | $(90^\circ, 0^\circ)$ | $\lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$ | $(+1,\; 0,\; 0)$ | $100\%$ $+1$ in $X$; $50/50$ in $Z, Y$ |
| Back Equator ($-X$) | $(90^\circ, 180^\circ)$ | $\lvert -\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle - \lvert 1\rangle)$ | $(-1,\; 0,\; 0)$ | $100\%$ $-1$ in $X$; $50/50$ in $Z, Y$ |
| Right Equator ($+Y$) | $(90^\circ, 90^\circ)$ | $\lvert +i\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + i\lvert 1\rangle)$ | $(0,\; +1,\; 0)$ | $100\%$ $+1$ in $Y$; $50/50$ in $Z, X$ |
| Left Equator ($-Y$) | $(90^\circ, 270^\circ)$ | $\lvert -i\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle - i\lvert 1\rangle)$ | $(0,\; -1,\; 0)$ | $100\%$ $-1$ in $Y$; $50/50$ in $Z, X$ |

### 0.1 Engineering Bridge: Rodrigues 3D Axis-Angle Rotations & $SU(2) \to SO(3)$ Double Cover

In robotics, spacecraft attitude control, and finite-element kinematics, Rodrigues' rotation formula rotates a rigid body by angle $\alpha$ around unit axis $\hat{\mathbf{u}} = (u_x, u_y, u_z)$ ($u_x^2 + u_y^2 + u_z^2 = 1$). Using the Taylor-series proof derived in Lesson 1.3 Section 2.2, **every** single-qubit unitary gate with $\det(U) = 1$ (members of Lie group $SU(2)$!) is an exact Bloch sphere rotation:

$$R_{\hat{\mathbf{u}}}(\alpha) = \exp\!\left(-i\frac{\alpha}{2}(u_x X + u_y Y + u_z Z)\right) = \cos\!\left(\frac{\alpha}{2}\right)I - i\sin\!\left(\frac{\alpha}{2}\right)(u_x X + u_y Y + u_z Z)$$

Look at two famous mechanical-to-quantum signatures:
1. **Orthogonality Doubles Angular Separation:** In $\mathbb{C}^2$ Hilbert space, $\langle 0\vert 1\rangle = 0$ puts $\lvert 0\rangle$ and $\lvert 1\rangle$ $90^\circ$ apart; on the 3D Bloch sphere, they sit **$180^\circ$ opposite** ($\theta = 0^\circ$ vs. $\theta = 180^\circ$)! More generally, any two pure states separated by Bloch angle $\Theta$ satisfy overlap probability $\lvert\langle\psi_1\vert\psi_2\rangle\rvert^2 = \cos^2(\Theta/2)$ (which vanishes at $\Theta = 180^\circ$).
2. **Quaternion Half-Angles & The $720^\circ$ Belt Trick:** Spacecraft engineers already use unit quaternions $q = (\cos(\alpha/2), \sin(\alpha/2)\hat{\mathbf{u}})$ to eliminate gimbal lock—noticing that $+q$ and $-q$ represent the **identical** physical 3D orientation in $SO(3)$! Identically, rotating a qubit by $\alpha = 2\pi$ ($360^\circ$) computes $R_{\hat{\mathbf{u}}}(2\pi) = \cos(\pi) I = \mathbf{-I}$! Only a **$4\pi = 720^\circ$ twist** restores $+I$! While an isolated qubit ignores $-1$ global phase, interfering controlled-$R_z(2\pi)$ branches shifts constructive fringes cleanly into destructive cancellation!

---

## 1. Continuous Rotation Gates ($R_x, R_y, R_z$) & Finite-$2\times 2$ Action

Plug unit vectors $\hat{\mathbf{x}}, \hat{\mathbf{y}}, \hat{\mathbf{z}}$ directly into $R_{\hat{\mathbf{u}}}(\alpha)$ to obtain the three continuous control gates:

$$R_x(\alpha) = \begin{bmatrix} \cos(\alpha/2) & -i\sin(\alpha/2) \\ -i\sin(\alpha/2) & \cos(\alpha/2) \end{bmatrix}, \quad R_y(\alpha) = \begin{bmatrix} \cos(\alpha/2) & -\sin(\alpha/2) \\ \sin(\alpha/2) & \cos(\alpha/2) \end{bmatrix}, \quad R_z(\alpha) = \begin{bmatrix} e^{-i\alpha/2} & 0 \\ 0 & e^{+i\alpha/2} \end{bmatrix}$$

Watch right-hand-rule directions on the Bloch sphere carefully:
- Thumb pointing along **$+Z$**: $R_z(\alpha)$ advances azimuth $\phi \to \phi + \alpha$ counter-clockwise when viewed from above $+Z$ (leaving poles $\lvert 0\rangle, \lvert 1\rangle$ invariant up to phase $e^{\mp i\alpha/2}$).
- Thumb pointing along **$+Y$**: $R_y(\theta)\lvert 0\rangle = \cos(\theta/2)\lvert 0\rangle + \sin(\theta/2)\lvert 1\rangle$ tips $\lvert 0\rangle$ smoothly down along the $+X$ prime meridian toward $+\theta$!
- Thumb pointing along **$+X$**: $R_x(\theta)\lvert 0\rangle = \cos(\theta/2)\lvert 0\rangle - i\sin(\theta/2)\lvert 1\rangle$ tips $+Z$ toward **$-Y$** (right-hand wrap from $+Z$ toward $-Y$ around $+X$!). Check $\theta = \pi/2$: $\frac{1}{\sqrt{2}}(\lvert 0\rangle - i\lvert 1\rangle) = \lvert -i\rangle$!

### 1.1 Exact $Z\text{--}Y\text{--}Z$ Euler Decomposition of ANY Single-Qubit Unitary ($U \in U(2)$)

In robotics, **any** 3D rigid-body orientation matrix in $SO(3)$ decomposes into three sequential gimbal turns around just *two* orthogonal axes ($Z\text{--}Y\text{--}Z$ Euler angles $(\delta, \gamma, \beta)$). Exactly the same **Euler Rotation Theorem** governs EVERY quantum hardware compiler: you never need a dedicated $X$-coil AND $Y$-coil AND arbitrary-axis coil—if hardware implements continuous $R_z$ phase frames plus $R_y$ (or calibrated $\sqrt{X}$ pulses), it synthesizes **ANY $2\times 2$ unitary gate $U$** in three elementary rotations:

$$U = e^{i\alpha}\, R_z(\beta)\, R_y(\gamma)\, R_z(\delta)$$

Multiply those three $2\times 2$ matrices explicitly (applied right-to-left: first $R_z(\delta)$, then $R_y(\gamma)$, then $R_z(\beta)$):

$$e^{i\alpha}\, R_z(\beta) R_y(\gamma) R_z(\delta) = e^{i\alpha}\begin{bmatrix} e^{-i(\beta+\delta)/2}\cos(\gamma/2) & -e^{-i(\beta-\delta)/2}\sin(\gamma/2) \\ e^{+i(\beta-\delta)/2}\sin(\gamma/2) & e^{+i(\beta+\delta)/2}\cos(\gamma/2) \end{bmatrix}$$

Compare magnitude and phase entry by entry against ANY target $2\times 2$ unitary $U = \begin{bmatrix} u_{00} & u_{01} \\ u_{10} & u_{11} \end{bmatrix}$:
1. Extract tilt angle $\gamma \in [0, \pi]$ cleanly from top-left modulus: $\cos(\gamma/2) = \lvert u_{00}\rvert \implies \gamma = 2\arccos(\lvert u_{00}\rvert)$.
2. Factor out determinant phase $e^{2i\alpha} = \det(U)$, then read phase sums $\beta + \delta$ and differences $\beta - \delta$ straight off the four matrix arguments!

> **Worked Example 1 — Compiling $(3/5)\lvert 0\rangle + (4i/5)\lvert 1\rangle$ AND Exact $Z\text{--}Y\text{--}Z$ Decomposition of $X$ & $H$:**
> 1. **Steering $\lvert 0\rangle \to \frac{3}{5}\lvert 0\rangle + \frac{4i}{5}\lvert 1\rangle$:** Set $\theta = 2\arctan(4/3) \approx 106.26^\circ$, apply $R_y(\theta)\lvert 0\rangle = [3/5,\; 4/5]^T$ (onto $+X$ prime meridian), then apply $S = e^{i\pi/4} R_z(\pi/2)$ ($+90^\circ$ around $Z$) to land cleanly at $(0,\; +0.96,\; -0.28)$!
> 2. **Exact $Z\text{--}Y\text{--}Z$ Compilation of Hadamard $H = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$:**
>    Notice $\det(H) = -1 = e^{i\pi}$, so extracting global phase $e^{i\alpha} = e^{i\pi/2} = +i$ reduces $e^{-i\alpha}H$ to an $SU(2)$ matrix matched cleanly by $\beta = 0, \gamma = \pi/2, \delta = \pi$. Verify $i\,R_y(\pi/2)\,R_z(\pi)$ directly entry by entry:
>    - $R_z(\pi) = \begin{bmatrix} -i & 0 \\ 0 & +i \end{bmatrix}$, $\quad R_y(\pi/2) = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$.
>    - Multiply right-to-left:
>      $$i\,R_y(\pi/2)\,R_z(\pi) = i\,\frac{1}{\sqrt{2}}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} -i & 0 \\ 0 & +i \end{bmatrix} = \frac{i}{\sqrt{2}}\begin{bmatrix} -i & -i \\ -i & +i \end{bmatrix} = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \mathbf{H}\;\checkmark$$
>    Even better: check how real IBM/Qiskit superconducting chips compile ANY gate using **Virtual-Z** (zero-error software frame updates!) + just two calibrated fixed $\pi/2$ microwave pulses ($\sqrt{X}$):
>    $$U(\theta,\phi,\lambda) = e^{i\alpha}\, R_z(\phi + \pi)\,\sqrt{X}\, R_z(\theta + \pi)\,\sqrt{X}\, R_z(\lambda)$$
>    Because software $R_z$ costs **zero physical time and zero microwave error**, hardware only calibrates one single microwave amplitude ($\sqrt{X}$)!

<!-- FLOW_VISUAL: Bloch Sphere Rotations vs 3D Euler Gimbal | Duration: 8s | Conceptual visualization comparing 3D rigid-body Euler rotations Ry followed by Rz against a qubit state arrow tilting down from North Pole |0> to latitude theta and swinging 90 degrees around Z onto the +Y hemisphere -->

---

## 2. Clifford Gates ($H, S$), Conjugation Rules ($HZH = X$) & Non-Clifford $T$ Universality

While continuous rotation angles parameterize pulse waveforms, digital quantum circuit schematics rely on a crisp discrete gate vocabulary:

| Gate | Exact $2\times 2$ Matrix | Determinant / Global Phase | Bloch Axis & Turn Angle | Key Algebraic Identities |
| :--- | :--- | :--- | :--- | :--- |
| **Hadamard ($H$)** | $\frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ | $\det = -1$ ($i R_{\hat{u}}(\pi)$) | **$180^\circ$ ($\pi$)** flip around $(X+Z)/\sqrt{2}$ | $H^2 = I$; swaps $\lvert 0\rangle \leftrightarrow \lvert +\rangle$, $\lvert 1\rangle \leftrightarrow \lvert -\rangle$ |
| **Phase ($S = \sqrt{Z}$)** | $\begin{bmatrix} 1 & 0 \\ 0 & i \end{bmatrix}$ | $e^{i\pi/4} R_z(\pi/2)$ | **$90^\circ$ ($\pi/2$)** CCW around $+Z$ | $S^2 = Z$, $S^4 = I$; maps $\lvert +\rangle \to \lvert +i\rangle$ |
| **$\sqrt{X}$ ($SX$ Pulse)** | $\frac{1}{2}\begin{bmatrix} 1+i & 1-i \\ 1-i & 1+i \end{bmatrix}$ | $e^{i\pi/4} R_x(\pi/2)$ | **$90^\circ$ ($\pi/2$)** CCW around $+X$ | $(SX)^2 = X$; maps $\lvert 0\rangle \to \lvert -i\rangle$ |
| **$\pi/8$ Gate ($T = \sqrt{S}$)** | $\begin{bmatrix} 1 & 0 \\ 0 & e^{i\pi/4} \end{bmatrix}$ | $e^{i\pi/8} R_z(\pi/4)$ | **$45^\circ$ ($\pi/4$)** CCW around $+Z$ | $T^2 = S$, $T^4 = Z$, $T^8 = I$; **breaks Clifford trap!** |

### 2.1 Conjugation Identities: Transforming Observable Frames ($HZH = X$, $SXS^\dagger = Y$)

Look closely at what happens when you **sandwich** (conjugate) one Pauli observable between unitary frame transformations $U P U^\dagger$: just like transforming a Cauchy stress tensor $\boldsymbol{\sigma}' = R \boldsymbol{\sigma} R^T$ into a $45^\circ$-rotated material axis turns pure normal tension into shear tension, conjugating Pauli operators rotates physical measurement axes cleanly!

> **Worked Example 2 — Proving $H Z H = X$, $H X H = Z$, and $S X S^\dagger = Y$ Explicitly:**
> 1. **Hadamard maps phase-flip $Z$ to bit-flip $X$ ($H = H^\dagger$ is Hermitian & unitary):**
>    $$Z H = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}$$
>    $$H(Z H) = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 1-1 & 1+1 \\ 1+1 & 1-1 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} = \mathbf{X}\;\checkmark$$
>    Multiply left & right by $H$ ($H^2 = I$) immediately giving **$H X H = Z$**! What about $H Y H$? Since $Y = i X Z$, $H Y H = i(H X H)(H Z H) = i Z X = \mathbf{-Y}$! Geometrically: a $180^\circ$ flip around the diagonal $X+Z$ line swaps $X \leftrightarrow Z$ and flips $+Y \to -Y$ cleanly!
> 2. **Phase gate maps $X$ to $Y$ ($S = \text{diag}(1, i)$, $S^\dagger = \text{diag}(1, -i)$):**
>    $$S X S^\dagger = \begin{bmatrix} 1 & 0 \\ 0 & i \end{bmatrix}\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 0 & -i \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ i & 0 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 0 & -i \end{bmatrix} = \begin{bmatrix} 0 & -i \\ i & 0 \end{bmatrix} = \mathbf{Y}\;\checkmark$$

### 2.2 Gate Order Non-Commutativity ($HS \neq SH$) & Universal Compilation with $\{H, T\}$

Does gate order matter in quantum circuits? Multiply $H S\lvert 0\rangle$ vs. $S H\lvert 0\rangle$:
- **$H S\lvert 0\rangle$:** First $S$ keeps $\lvert 0\rangle$ invariant (North Pole stays put under $Z$-spin!), then $H$ drops it onto **$+X$** ($\lvert +\rangle$).
- **$S H\lvert 0\rangle$:** First $H$ tips $\lvert 0\rangle$ onto $+X$ ($\lvert +\rangle$), then $S$ rotates $90^\circ$ around $Z$ onto **$+Y$** ($\lvert +i\rangle$)!
Because $H S \neq S H$, quantum circuits must always be multiplied cleanly in strict right-to-left execution order!

Now check one deep computer science question: gates built strictly from **Clifford gates** $\{H, S, \text{CNOT}\}$ map every Pauli matrix strictly onto another Pauli matrix (visiting ONLY the 6 cardinal axis poles $\pm X, \pm Y, \pm Z$ and the 24 cube/octahedral symmetries!). By the **Gottesman–Knill Theorem**, ANY circuit containing thousands of Clifford gates $\{H, S, \text{CNOT}\}$ on $\lvert 0\dots 0\rangle$ can be simulated **efficiently in polynomial time on a classical laptop**—zero quantum speedup!

How do we break out of that $24$-point octahedral cage to reach the *entire* Bloch sphere arbitrarily closely? **Replace $90^\circ$ $S$ with $45^\circ$ $T$!** Combining $H$ and $T$ creates irrational rotation angles around tilted axes! Check the eigen-angle of product **$T H$**:
$$\text{Tr}(T H) = \frac{1}{\sqrt{2}}(1 - e^{i\pi/4})$$
Compute the exact Bloch rotation angle $\theta_{TH}$ using $\text{Tr}(R_{\hat{u}}(\theta)) = 2\cos(\theta/2)$ (after extracting determinant phase $e^{i\pi/8}e^{i\pi/2}$):
Because $\det(T) = e^{i\pi/4}$ and $\det(H) = -1 = e^{i\pi}$, their product has $\det(TH) = e^{i 5\pi/4} \implies$ factoring out global phase $e^{i\alpha} = e^{i 5\pi/8}$ leaves a pure $SU(2)$ matrix $e^{-i5\pi/8}TH$ whose trace equals $2\cos(\theta_{TH}/2)$, so:
$$\lvert\text{Tr}(T H)\rvert = \frac{1}{\sqrt{2}}\sqrt{(1 - \cos\tfrac{\pi}{4})^2 + \sin^2\tfrac{\pi}{4}} = \sqrt{1 - \frac{1}{\sqrt{2}}} \implies \cos(\theta_{TH}/2) = \frac{1}{2}\sqrt{1 - \frac{1}{\sqrt{2}}}$$
By Jacobi/irrational-rotation number theory, $\theta_{TH}/\pi$ is **irrational**! Therefore, repeating combinations of $\{H, T\}$ spirals endlessly across the sphere without ever closing cleanly—densely covering **every** $2\times 2$ unitary matrix! The **Solovay–Kitaev Theorem** proves that approximating any arbitrary rotation $R_z(\phi)$ to ultra-tight precision $\epsilon$ requires only **$O\bigl(\log^c(1/\epsilon)\bigr)$** ($c \approx 1\text{--}3.97$) $\{H, T\}$ gates—explaining why **Fault-Tolerant Error Correction costs scale directly with non-Clifford $T$-gate count**!

> **Worked Example 3 — Building Exact $R_z$ Rotations & Multi-Gate Algebra ($H T H$):**
> Compute the single-qubit $X$-axis $45^\circ$ rotation built by sandwiching $T$ inside Hadamards ($U = H T H$, ignoring overall phase $e^{i\pi/8}$):
> - Write $T = e^{i\pi/8} R_z(\pi/4) = e^{i\pi/8}\bigl(\cos(\pi/8) I - i\sin(\pi/8) Z\bigr)$.
> - Sandwich with $H$ using $H I H = I$ and $H Z H = X$:
>   $$H T H = e^{i\pi/8}\bigl(\cos(\pi/8) I - i\sin(\pi/8) (H Z H)\bigr) = e^{i\pi/8}\bigl(\cos(\pi/8) I - i\sin(\pi/8) X\bigr) = \mathbf{e^{i\pi/8} R_x(\pi/4)}$$
> Two free Hadamard conjugates instantly turned a $+Z$ $45^\circ$ $T$-gate cleanly into a $+X$ $45^\circ$ rotation!

<!-- FLOW_VISUAL: Hadamard Axis Swap and S/T Quarter-Eighth Clocks | Duration: 9s | Conceptual visualization showing Hadamard tilting 180 degrees around the diagonal X+Z bisector to exchange Z and X poles, paired with S stepping 90 degrees and T stepping 45 degrees around the equator -->

---

## 3. Physics Integrity Check: Single-Qubit Bloch Sphere Limits & Hardware Gate Noise

As emphasized in open Qiskit pedagogy (`curriculum/pedagogy_references.md`):
- **Single-Qubit Limit:** The 3D Bloch sphere has strictly **3 real coordinates** $(x, y, z) = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$, representing **one unentangled pure qubit** on surface $r = 1$ (or one decohered mixed qubit inside radius $r < 1$, Lesson 3.3).
- **Where Single-Qubit Geometry Breaks:** Two pure qubits live in $\mathbb{C}^4$ ($6$ real parameters modulo global phase). Once **entangled** (Lesson 3.2), individual qubits lose pure Bloch arrows completely—each reduced single-qubit state shrinks to $(0, 0, 0)$ at the dead center of the sphere even while the 2-qubit pair holds $100\%$ joint purity!
- **Physical Pulse Calibration Note:** In superconducting transmons, $R_x$ and $R_y$ are calibrated microwave envelope pulses ($\sim 15\text{--}25\text{ ns}$, $\sim 99.9\%$ fidelity), whereas $R_z, S, T$ execute as instantaneous **Virtual-Z** frame phase updates in FPGA software with practically zero duration and negligible error. Fault-tolerant surface codes, however, reverse this hierarchy: Clifford $\{H, S, \text{CNOT}\}$ gates become cheap transversal/braided operations, while $T$ requires expensive "magic-state distillation" factories!

---

## 4. Formula & Concept Quick-Reference Cheat Sheet

| Quantity / Gate | Exact Formula / Matrix | Bloch Action | Engineering / Compiler Role |
| :--- | :--- | :--- | :--- |
| Bloch ket state | $\lvert\psi(\theta,\phi)\rangle = \cos(\frac{\theta}{2})\lvert 0\rangle + e^{i\phi}\sin(\frac{\theta}{2})\lvert 1\rangle$ | Point $(\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta)$ | Spinor unit sphere ($r=1$ pure, $r<1$ mixed) |
| General $SU(2)$ axis rotation | $R_{\hat{\mathbf{u}}}(\alpha) = \cos(\frac{\alpha}{2})I - i\sin(\frac{\alpha}{2})(\hat{\mathbf{u}}\cdot\vec{\sigma})$ | Turn $\alpha$ CCW around $\hat{\mathbf{u}}$ ($4\pi = +I$) | Rodrigues / quaternion rigid-body twin |
| Continuous $R_y(\alpha), R_z(\alpha)$ | $R_y: \begin{bmatrix}\cos\frac{\alpha}{2} & -\sin\frac{\alpha}{2}\\ \sin\frac{\alpha}{2} & \cos\frac{\alpha}{2}\end{bmatrix}$, $R_z: \text{diag}(e^{-i\alpha/2}, e^{i\alpha/2})$ | Meridian tip ($Y$) / equator spin ($Z$) | $R_y$: microwave pulse; $R_z$: Virtual-Z frame |
| Exact $Z\text{--}Y\text{--}Z$ Euler theorem | $U = e^{i\alpha} R_z(\beta) R_y(\gamma) R_z(\delta)$ | Decomposes any $2\times 2$ unitary | Compiles arbitrary gates onto fixed basis gates |
| Clifford conjugations | $HZH = X$, $HXH = Z$, $HYH = -Y$, $SXS^\dagger = Y$ | Swaps coordinate axes by $90^\circ / 180^\circ$ | Basis changes ($Z$-readout $\leftrightarrow X/Y$ readout) |
| Discrete $T$ gate universality | $T = \text{diag}(1, e^{i\pi/4})$, $T^2 = S$, $T^4 = Z$, $T^8 = I$ | $+45^\circ$ equator step | Breaks Clifford simulability via Solovay–Kitaev |

---

## 5. Common Misconceptions & Engineering Pitfalls

| Misconception | Why It Fails | Correct Quantum Principle |
| :--- | :--- | :--- |
| *"Orthogonal states $\lvert 0\rangle$ and $\lvert 1\rangle$ sit $90^\circ$ apart on the Bloch sphere."* | Confuses Hilbert vector angle ($\langle 0\vert 1\rangle = 0$) with Bloch polar angle $\theta = 2 \times 90^\circ = 180^\circ$. | Orthogonal kets sit at antipodal opposite poles ($+Z$ and $-Z$) because of $\theta/2$ parameterization! |
| *"Rotating a qubit $360^\circ$ leaves $\lvert\psi\rangle$ unchanged identically."* | $\cos(2\pi/2) = \cos\pi = -1$ multiplies the vector by $-I$ (spinor double cover!). | Full identity $+I$ requires $720^\circ$ ($4\pi$); $-1$ relative phase becomes visible inside controlled interference. |
| *"Applying $S$ then $H$ gives the same state as $H$ then $S$ on $\lvert 0\rangle$."* | Assumes diagonal/orthogonal rotations commute ($AB \neq BA$ in 3D rotations!). | $HS\lvert 0\rangle = \lvert +\rangle$ ($+X$), whereas $SH\lvert 0\rangle = \lvert +i\rangle$ ($+Y$)! |
| *"Ten entangled qubits can be drawn as ten arrows spinning on a Bloch sphere."* | Misses exponential $2^n$ correlations invisible to 3-coordinate local marginals. | Entangled single qubits shrink to the dead center $(0,0,0)$ inside the Bloch ball! |

---

## 6. Self-Check Practice Problems (Worked Step-by-Step)

### Problem 1 — Reconstructing Bloch Coordinates, Overlap & Global-Phase Check
A qubit sits in normalized state $\lvert\psi\rangle = \frac{1}{2}\lvert 0\rangle + \frac{\sqrt{3}}{2}e^{i\pi/3}\lvert 1\rangle$.
1. Identify spherical Bloch angles $(\theta, \phi)$ in degrees and compute exact 3D Bloch coordinates $(x, y, z) = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$, checking $x^2 + y^2 + z^2 = 1$.
2. Compute measurement probabilities in all three cardinal bases: $P(Z=0)$, $P(X=+)$, and $P(Y=+i)$.
3. Multiply $\lvert\psi\rangle$ by global phase $e^{i\pi/7}$ and prove none of $(x, y, z)$ change!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Bloch angles & 3D vector:** Set $\cos(\theta/2) = \frac{1}{2} \implies \theta/2 = 60^\circ \implies \theta = \mathbf{120^\circ}$ ($\sin(120^\circ) = \frac{\sqrt{3}}{2}$, $\cos(120^\circ) = -\frac{1}{2}$), with azimuth $\phi = \pi/3 = \mathbf{60^\circ}$:
   - $x = \sin(120^\circ)\cos(60^\circ) = \frac{\sqrt{3}}{2}\cdot\frac{1}{2} = \mathbf{\frac{\sqrt{3}}{4} \approx +0.4330}$
   - $y = \sin(120^\circ)\sin(60^\circ) = \frac{\sqrt{3}}{2}\cdot\frac{\sqrt{3}}{2} = \mathbf{+\frac{3}{4} = +0.7500}$
   - $z = \cos(120^\circ) = \mathbf{-\frac{1}{2} = -0.5000}$
   Check norm: $\left(\frac{\sqrt{3}}{4}\right)^2 + \left(\frac{3}{4}\right)^2 + \left(-\frac{1}{2}\right)^2 = \frac{3}{16} + \frac{9}{16} + \frac{4}{16} = \frac{16}{16} = \mathbf{1}\;\checkmark$
2. **All three measurement bases ($P(+P_k) = \frac{1 + \langle P_k\rangle}{2}$):**
   - $P(Z=0) = \lvert\frac{1}{2}\rvert^2 = \frac{1 + (-0.5)}{2} = \mathbf{25.0\%}$ ($75\%$ in $\lvert 1\rangle$).
   - $P(X=+) = \frac{1 + 0.4330}{2} = \mathbf{71.65\%}$.
   - $P(Y=+i) = \frac{1 + 0.7500}{2} = \mathbf{87.50\%}$.
3. **Global phase invariance:** Under $\lvert\psi'\rangle = e^{i\pi/7}\lvert\psi\rangle$, $\alpha' = e^{i\pi/7}\alpha$ and $\beta' = e^{i\pi/7}\beta$, so conjugation cancels global phase identically: $(\alpha')^* \beta' = e^{-i\pi/7}e^{+i\pi/7}\alpha^*\beta = \alpha^*\beta \implies (x', y', z') = (x, y, z)\;\checkmark$.

</details>

---

### Problem 2 — Compiling Arbitrary Unitary Gates with $Z\text{--}Y\text{--}Z$ Euler & Virtual-Z Decomposition
Consider the single-qubit **Pauli-$Y$ gate** $Y = \begin{bmatrix} 0 & -i \\ i & 0 \end{bmatrix}$ and the **$SX = \sqrt{X}$ gate** $\frac{1}{2}\begin{bmatrix} 1+i & 1-i \\ 1-i & 1+i \end{bmatrix}$.
1. Find the exact global phase $\alpha$ and $Z\text{--}Y\text{--}Z$ Euler parameters $(\beta, \gamma, \delta)$ such that $Y = e^{i\alpha} R_z(\beta) R_y(\gamma) R_z(\delta)$ (with compact choice $\beta = \delta = 0$), and explain why no pure-$SU(2)$ ($\alpha = 0$) decomposition exists.
2. Prove $(SX)^2 = X$ directly by matrix multiplication, check $S^\dagger (SX) S$ vs. $S (SX) S^\dagger$, and show which one implements **$\sqrt{Y}$** using only calibrated $\sqrt{X}$ pulses and zero-duration software $Z$-frames!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Check $Z\text{--}Y\text{--}Z$ factors for $Y$:** Compute $\det(Y) = 0 - (-i)(i) = -1 = e^{i\pi}$. Every product $R_z(\beta) R_y(\gamma) R_z(\delta)$ belongs to $SU(2)$ and has determinant $+1$, so $\det(e^{i\alpha} R_z(\beta) R_y(\gamma) R_z(\delta)) = e^{2i\alpha}$ forces $e^{2i\alpha} = -1$, meaning global phase $e^{i\alpha} = \pm i$ ($\alpha = \pm\pi/2 \pmod{2\pi}$) is unavoidable—no $\alpha = 0$ decomposition exists!
   Taking $e^{i\alpha} = +i$ ($\alpha = \pi/2$) and $\gamma = \pi$ gives $R_y(\pi) = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$: multiplying directly by $i$ produces $i\,R_y(\pi) = \begin{bmatrix} 0 & -i \\ +i & 0 \end{bmatrix} = \mathbf{Y}$ identically with $\beta = \delta = 0, \gamma = \pi, \alpha = \pi/2\;\checkmark$ (equivalently, $-iY = R_y(\pi) \in SU(2)$ up to global phase).
2. **Verify $(SX)^2 = X$:** Factor out $\frac{1}{2}$:
   $$(SX)^2 = \frac{1}{4}\begin{bmatrix} 1+i & 1-i \\ 1-i & 1+i \end{bmatrix}^2$$
   Note $(1+i)^2 = 2i$, $(1-i)^2 = -2i$, and $(1+i)(1-i) = 1 - i^2 = 2$:
   - Diagonal entries: $(2i + (-2i)) / 4 = \mathbf{0}$.
   - Off-diagonal entries: $(2 + 2) / 4 = \mathbf{1}$.
   Thus $(SX)^2 = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} = \mathbf{X}\;\checkmark$.
3. **Zero-pulse-recalibration $\sqrt{Y}$ via $S (SX) S^\dagger$:** Remember from Worked Example 2 that $S X S^\dagger = Y$! Squaring $U = S (SX) S^\dagger$ cancels inner $S^\dagger S = I$:
   $$U^2 = S(SX)S^\dagger S(SX)S^\dagger = S(SX)^2 S^\dagger = S X S^\dagger = \mathbf{Y}$$
   And checking $S^\dagger (SX) S$ gives $\sqrt{-Y}$, whereas **$S (SX) S^\dagger$ builds $\sqrt{Y}$ with ZERO new physical pulse amplitude calibration**—only software $Z$ frame rotations around an existing calibrated $\sqrt{X}$ pulse!

</details>

---

### Problem 3 — Matrix Conjugation & $720^\circ$ Interference Detection
Suppose two qubits enter an interference circuit where Qubit 1 starts in $\lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$ and controls whether Qubit 2 receives a $360^\circ$ spinor rotation $U = R_z(2\pi) = -I$:
1. Compute the action of controlled-$U$ on joint state $\lvert +\rangle \otimes \lvert 0\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle\lvert 0\rangle + \lvert 1\rangle\lvert 0\rangle)$ (applying $I$ when control $= 0$, and $R_z(2\pi) = -I$ when control $= 1$).
2. Apply a final Hadamard $H$ to Control Qubit 1 and measure Control Qubit 1 in $Z$. What outcome appears with $100\%$ certainty—proving that the $-1$ spinor phase flip from a $360^\circ$ rotation IS physically observable?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Apply controlled-$R_z(2\pi)$:** When control Qubit 1 is $\lvert 0\rangle$, target Qubit 2 stays $+\lvert 0\rangle$. When control Qubit 1 is $\lvert 1\rangle$, target Qubit 2 multiplies by $R_z(2\pi) = -I$:
   $$\frac{1}{\sqrt{2}}\Bigl(\lvert 0\rangle\lvert 0\rangle + \lvert 1\rangle(-I\lvert 0\rangle)\Bigr) = \frac{1}{\sqrt{2}}\bigl(\lvert 0\rangle - \lvert 1\rangle\bigr)\otimes\lvert 0\rangle = \mathbf{\lvert -\rangle \otimes \lvert 0\rangle}$$
   *(Notice Phase Kickback turned the $360^\circ$ spinor minus sign directly into a relative phase flip on Control Qubit 1!)*
2. **Apply $H$ to Control Qubit 1:** Since $H\lvert +\rangle = \lvert 0\rangle$ while $H\lvert -\rangle = \lvert 1\rangle$, Control Qubit 1 exits deterministically in **$\mathbf{100\%\;\lvert 1\rangle}$** (whereas no rotation $R_z(0) = +I$ gives **$100\%\;\lvert 0\rangle$**)! This exact neutron/spinor interferometry experiment (Werner et al., 1975) directly proved the $4\pi$ spinor double-cover minus sign in real metal crystals!

</details>

---

### Problem 4 — Counting $T$-Gates for Discrete $Z$-Rotations vs. Bloch Visualization
Compare applying discrete gate chains starting from equator state $\lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$:
1. Evaluate $\lvert\psi_A\rangle = T^3 H S\lvert 0\rangle$: compute the final $2\times 1$ state vector, its Bloch azimuth angle $\phi$ in degrees, and exact probabilities $P(X=+)$ and $P(Y=+i)$.
2. Why does the Solovay–Kitaev Theorem say $\{H, T\}$ replaces continuous analog $R_z(\theta)$ dials when building fault-tolerant error-corrected computers?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Trace gate sequence step by step from right to left on $\lvert 0\rangle$:**
   - Step 1 ($S\lvert 0\rangle$): leaves North Pole unchanged $\to \lvert 0\rangle$.
   - Step 2 ($H\lvert 0\rangle$): drops to equator $+X$ ($\phi = 0^\circ$) $\to \lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$.
   - Step 3 ($T^3\lvert +\rangle$): $T^3 = \text{diag}(1, e^{i3\pi/4})$ advances equator azimuth by $3 \times 45^\circ = \mathbf{135^\circ}$ ($\frac{3\pi}{4}$):
     $$\lvert\psi_A\rangle = \frac{1}{\sqrt{2}}\bigl(\lvert 0\rangle + e^{i 3\pi/4}\lvert 1\rangle\bigr) = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -\frac{\sqrt{2}}{2} + i\frac{\sqrt{2}}{2} \end{bmatrix}$$
   - Coordinates at $(\theta = 90^\circ, \phi = 135^\circ)$: $x = \cos(135^\circ) = -\frac{\sqrt{2}}{2} \approx -0.7071$, $y = \sin(135^\circ) = +\frac{\sqrt{2}}{2} \approx +0.7071$, $z = 0$.
   - Outcomes: $P(X=+) = \frac{1 - 0.7071}{2} \approx \mathbf{14.64\%}$, $\quad P(Y=+i) = \frac{1 + 0.7071}{2} \approx \mathbf{85.36\%}$.
2. **Why discrete $\{H, T\}$ replaces continuous dials in fault tolerance:** Continuous analog rotation angles $\theta$ cannot be stabilized cleanly by digital quantum error-correcting parity checks—tiny analog angle drift accumulates catastrophically! Discrete Clifford $\{H, S\}$ + non-Clifford $\{T\}$ form a tiny fault-tolerant digital gate alphabet that Solovay–Kitaev compiles arbitrarily close to any continuous $R_z(\theta)$ using only $O(\log^c(1/\epsilon))$ gates!

</details>

---

## 7. Summary & Bridge Forward to Lesson 3.2 (Tensor Products & Entanglement)
- **Single-Qubit Geometry:** Every normalized single qubit sits cleanly at $(\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta)$ on the unit Bloch sphere; $SU(2)$ gates rotate the state via $R_{\hat{\mathbf{u}}}(\alpha)$ ($4\pi$ double cover) and compile into $Z\text{--}Y\text{--}Z$ Euler angles.
- **Clifford vs. Universal Hardware:** $H$ swaps $Z \leftrightarrow X$ ($HZH = X$), $S$ steps $90^\circ$ around $Z$, and $T$ ($45^\circ$) unlocks universal Solovay–Kitaev compilation.
- **Verify Live & Next Lesson:** Explore the interactive 3D Bloch Euler Lab inside `web/lesson_05.html`, then advance straight into **Lesson 3.2 (`lesson_06.html`) — Multi-Qubit Tensor Products, Bell States, CHSH Nonlocality & Quantum Teleportation**, where single Bloch arrows disappear into $2^n$-dimensional entanglement!
