---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 3, Lesson 1: The Bloch Sphere & Single-Qubit Gates
### Bloch Coordinates, $Z\text{--}Y\text{--}Z$ Euler Compilation & Universal $\{H, T\}$ Gates

- **Big Idea:** Every pure single-qubit state maps onto the unit 3D **Bloch sphere** $(x, y, z) = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$, and single-qubit gates execute unitary rigid-body rotations $R_{\hat{\mathbf{u}}}(\alpha)$ around arbitrary axes.
- **ME Bridge:** Rodrigues axis-angle matrices & unit quaternions ($4\pi$ belt-trick double cover) and $Z\text{--}Y\text{--}Z$ robotic gimbal Euler angles.

---

## Slide 2: Half-Angle Geometry & Six Cardinal Bloch Landmarks
$$\lvert\psi(\theta, \phi)\rangle = \cos\!\left(\frac{\theta}{2}\right)\lvert 0\rangle + e^{i\phi}\sin\!\left(\frac{\theta}{2}\right)\lvert 1\rangle \implies (x,y,z) = (\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta)$$
- Orthogonal kets $\lvert 0\rangle$ ($\theta = 0^\circ$) and $\lvert 1\rangle$ ($\theta = 180^\circ$) sit **$180^\circ$ antipodal** at $+Z$ and $-Z$ poles!
- Cardinal equator axes: $\lvert\pm\rangle$ at $(\pm 1, 0, 0)$, $\lvert\pm i\rangle$ at $(0, \pm 1, 0)$.

---

## Slide 3: Rodrigues Formula ($SU(2) \to SO(3)$) & The $720^\circ$ Belt Trick
$$R_{\hat{\mathbf{u}}}(\alpha) = \cos\!\left(\frac{\alpha}{2}\right) I - i\sin\!\left(\frac{\alpha}{2}\right)(u_x X + u_y Y + u_z Z)$$
- **Spinor Double Cover:** Turning $\alpha = 2\pi$ ($360^\circ$) gives $\cos(\pi) I = \mathbf{-I}$ (detectable via controlled interferometry!); full $+I$ requires **$4\pi = 720^\circ$**!
- Any two states separated by Bloch angle $\Theta$ obey overlap $\lvert\langle\psi_1\vert\psi_2\rangle\rvert^2 = \cos^2(\Theta/2)$.

---

## Slide 4: Continuous Control Rotations ($R_x, R_y, R_z$)

`<!-- FLOW_VISUAL: Bloch Sphere Rotations vs 3D Euler Gimbal | Duration: 8s | Conceptual visualization comparing 3D rigid-body Euler rotations Ry followed by Rz against a qubit state arrow tilting down from North Pole |0> to latitude theta and swinging 90 degrees around Z onto the +Y hemisphere -->`

- $R_y(\theta)\lvert 0\rangle = \cos(\theta/2)\lvert 0\rangle + \sin(\theta/2)\lvert 1\rangle$ tips down the $+X$ prime meridian.
- **Worked Steering to $(3/5)\lvert 0\rangle + (4i/5)\lvert 1\rangle$:** Apply $R_y(2\arctan(4/3))$ to reach $[3/5, 4/5]^T$, then $S$ ($+90^\circ$ around $Z$) $\to (0, +0.96, -0.28)$!

---

## Slide 5: Exact $Z\text{--}Y\text{--}Z$ Euler Theorem & Hardware Virtual-$Z$ Compilation
$$U = e^{i\alpha}\, R_z(\beta)\, R_y(\gamma)\, R_z(\delta)$$
- **Robotic Twin:** Any $2\times 2$ unitary decomposes cleanly into three sequential rotations using just $Z$ and $Y$ axes!
- **IBM/Qiskit Transmon Compilation:** Express any gate as $e^{i\alpha} R_z(\phi+\pi)\sqrt{X} R_z(\theta+\pi)\sqrt{X} R_z(\lambda)$—hardware only calibrates **one** microwave $\sqrt{X}$ pulse while $R_z$ runs free in FPGA software!

---

## Slide 6: Discrete Gate Toolkit ($H$, $S$, $\sqrt{X}$, $T$)

`<!-- FLOW_VISUAL: Hadamard Axis Swap and S/T Quarter-Eighth Clocks | Duration: 9s | Conceptual visualization showing Hadamard tilting 180 degrees around the diagonal X+Z bisector to exchange Z and X poles, paired with S stepping 90 degrees and T stepping 45 degrees around the equator -->`

- **Hadamard ($H$):** $180^\circ$ flip around $(X+Z)/\sqrt{2}$; maps $\lvert 0\rangle \leftrightarrow \lvert +\rangle$ and $\lvert 1\rangle \leftrightarrow \lvert -\rangle$.
- **Phase ($S = \sqrt{Z}$):** $+90^\circ$ around $+Z$ ($S^2 = Z$, $S^4 = I$).
- **Non-Clifford $T = \sqrt{S}$:** $+45^\circ$ around $+Z$ ($T^2 = S$, $T^4 = Z$, $T^8 = I$).

---

## Slide 7: Pauli Frame Conjugations ($HZH = X$, $SXS^\dagger = Y$)
- **Hadamard Basis Swap:** $Z H = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} \implies H Z H = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} = X$ (and $H X H = Z$, $H Y H = -Y$)!
- **Equatorial Frame Shift:** $S X S^\dagger = Y$ (rotates $+X$ measurement cleanly onto $+Y$).
- **Sandwiched $T$ Gate Identity:** $H T H = e^{i\pi/8} R_x(\pi/4)$ converts a free $Z$ phase into a $45^\circ$ $X$ rotation!

---

## Slide 8: Order Matters ($HS \neq SH$) & Solovay–Kitaev Universality
- Apply to $\lvert 0\rangle$: $H S\lvert 0\rangle = H\lvert 0\rangle = \lvert +\rangle$ ($+X$), whereas $S H\lvert 0\rangle = S\lvert +\rangle = \lvert +i\rangle$ ($+Y$)!
- **Gottesman–Knill Cliffords $\{H, S, \text{CNOT}\}$:** Stay inside $24$ octahedral symmetries—classically simulable!
- **Adding $T$ ($45^\circ$):** Generates irrational Bloch rotation $TH$ that covers the entire sphere densely in $O(\log^c(1/\epsilon))$ gates (**Solovay–Kitaev**)!

---

## Slide 9: Worked Check — $360^\circ$ Neutron Spinor Interferometry
- Control Qubit 1 starts in $\lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$ and triggers controlled-$R_z(2\pi) = -I$ on Qubit 2:
  $$\frac{1}{\sqrt{2}}\bigl(\lvert 0\rangle\lvert 0\rangle + \lvert 1\rangle(-I\lvert 0\rangle)\bigr) = \lvert -\rangle\otimes\lvert 0\rangle$$
- Applying final $H$ on Qubit 1 maps $\lvert -\rangle \to \mathbf{100\%\;\lvert 1\rangle}$ (proving $360^\circ$ minus sign physically!).

---

## Slide 10: Worked Coordinate & Trace Check ($T^3 H S\lvert 0\rangle$)
- Right-to-left on $\lvert 0\rangle$: $S\lvert 0\rangle = \lvert 0\rangle \xrightarrow{H} \lvert +\rangle \xrightarrow{T^3} \frac{1}{\sqrt{2}}(\lvert 0\rangle + e^{i 3\pi/4}\lvert 1\rangle)$.
- Azimuth $\phi = 135^\circ \implies (x, y, z) = (-0.7071,\; +0.7071,\; 0)$.
- Readout probabilities: $P(X=+) \approx \mathbf{14.64\%}$, $P(Y=+i) \approx \mathbf{85.36\%}$.

---

## Slide 11: Physics Integrity Check — Single-Qubit Bloch Guardrail
- Bloch coordinates $(x, y, z)$ describe **one unentangled pure qubit** (surface $r=1$) or **mixed single qubit** ($r < 1$).
- **Do NOT draw 10 entangled qubits as 10 arrows!** Entangling qubits shrinks individual reduced vectors to the dead center $(0, 0, 0)$ while correlations live in $\mathbb{C}^{2^n}$.

---

## Slide 12: Common Pitfalls Summary
- **Antipodal poles:** $\lvert 0\rangle$ & $\lvert 1\rangle$ sit $180^\circ$ apart on the Bloch sphere, not $90^\circ$.
- **Gate non-commutativity:** Always read circuit diagrams left-to-right ($G_1$ then $G_2$), multiplying matrices right-to-left ($G_2 G_1$).
- **Fault-tolerant cost:** Non-Clifford $T$-gates dominate surface-code resource overhead (magic-state distillation).

---

## Slide 13: Interactive Lab & Bridge to Lesson 3.2 (Tensor Products)
- **Live Euler Lab (`web/lesson_05.html`):** Steer $(\theta, \phi)$ via $R_y, R_z$ sliders or click $H, S, T, X$ buttons and inspect Qiskit statevector verification plots!
- **Next Lesson (`lesson_06.html`):** Step beyond single qubits into **$2^n$ Tensor Products, Bell States, CHSH Nonlocality & Quantum Teleportation**!
