---
marp: true
theme: default
paginate: true
math: katex
---

# Module 1, Lesson 1.5: Heisenberg Picture, Conservation Laws, CSCO & POVMs
**MIT 8.05 · MIT 8.370 · Caltech Ph 219 Bridge**
*Eulerian/Lagrangian frames, Noether symmetries, degeneracy breaking, and overcomplete sensors*

---

## Slide 1: Basic Algebra Warm-Up — Fixed Lab vs. Spinning Flywheel Frame
- Keep sensor fixed ($\vec{z}$), spin flywheel blade $\vec{v}(t)$ $\leftrightarrow$ **Schrödinger Picture**
- Freeze initial blade ($\vec{v}_0$), counter-rotate sensor $\vec{n}_H(t)$ $\leftrightarrow$ **Heisenberg Picture**
- Dot product at $\omega t = 60^\circ$: $\vec{z}^T\vec{v} = \vec{n}_H^T\vec{v}_0 = \mathbf{0.500}$ identically!

---

## Slide 2: Frame Transformation Law ($U^\dagger(t)\hat{A}_S U(t)$)
- State in Schrödinger frame: $|\psi_S(t)\rangle = U(t)|\psi(0)\rangle$
- Operator in Heisenberg frame: $\hat{A}_H(t) = U^\dagger(t)\hat{A}_S U(t)$, static $|\psi_H\rangle = |\psi(0)\rangle$
- Unitary equivalence: $\langle\psi_S(t)|\hat{A}_S|\psi_S(t)\rangle \equiv \langle\psi(0)|\hat{A}_H(t)|\psi(0)\rangle$

---

## Slide 3: Worked Example 1 — Rotating Pauli $\hat{Z}_H(t)$
- Drive Hamiltonian $\hat{H} = \frac{\hbar\omega}{2}X \implies U(t) = \cos(\omega t/2)I - i\sin(\omega t/2)X$
- Heisenberg observable: $\hat{Z}_H(t) = \cos(\omega t)Z + \sin(\omega t)Y$
- At $\omega t = \pi/3$: $\langle 0|\hat{Z}_H|0\rangle = 0.500$ matching $\langle\psi_S|Z|\psi_S\rangle = 0.75 - 0.25 = 0.500$

---

## Slide 4: Heisenberg Equation of Motion
- Product rule derivative of $U^\dagger \hat{A}_S U$:
  $$\frac{d}{dt}\hat{A}_H(t) = \frac{i}{\hbar}[\hat{H}_H, \hat{A}_H] + \left(\frac{\partial\hat{A}_S}{\partial t}\right)_H$$
- Classical commutator bracket $\leftrightarrow$ Poisson bracket $\{A, H\}$

---

## Slide 5: Ehrenfest's Theorem & Newton's Second Law
- Using $[\hat{x}, \hat{p}] = i\hbar$: $\frac{d\langle\hat{x}\rangle}{dt} = \frac{\langle\hat{p}\rangle}{m}$ and $\frac{d\langle\hat{p}\rangle}{dt} = \left\langle-\frac{\partial V}{\partial x}\right\rangle$
- Exact Newton trajectory for linear/quadratic springs ($V = \frac{1}{2}kx^2$); watch nonlinear averages!

---

## Slide 6: Conservation Laws ($[\hat{A}, \hat{H}] = 0$)
- Time-independent $\hat{A}$ commuting with $\hat{H}$ gives $\frac{d}{dt}\hat{A}_H = 0$
- Preserves **all probability distributions** $P(a_m)$ and moments $\langle\hat{A}^k\rangle$, not just the mean
- ME bridge: Noether symmetry invariants (energy, angular momentum)

---

## Slide 7: Worked Example 2 — Conserved vs. Precessing Axis
- Field along $z$: $\hat{H} = \frac{\hbar\omega}{2}Z$
- $[Z, Z] = 0 \implies \langle Z\rangle(t)$ strictly constant
- $[Z, X] = 2iY \neq 0 \implies \frac{d}{dt}\hat{X}_H = -\omega Y_H$ (precessing gyro)

---

## Slide 8: Degenerate Modes & Complete Set of Commuting Observables (CSCO)
- Symmetric stiffness $\mathbf{K} = \text{diag}(5, 5, 1)$ leaves a 2D degenerate subspace
- Add commuting $\hat{B} = \text{diag}(+1, -1, +1)$ with $[\hat{K}, \hat{B}] = 0$
- Neither $\hat{K}$ nor $\hat{B}$ alone is non-degenerate; unique tuples $(5,+1), (5,-1), (1,+1)$ label every mode

---

## Slide 9: Generalized Measurements — POVMs ($E_m \ge 0, \sum E_m = I$)
- Standard projectors limit a qubit detector to 2 orthogonal axes
- Positive Operator-Valued Measures (POVMs) allow $M > d$ non-orthogonal outcomes
- ME bridge: symmetric $120^\circ$ delta strain-gauge rosette resolving 2D plane strain

---

## Slide 10: Worked Example 3 & 4 — Symmetric Trine POVM & IDP
- Three $120^\circ$ operators $E_m = \frac{2}{3}|\phi_m\rangle\langle\phi_m|$ satisfy $E_0 + E_1 + E_2 = I$
- Input $|0\rangle \implies P = (2/3,\, 1/6,\, 1/6)$ summing to $1.000$
- IDP unambiguous discrimination of $|0\rangle$ vs. $|+\rangle$: $100\%$ confident $29.29\%$ of the time!

---

## Slide 11: Naimark's Dilation Theorem & Multi-Time Spectroscopy
- Any $M$-outcome POVM is built physically via unitary coupling $U_{SA}$ to an ancilla + projective readout
- Heisenberg $\hat{A}_H(t_2)\hat{B}_H(t_1)$ computes multi-time structural correlations directly

---

## Slide 12: Pitfalls & Interactive Frame Simulator
- Schrödinger and Heisenberg pictures are **exact** unitary equivalents (not classical approximations)
- Check `web/lesson_01e.html` Interactive Frame + Trine POVM Simulator

---

## Slide 13: Summary, Quiz & Path to Module 2 (Quantum Mechanics Core)
- Heisenberg motion, Noether conservation $[A,H]=0$, CSCOs, and POVMs complete Module 1
- Next: Quiz 1.5, then Module 2's experiments (`Double-Slit`, `Stern–Gerlach`, `Schrödinger`, `Hydrogen`, `Bloch Bands`)!
