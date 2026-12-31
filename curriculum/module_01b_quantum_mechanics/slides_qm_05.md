---
marp: true
theme: default
paginate: true
math: katex
---

# Module 2, Lesson 2.5: 3D Angular Momentum, Hydrogen & Pauli Exclusion
**MIT 8.04 / 8.05 · Shankar (Principles of QM) · Stanford EE 222 / EE 223**
*Spherical shells, atomic structure, and how Fermi pressure contributes to metal stiffness*

---

## Slide 1: Basic Algebra Warm-Up — Why Atoms & Metals Don't Collapse
- Classical EM predicts an orbiting electron radiates and crashes in $10^{-11}\,\text{s}$
- Uncertainty confinement ($\Delta p \sim \hbar/r$) balances Coulomb attraction at Bohr radius $a_0 = 0.529\,\text{Å}$
- Pauli antisymmetry prevents electrons stacking into $1s$, adding a large repulsive pressure that helps stabilize solids!

---

## Slide 2: Worked Example 1 — Vector Norm $\sqrt{\ell(\ell+1)}\hbar$ vs. Tilt
- $3d$ state ($\ell = 2, m = -1$): $|\vec{L}| = \sqrt{2(3)}\hbar = \sqrt{6}\hbar \approx \mathbf{2.4495\,\hbar}$
- Axial component $L_z = -\hbar \implies$ cone half-angle $\theta = \arccos(-1/\sqrt{6}) = \mathbf{114.09^\circ}$
- Even at $m = \ell$, $L_z < |\vec{L}|$: uncertainty forbids alignment along a single axis!

---

## Slide 3: 3D Orbital Angular Momentum Algebra
- $\hat{\vec{L}} = \hat{\vec{r}} \times \hat{\vec{p}} \implies [\hat{L}_i, \hat{L}_j] = i\hbar\epsilon_{ijk}\hat{L}_k$
- Total squared norm commutes with every component: $[\hat{L}^2, \hat{L}_z] = 0$
- Central-force CSCO: $\{\hat{H}, \hat{L}^2, \hat{L}_z\} \mapsto (n, \ell, m)$

---

## Slide 4: Spherical Harmonics & Pressure-Vessel Acoustic Modes
- Eigenfunctions $Y_\ell^m(\theta, \phi)$ solve $\hat{L}^2 Y_\ell^m = \hbar^2\ell(\ell+1)Y_\ell^m$
- $\ell=0$ monopole breathing sphere; $\ell=1$ $p$-dumbbells; $\ell=2$ quadrupole cloverleafs
- Identical spatial mode family to vibrating spherical aerospace shells!

---

## Slide 5: Hydrogen Radial Equation & Effective Potential
- Substitute $u(r) = rR(r)$: $V_{\text{eff}}(r) = -\frac{e^2}{4\pi\epsilon_0 r} + \frac{\hbar^2\ell(\ell+1)}{2\mu r^2}$
- Centrifugal barrier pushes $\ell > 0$ states away from the nucleus
- Bound energies: $E_n = -\mathbf{13.6057\,\text{eV}} / n^2$ with spatial degeneracy $n^2$ ($2n^2$ with spin)

---

## Slide 6: Radial Shell Probability $P_{n,\ell}(r) = r^2|R_{n\ell}(r)|^2$
- Spherical shell factor $r^2$ forces $P_{n,\ell}(0) = 0$ at origin!
- $1s$: peak at $r = a_0$, mean $\langle r\rangle = 1.5\,a_0$
- Radial node count $= n - \ell - 1$ ($2s$ has 1 node at $r = 2a_0$; $2p$ peaks at $4a_0$)

---

## Slide 7: Worked Example 2 — Hydrogen Balmer $H_\alpha$ Line
- Relaxation $n = 3 \to n = 2$: $E_3 = -1.5117\,\text{eV}$, $E_2 = -3.4014\,\text{eV}$
- Emitted photon energy $\Delta E = \mathbf{1.8897\,\text{eV}}$
- Wavelength $\lambda = hc/\Delta E = \mathbf{656.1\,\text{nm}}$ (exact crimson spectral line)

---

## Slide 8: Identical Particles — Bosons vs. Fermions
- Exchange symmetry $\hat{P}_{12}^2 = I \implies e^{i\chi} = +1$ (Bosons) or $-1$ (Fermions)
- 2-Fermion Slater Determinant: $\Psi_-(1,2) = \frac{1}{\sqrt{2}}[\chi_a(1)\chi_b(2) - \chi_b(1)\chi_a(2)]$
- Note: spin singlet ($\uparrow\downarrow - \downarrow\uparrow$) allows symmetric spatial sharing ($1s^2$)

---

## Slide 9: Worked Example 3 & 4 — Pauli Exclusion & $2.5\times$ Ground Floor
- Put two spin-aligned electrons in 1D box ($E_n = n^2 E_0$):
- Bosons sit in $1 + 1 = \mathbf{2 E_0}$; Fermions must occupy $1 + 2 \implies 1 + 4 = \mathbf{5 E_0}$ ($2.5\times$!)
- Heatmap diagonal $x_1 = x_2$ has $|\Psi_-(x,x)|^2 \equiv \mathbf{0}$ identically

---

## Slide 10: Mechanical Engineering Payoff — Fermi Pressure & Metal Stiffness
- Packing $N$ electrons climbs the Fermi sea: $P_F \propto \frac{\hbar^2}{m_e} n_e^{5/3}$ ($\sim 5.5\,\text{GPa}$ Na, $38\,\text{GPa}$ Cu, $135\,\text{GPa}$ Al)
- At equilibrium ($P = 0$), electron-ion attraction and bonding balance $P_F$
- Bulk modulus $B = V\,d^2 E_{\text{tot}}/dV^2$ (incl. $d$-bands in Fe/steel); free-electron $(5/3)P_F$ is an order-of-magnitude estimate only (Al $226$ vs. $76\,\text{GPa}$, Cu $64$ vs. $134\text{–}140\,\text{GPa}$)

---

## Slide 11: Interactive Hydrogen Shell & 2-Fermion Exclusion Lab
- Compare radial shells $1s, 2s, 2p, 3s, 3p, 3d$ + 2D joint probability $|\Psi(x_1, x_2)|^2$
- Verify exact zero coincidence along the Pauli diagonal in `web/lesson_qm_05.html`

---

## Slide 12: Pitfalls to Avoid
- $|\vec{L}| = \sqrt{\ell(\ell+1)}\hbar \neq \ell\hbar$
- Radial probability peaks at $a_0$, NOT at the nucleus $r=0$
- Pauli exclusion comes from antisymmetry, not electrostatic charge

---

## Slide 13: Summary, Quiz & Path to Lesson 2.6
- 3D CSCO $\{H, L^2, L_z\}$, Bohr shells, and fermion antisymmetry explain chemistry and help stabilize solid matter
- Next: Quiz 2.5, then **Lesson 2.6**: Perturbation Theory, Coherent States & Periodic Bloch Band Gaps!
