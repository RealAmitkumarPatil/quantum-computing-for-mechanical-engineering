---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 1, Lesson 3: Unitary Evolution & the Schrödinger Equation
### Lossless Rotations, Euler Clock Hands, Rabi Oscillations & Phase Beating

- **Big Idea:** Measurement uses Hermitian observables ($\hat{A} = \hat{A}^\dagger$, real eigenvalues). Closed time evolution uses **unitary operators** ($U^\dagger U = I$, unit-circle eigenvalues $e^{i\theta}$) that rotate state vectors without shrinking or stretching probability!
- **ME Bridge:** 2D/3D orthogonal coordinate rotations ($R^T R = I$) & undamped coupled modal dynamics ($\mathbf{M}\ddot{\mathbf{u}} + \mathbf{K}\mathbf{u} = \mathbf{0}$) vs. viscous Rayleigh damping ($\mathbf{C}\dot{\mathbf{u}}$).

---

## Slide 2: Mechanical Bridge — Orthogonal 3–4–5 Rotation ($R^T R = I$)

Rotate planar vectors counterclockwise with the $3\text{–}4\text{–}5$ rotation matrix:

$$R = \frac{1}{5}\begin{bmatrix} 3 & -4 \\ 4 & 3 \end{bmatrix}, \qquad R\mathbf{e}_1 = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix}, \qquad R\mathbf{e}_2 = \begin{bmatrix} -4/5 \\ 3/5 \end{bmatrix}$$

- **Lengths unchanged:** $(3/5)^2 + (4/5)^2 = 25/25 = \mathbf{1}$.
- **$90^\circ$ angle unchanged:** $(3/5)(-4/5) + (4/5)(3/5) = \mathbf{0}$.
- **Zero-cost inverse:** $R^T R = I \implies R^{-1} = R^T$! Simply mirror across the diagonal to rewind time cleanly!

---

## Slide 3: Complex Unitary Operators ($U^\dagger U = U U^\dagger = I$)

With complex amplitudes, transpose $(\cdot)^T$ upgrades to Hermitian adjoint $(\cdot)^\dagger$ (**transpose + flip $+i \leftrightarrow -i$**):

$$\langle\phi'\vert\psi'\rangle = (U\lvert\phi\rangle)^\dagger (U\lvert\psi\rangle) = \langle\phi\rvert U^\dagger U \lvert\psi\rangle = \langle\phi\vert\psi\rangle$$

- Setting $\lvert\phi\rangle = \lvert\psi\rangle$ locks probability sum at $100\%$: $\langle\psi'\vert\psi'\rangle = \langle\psi\vert\psi\rangle = 1$.
- Every column and row has unit norm; distinct columns stay strictly perpendicular.
- **Spectrum contrast:** Hermitian $\hat{A}$ has **real** eigenvalues ($\lambda \in \mathbb{R}$); Unitary $U$ has **unit-circle** eigenvalues ($\lambda = e^{i\theta}$, $\lvert\lambda\rvert = 1$).

---

## Slide 4: Worked Check — Lossless Gates ($H, S, T$) vs. Damping ($D$)

`<!-- FLOW_VISUAL: Unitary Preservation vs Non-Unitary Damping | Duration: 8s | Conceptual visualization contrasting a length-preserving unitary rotation on the unit probability circle against a non-unitary damping contraction spiraling inward toward lost amplitude -->`

- **Hadamard $H = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$:** $H^\dagger H = I$ (**Unitary ✓** AND Hermitian).
- **Phase Gate $S = \begin{bmatrix} 1 & 0 \\ 0 & i \end{bmatrix}$:** $S^\dagger S = \text{diag}(1, (-i)(i)) = I$ (**Unitary ✓**, NOT Hermitian!).
- **Viscous Contraction $D = \begin{bmatrix} 1 & 0 \\ 0 & 0.5 \end{bmatrix}$:** $D^\dagger D = \text{diag}(1, 0.25) \neq I$ (**NOT Unitary ✗**). Acting on $\lvert +\rangle$ shrinks squared length from $1.00 \to \mathbf{0.625}$!

---

## Slide 5: Euler's Clock Formula ($e^{i\theta} = \cos\theta + i\sin\theta$)

Any real angle $\theta$ maps an imaginary exponent onto the unit circle:

$$e^{i\theta} = \cos\theta + i\sin\theta, \qquad \lvert e^{i\theta}\rvert^2 = \cos^2\theta + \sin^2\theta = 1$$

- $\theta = 0 \implies +1$ (3 o'clock) &nbsp;|&nbsp; $\theta = \pi/2 \implies +i$ (12 o'clock)
- $\theta = \pi \implies -1$ (9 o'clock) &nbsp;|&nbsp; $\theta = -\pi/2 \implies -i$ (6 o'clock)
- **Why $e^{-i\theta\hat{G}}$ is ALWAYS unitary when $\hat{G} = \hat{G}^\dagger$:**  
  $(e^{-i\theta\hat{G}})^\dagger e^{-i\theta\hat{G}} = e^{+i\theta\hat{G}} e^{-i\theta\hat{G}} = e^0 = I$!

---

## Slide 6: Taylor-Series Proof — Pauli Axis Rotations

For any unit vector $\hat{\mathbf{n}}$ and $A = \hat{\mathbf{n}}\cdot\vec{\sigma}$, anti-commutation gives $A^2 = I$:
- Even powers collapse to $I$ ($1 - \theta^2/2! + \dots = \cos\theta$).
- Odd powers collapse to $A$ ($\theta - \theta^3/3! + \dots = \sin\theta$).

$$\boxed{e^{-i(\phi/2)(\hat{\mathbf{n}}\cdot\vec{\sigma})} = \cos\!\left(\frac{\phi}{2}\right) I - i\sin\!\left(\frac{\phi}{2}\right)(\hat{\mathbf{n}}\cdot\vec{\sigma})}$$

$$R_x(\phi) = \begin{bmatrix} \cos(\phi/2) & -i\sin(\phi/2) \\ -i\sin(\phi/2) & \cos(\phi/2) \end{bmatrix}, \qquad R_z(\phi) = \begin{bmatrix} e^{-i\phi/2} & 0 \\ 0 & e^{+i\phi/2} \end{bmatrix}$$

---

## Slide 7: Worked Example — Project 1 Rabi Beat $U(t) = R_x(\Omega t)$

Evolve $\lvert\psi(0)\rangle = \lvert 0\rangle$ under continuous Rabi drive $R_x(\Omega t)$:

$$\lvert\psi(t)\rangle = \cos\!\left(\frac{\Omega t}{2}\right)\lvert 0\rangle - i\sin\!\left(\frac{\Omega t}{2}\right)\lvert 1\rangle \implies P_1(t) = \sin^2\!\left(\frac{\Omega t}{2}\right)$$

- **$\Omega t = 0$:** $\lvert 0\rangle \implies P_1 = 0\%$
- **$\Omega t = \pi/2$:** $\frac{1}{\sqrt{2}}(\lvert 0\rangle - i\lvert 1\rangle) \implies P_1 = \mathbf{50\%}$
- **$\Omega t = \pi$:** $-i\lvert 1\rangle \implies P_1 = \mathbf{100\%}$ *(exact twin of Project 1 coupled-spring energy beat!)*
- **$\Omega t = 2\pi$:** $-\lvert 0\rangle \implies P_0 = 100\%$ *(spinor $-1$ sign!)*

---

## Slide 8: Sequential Gate Chain ($R_z(\pi/2)\,R_x(\pi/2)\,\lvert 0\rangle$)

Gates act **right-to-left** on ket $\lvert\psi\rangle$:
1. **Apply $R_x(\pi/2)$ first:** $\lvert\psi_1\rangle = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -i \end{bmatrix} = \lvert -i\rangle$ (points along $-Y$).
2. **Apply $R_z(\pi/2) = \text{diag}(e^{-i\pi/4}, e^{+i\pi/4})$ next:**
   $$\lvert\psi_2\rangle = \frac{1}{\sqrt{2}}\begin{bmatrix} e^{-i\pi/4} \\ -i e^{+i\pi/4} \end{bmatrix} = e^{-i\pi/4}\frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ (-i)(+i) \end{bmatrix} = e^{-i\pi/4}\lvert +\rangle$$
3. **Result:** Counterclockwise $+90^\circ$ twist around $Z$ swings $-Y$ cleanly onto **$+X$** ($\langle X\rangle = +1$)!

---

## Slide 9: Schrödinger Equation & Propagator Spectral Recipe

Undamped structural twin $\mathbf{M}\ddot{\mathbf{u}} + \mathbf{K}\mathbf{u} = \mathbf{0}$ maps to:

$$i\hbar \frac{d}{dt}\lvert\psi(t)\rangle = \hat{H}\lvert\psi(t)\rangle \implies \lvert\psi(t)\rangle = e^{-i\hat{H}t/\hbar}\lvert\psi(0)\rangle$$

- Factor $i$ turns Hermitian energy $\hat{H}$ ($\text{J}$) into unitary clock speed $\omega_n = E_n / \hbar$ ($\text{rad/s}$).
- **Exact 3-Step Spectral Solution:**
  1. Find eigenstates $\hat{H}\lvert E_n\rangle = E_n\lvert E_n\rangle$.
  2. Expand $\lvert\psi(0)\rangle = \sum_n c_n\lvert E_n\rangle$.
  3. Multiply each coefficient by $e^{-iE_n t/\hbar}$!

---

## Slide 10: Worked Example — Eigenstate ($\lvert 0\rangle$) vs. Superposition ($\lvert +\rangle$)

`<!-- FLOW_VISUAL: Schrodinger Phase Beating on Eigenstate vs Superposition | Duration: 9s | Conceptual visualization contrasting a stationary energy eigenstate spinning only a single global clock against a two-mode superposition accumulating relative phase e^{i*omega*t} to beat cleanly from |+> to |-> -->`

Under $\hat{H} = \frac{\hbar\omega}{2}Z \implies U(t) = \text{diag}(e^{-i\omega t/2},\; e^{+i\omega t/2})$:
- **Start in eigenstate $\lvert 0\rangle$:** $\lvert\psi(t)\rangle = e^{-i\omega t/2}\lvert 0\rangle$. Pure global phase $\implies P(0)=100\%, P(+)=50\%$ **frozen forever!**
- **Start in superposition $\lvert +\rangle$:** $\lvert\psi(t)\rangle = e^{-i\omega t/2}\frac{1}{\sqrt{2}}(\lvert 0\rangle + e^{+i\omega t}\lvert 1\rangle)$:
  $$P(+; t) = \cos^2\!\left(\frac{\omega t}{2}\right), \qquad P(-; t) = \sin^2\!\left(\frac{\omega t}{2}\right), \qquad \langle X(t)\rangle = \cos(\omega t)$$
  Observable beating arises **strictly** from energy difference $\Delta E/\hbar = \omega$!

---

## Slide 11: Pitfalls & Physics Integrity — Closed Gates vs. Damped NISQ Chips

| Common Trap | Reality Check |
| :--- | :--- |
| Assuming unitary implies Hermitian | $S = \text{diag}(1, i)$ is unitary ($S^\dagger S = I$) yet $S \neq S^\dagger$! |
| Missing $1/2$ in $R_x(\Omega t)$ | $\Omega t = \pi$ is a full $180^\circ$ bit flip ($P_1 = 100\%$); $2\pi$ flips sign $-\lvert 0\rangle$. |
| Closed vs. open hardware | Ideal gates are reversible ($U^{-1} = U^\dagger$); real NISQ chips experience $T_1/T_2$ damping like $\mathbf{C}\dot{\mathbf{u}}$! |

---

## Slide 12: Quick-Reference Formula Cheat Sheet

- **Unitary Condition:** $U^\dagger U = U U^\dagger = I \iff \langle\phi'\vert\psi'\rangle = \langle\phi\vert\psi\rangle$ ($\lvert\lambda\rvert = 1$)
- **Euler Axis Gate:** $e^{-i(\phi/2)(\hat{\mathbf{n}}\cdot\vec{\sigma})} = \cos(\phi/2)I - i\sin(\phi/2)(\hat{\mathbf{n}}\cdot\vec{\sigma})$
- **Rabi Drive:** $R_x(\Omega t)\lvert 0\rangle \implies P_1(t) = \sin^2(\Omega t/2)$
- **Schrödinger Propagator:** $\lvert\psi(t)\rangle = \sum_n c_n e^{-iE_n t/\hbar}\lvert E_n\rangle$, beat $\omega_{mn} = (E_m - E_n)/\hbar$
- **Next:** Test the interactive Unitary Clock vs. Viscous Damping `<canvas>` explorer in `web/lesson_03.html` and solve the 4 collapsible practice problems!
