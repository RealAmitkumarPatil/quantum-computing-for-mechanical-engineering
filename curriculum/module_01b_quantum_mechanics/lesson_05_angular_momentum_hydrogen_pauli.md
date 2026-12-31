# Module 2, Lesson 5: 3D Orbital Angular Momentum, the Hydrogen Atom & Pauli Exclusion

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 2 — Quantum Mechanics Core (Experiments, Spin-1/2, Schrödinger, 3D Atoms & Solids)  
**Estimated Reading & Problem Time:** 75–90 minutes  
**University Alignment:** MIT 8.04 (Spring 2013, Lec. 19) & 8.05 (Adams / Zwiebach), Shankar (*Principles of Quantum Mechanics*, Ch. 12–13), Stanford EE 222/223 (Miller)  
**Paired Interactive Lab:** `web/lesson_qm_05.html` (`Hydrogen Orbital & 2-Fermion Pauli Exclusion Lab`)

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Derive the **3D angular momentum commutation algebra** $[\hat{L}_x, \hat{L}_y] = i\hbar \hat{L}_z$ ($\hat{L}_i \hat{L}_j - \hat{L}_j \hat{L}_i = i\hbar \epsilon_{ijk}\hat{L}_k$) and show how $[\hat{L}^2, \hat{L}_z] = 0$ permits exact simultaneous quantization $\hat{L}^2 = \hbar^2\ell(\ell+1)$ and $\hat{L}_z = \hbar m$ ($\lvert m\rvert \le \ell$).
2. Connect the **spherical harmonics** $Y_\ell^m(\theta, \phi)$ directly to spherical pressure-vessel and acoustic shell eigenmodes from structural vibrations, interpreting azimuthal nodes and spatial quantization cones.
3. Solve the **Hydrogen radial Schrödinger equation** conceptually via the effective centrifugal potential $V_{\text{eff}}(r) = -\frac{e^2}{4\pi\epsilon_0 r} + \frac{\hbar^2\ell(\ell+1)}{2\mu r^2}$, extract Bohr energies $E_n = -13.6057\,\text{eV}/n^2$ and radial probability shells $P_{n,\ell}(r) = r^2\lvert R_{n\ell}(r)\rvert^2$, and recover spectral Balmer lines ($\lambda = 656.1\,\text{nm}$).
4. Explain the **accidental $n^2$ spatial degeneracy** ($2n^2$ including spin) of the Coulomb potential and see why electron shell filling creates the periodic table of elements.
5. Contrast **identical bosons** (symmetric $\Psi(x_1, x_2) = +\Psi(x_2, x_1)$) against **identical fermions** (antisymmetric Slater determinant $\Psi(x_1, x_2) = -\Psi(x_2, x_1)$), proving the **Pauli Exclusion Principle** and explaining how Fermi degeneracy pressure supplies a major repulsive contribution to the bulk compressive stiffness of solid metals.

---

## 0. Basic Algebra Warm-Up: Chladni Plates, Spherical Bells & Why Atoms Don't Collapse

Strike a circular steel bell or vibrate a spherical acoustic shell. Instead of 1D sine harmonics $\sin(n\pi x / L)$, standing waves on a sphere organize into crisp integer patterns counted by two mode indices: total angular complexity $\ell \in \{0, 1, 2, \dots\}$ and North–South tilt count $m \in \{-\ell, \dots, +\ell\}$.

At the exact same time, remember a puzzle from classical electromagnetism: why doesn't a negatively charged electron spiral straight into a positively charged proton in $10^{-11}\,\text{s}$, and why doesn't a structural steel I-beam crush down into a microscopic marble under gravity?

Quantum mechanics solves both mysteries together using two exact integer rules:
1. **Confinement + Kinetic Curvature:** Pulling an electron tighter than the **Bohr radius** $a_0 \approx 0.529\,\text{Å}$ forces huge wavefunction curvature $\Delta p \sim \hbar / r$, raising kinetic energy $\propto 1/r^2$ faster than Coulomb attraction $\propto -1/r$ can pull it inward!
2. **Pauli Antisymmetry Floor:** When two identical electrons try to occupy the exact same state, their total antisymmetric wavefunction **vanishes identically**, forcing additional electrons outward into higher shells ($n = 1 \to 2 \to 3$) and generating a large outward **Fermi degeneracy pressure** that helps resist collapse alongside electrostatic bonding!

### 0.1 Worked Example 1: Vector Length $\sqrt{\ell(\ell+1)}\,\hbar$ vs. Projection $m\hbar$

Suppose a $3d$ orbital has orbital angular momentum quantum number $\ell = 2$ and axial projection $m = -1$. Compute its exact angular momentum vector magnitude, $z$-component, and tilt cone angle relative to $+z$:

1. **Vector Magnitude (NOT $\ell\hbar$!):**
   $$\lvert\vec{L}\rvert = \sqrt{\ell(\ell + 1)}\,\hbar = \sqrt{2(2 + 1)}\,\hbar = \sqrt{6}\,\hbar \approx \mathbf{2.4495\,\hbar}$$
2. **Axial Component ($z$-projection):**
   $$L_z = m\hbar = \mathbf{-1\,\hbar}$$
3. **Cone Half-Angle from $+z$:**
   $$\cos\theta = \frac{L_z}{\lvert\vec{L}\rvert} = \frac{-1}{\sqrt{6}} \approx -0.4082 \implies \theta = \arccos(-0.4082) \approx \mathbf{114.09^\circ}$$

Notice something subtle and essential (**MIT 8.05** highlights this repeatedly): even in the maximally stretched state $m = \ell = 2$, $L_z = 2\hbar < \sqrt{6}\hbar \approx 2.4495\hbar$! The angular momentum vector **can never point strictly along the $z$-axis** (unless $\ell = 0$), because pointing cleanly along $+z$ would fix $L_x = 0$ and $L_y = 0$ simultaneously—violating the non-zero commutator $[\hat{L}_x, \hat{L}_y] = i\hbar\hat{L}_z$!

---

## 1. 3D Separation of Variables & Orbital Angular Momentum Algebra

In Lesson 2.3 we studied 1D boxes $\hat{H} = -\frac{\hbar^2}{2m}\partial_x^2 + V(x)$. Now step into **real 3D space** $\vec{r} = (x, y, z)$ with a **central potential** $V(r)$ depending only on radial distance $r = \sqrt{x^2 + y^2 + z^2}$ (Coulomb force, isotropic 3D spring, or nuclear shell):

$$-\frac{\hbar^2}{2\mu}\nabla^2 \psi(r, \theta, \phi) + V(r)\psi(r, \theta, \phi) = E\psi(r, \theta, \phi)$$

where $\mu = \frac{m_e m_p}{m_e + m_p} \approx 0.9995\, m_e$ is the reduced mass (just like a two-body dumbbell in orbital mechanics!).

### 1.1 Exact Angular Momentum Commutators & Ladder Algebra

Define the quantum orbital angular momentum vector $\hat{\vec{L}} = \hat{\vec{r}} \times \hat{\vec{p}}$, so in Cartesian components:

$$\hat{L}_x = \hat{y}\hat{p}_z - \hat{z}\hat{p}_y, \qquad \hat{L}_y = \hat{z}\hat{p}_x - \hat{x}\hat{p}_z, \qquad \hat{L}_z = \hat{x}\hat{p}_y - \hat{y}\hat{p}_x$$

Expand $[\hat{L}_x, \hat{L}_y]$ directly using Lesson 2.3's canonical relation $[\hat{x}_a, \hat{p}_b] = i\hbar\delta_{ab}$ (where the Kronecker delta $\delta_{ab} = 1$ if $a=b$ and $0$ otherwise, so cross terms on distinct axes commute!):

$$[\hat{L}_x, \hat{L}_y] = [\hat{y}\hat{p}_z - \hat{z}\hat{p}_y,\, \hat{z}\hat{p}_x - \hat{x}\hat{p}_z] = \hat{y}\hat{p}_x[\hat{p}_z, \hat{z}] + \hat{x}\hat{p}_y[\hat{z}, \hat{p}_z] = i\hbar(\hat{x}\hat{p}_y - \hat{y}\hat{p}_x) = i\hbar \hat{L}_z$$

In compact Levi-Civita tensor notation ($\epsilon_{ijk} = +1$ for cyclic $(x,y,z)$, $-1$ for anticyclic, $0$ for repeated indices), familiar from continuum vorticity and rigid-body cross products:

$$[\hat{L}_i, \hat{L}_j] = i\hbar \sum_k \epsilon_{ijk}\hat{L}_k, \qquad [\hat{L}^2, \hat{L}_x] = [\hat{L}^2, \hat{L}_y] = [\hat{L}^2, \hat{L}_z] = 0$$

Look closely at that pair of facts!
1. Individual components $\hat{L}_x, \hat{L}_y, \hat{L}_z$ **do not commute with one another**—matching the finite non-commutativity of 3D rigid-body rotations we met in Lesson 1.2.
2. However, the total squared length $\hat{L}^2 = \hat{L}_x^2 + \hat{L}_y^2 + \hat{L}_z^2$ **commutes with every axis** ($\hat{L}_z$) AND with any spherically symmetric Hamiltonian ($\hat{H}$). Thus $\{\hat{H}, \hat{L}^2, \hat{L}_z\}$ forms our 3D **CSCO** from Lesson 1.5!

In spherical coordinates $(r, \theta, \phi)$, $\hat{L}^2$ decouples cleanly from radius $r$:

$$\nabla^2 = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial}{\partial r}\right) - \frac{\hat{L}^2}{\hbar^2 r^2}, \qquad \hat{L}_z = -i\hbar\frac{\partial}{\partial\phi}$$

Trying a separated ansatz $\psi(r, \theta, \phi) = R_{n\ell}(r)\, Y_\ell^m(\theta, \phi)$ turns the angular PDE into the **spherical harmonic eigenproblem**:

$$\hat{L}^2 Y_\ell^m(\theta, \phi) = \hbar^2 \ell(\ell+1)\, Y_\ell^m(\theta, \phi), \qquad \hat{L}_z Y_\ell^m(\theta, \phi) = \hbar m\, Y_\ell^m(\theta, \phi)$$

where single-valued continuity $e^{im(\phi + 2\pi)} = e^{im\phi}$ forces $m$ to be an **integer** ($m \in \{-\ell, -\ell+1, \dots, +\ell\}$) and $\ell \in \{0, 1, 2, \dots\}$ ($s, p, d, f, \dots$).

### 1.2 Mechanical Engineering Bridge: Spherical Acoustic Shells & Modal Shapes

Every spherical harmonic $Y_\ell^m(\theta, \phi)$ is identical to the natural vibration modes of a thin spherical pressure vessel or acoustic globe:
- **$\ell = 0$ ($s$-orbital):** Isotropic monopole breathing mode $Y_0^0 = \frac{1}{\sqrt{4\pi}}$ (uniform in every direction).
- **$\ell = 1$ ($p$-orbitals):** Dumbbell dipole modes $Y_1^0 \propto \cos\theta$ (polar lobe along $z$) and $Y_1^{\pm 1} \propto \sin\theta e^{\pm i\phi}$ (equatorial donut/torus modes).
- **$\ell = 2$ ($d$-orbitals):** Quadrupole cloverleaf bending shapes $Y_2^0 \propto (3\cos^2\theta - 1)$, matching classic cylindrical/spherical buckling lobes.

---

## 2. The Hydrogen Atom: Radial Equation, Bohr Radius & Balmer Spectrum

Plug $\hat{L}^2 \to \hbar^2\ell(\ell+1)$ and substitute $u(r) = r R(r)$ (using the radial product-rule identity $\frac{1}{r^2}\frac{d}{dr}\!\left(r^2 \frac{dR}{dr}\right) = \frac{1}{r}\frac{d^2(rR)}{dr^2} = \frac{u''}{r}$) into the radial Schrödinger equation for the Coulomb potential $V(r) = -\frac{e^2}{4\pi\epsilon_0 r}$:

$$-\frac{\hbar^2}{2\mu}\frac{d^2 u}{dr^2} + V_{\text{eff}}(r)\, u(r) = E\, u(r), \qquad V_{\text{eff}}(r) = -\frac{e^2}{4\pi\epsilon_0 r} + \frac{\hbar^2 \ell(\ell+1)}{2\mu r^2}$$

Notice how clean the substitution $u(r) = r R(r)$ makes the math (Shankar's *Principles of Quantum Mechanics*, Ch. 13, emphasizes this): the 3D radial problem reduces to a **1D Schrödinger equation on $r \in [0, \infty)$** with boundary condition $u(0) = 0$ and an effective **centrifugal barrier** $\frac{\hbar^2\ell(\ell+1)}{2\mu r^2}$ that repels high-angular-momentum electrons away from the proton!

Solving normalizable series solutions that decay at $r \to \infty$ (yielding Associated Laguerre polynomials) forces the **principal quantum number** $n \in \{1, 2, 3, \dots\}$ with $\ell \in \{0, 1, \dots, n-1\}$ and quantizes energy cleanly via $E_{\text{Ry}} = \frac{\hbar^2}{2\mu a_0^2}$:

$$E_n = -\frac{E_{\text{Ry}}}{n^2} = -\frac{13.6057\,\text{eV}}{n^2}, \qquad a_0 = \frac{4\pi\epsilon_0 \hbar^2}{\mu e^2} \approx 0.529177\,\text{Å}$$

Look at **why degeneracy is $n^2$ (and $2n^2$ with spin)**: for any fixed principal shell $n$, all allowed $\ell = 0, 1, \dots, n-1$ share the exact same energy $E_n$, and each $\ell$ holds $2\ell + 1$ azimuthal states $m$:

$$\sum_{\ell=0}^{n-1} (2\ell + 1) = 1 + 3 + 5 + \dots + (2n-1) = \mathbf{n^2} \xrightarrow{\times 2\text{ spin } (\uparrow,\downarrow)} \mathbf{2n^2}$$

Check the first three chemical shells right away: $n=1 \implies 2(1)^2 = 2$ (H, He); $n=2 \implies 2(2)^2 = 8$ (Li through Ne); $n=3 \implies 2(3)^2 = 18$ orbital/spin slots!

### 2.1 Exact Radial Shells $P_{n,\ell}(r)$ & Worked Example 2 (Balmer $H_\alpha$)

Be careful with volume integration in spherical coordinates! Because the differential spherical shell volume is $dV = r^2\sin\theta\,dr\,d\theta\,d\phi$ and every spherical harmonic is already normalized ($\int \lvert Y_\ell^m\rvert^2 \sin\theta\,d\theta\,d\phi = 1$—for instance $\lvert Y_0^0\rvert^2 = \frac{1}{4\pi}$ cancels the $4\pi$ sphere factor!), the probability of finding the electron inside a thin spherical shell $[r, r + dr]$ integrated over all angles is:

$$P_{n,\ell}(r)\,dr = r^2 \lvert R_{n\ell}(r)\rvert^2\, dr, \qquad \int_0^\infty P_{n,\ell}(r)\,dr = 1$$

Check the lowest exact radial wavefunctions in dimensionless radius $\rho = r / a_0$:
- **$1s$ ($n=1, \ell=0$):** $R_{10}(r) = 2 a_0^{-3/2} e^{-r/a_0}$, giving $P_{10}(\rho) = 4\rho^2 e^{-2\rho}$. Differentiating $\rho^2 e^{-2\rho}$ gives peak at $\rho = 1$ ($r_{\text{mp}} = a_0$), while the skewness of the exponential tail puts the mean radius slightly farther out at $\langle r\rangle_{1s} = \frac{3}{2}a_0 = 0.7938\,\text{Å}$!
- **$2s$ ($n=2, \ell=0$):** $R_{20}(r) = \frac{1}{\sqrt{8}a_0^{3/2}}(2 - \rho)e^{-\rho/2}$ has **one radial node** at $\rho = 2$ ($r = 2a_0$). In general, radial node count $= n - \ell - 1$.
- **$2p$ ($n=2, \ell=1$):** $R_{21}(r) = \frac{1}{\sqrt{24}a_0^{3/2}}\rho\, e^{-\rho/2}$ vanishes at $r=0$ due to centrifugal repulsion and peaks cleanly at $\rho = 4$ ($r_{\text{mp}} = 4a_0 = n^2 a_0$ for circular $\ell = n - 1$ states!).

**Worked Example 2 (Balmer $H_\alpha$ Crimson Line):** An electron drops from $n=3$ to $n=2$ in Hydrogen. Compute the emitted photon energy and wavelength:
- $E_3 = -13.6057 / 9 = \mathbf{-1.5117\,\text{eV}}$
- $E_2 = -13.6057 / 4 = \mathbf{-3.4014\,\text{eV}}$
- Photon energy: $\Delta E = E_3 - E_2 = -1.5117 - (-3.4014) = \mathbf{1.8897\,\text{eV}}$
- Wavelength ($\lambda = hc / \Delta E$ using 5-sig-fig $hc = 1239.84\,\text{eV}\cdot\text{nm}$, refining Lesson 2.1's rounded $1240$):
  $$\lambda = \frac{1239.84\,\text{eV}\cdot\text{nm}}{1.8897\,\text{eV}} \approx \mathbf{656.1\,\text{nm}}$$

That exact visible crimson spectral line ($656\,\text{nm}$) is observed across stars, laboratory hydrogen discharge tubes, and astrophysical nebulae worldwide!

---

## 3. Identical Particles, Symmetrization & the Pauli Exclusion Principle

Now leave single-particle atoms and consider **two or more identical particles**—say, two electrons inside a beam of structural steel or inside a double quantum dot qubit.

Classically, if we paint electron A red and electron B blue, exchanging their labels changes the microstate even if nothing visible changes. In quantum mechanics, **identical particles have zero hidden identity tags**: exchanging particle 1 and particle 2 can at most multiply the state by a global unit-modulus phase $e^{i\chi}$:

$$\hat{P}_{12}\Psi(\vec{r}_1, s_1; \vec{r}_2, s_2) = \Psi(\vec{r}_2, s_2; \vec{r}_1, s_1) = e^{i\chi}\Psi(\vec{r}_1, s_1; \vec{r}_2, s_2)$$

Applying exchange **twice** returns every coordinate to its starting slot ($\hat{P}_{12}^2 = I$), forcing $(e^{i\chi})^2 = +1$, so **in 3D nature splits strictly into two particle classes**:
1. **Bosons (Integer Spin $0, 1, 2, \dots$ — photons, phonons, Cooper pairs, ${}^4\text{He}$):** Symmetric under exchange ($+1$). Multiple bosons **prefer** bunching into the exact same ground state (lasers, Bose–Einstein condensates, superconductors).
2. **Fermions (Half-Integer Spin $\frac{1}{2}, \frac{3}{2}, \dots$ — electrons, protons, neutrons):** **Antisymmetric** under exchange ($-1$). Construct the exact 2-fermion **Slater determinant** out of orthogonal spin-orbitals $\chi_a$ and $\chi_b$:

$$\Psi_-(1, 2) = \frac{1}{\sqrt{2}}\big[\chi_a(1)\chi_b(2) - \chi_b(1)\chi_a(2)\big] = \frac{1}{\sqrt{2}}\det\begin{bmatrix} \chi_a(1) & \chi_b(1) \\ \chi_a(2) & \chi_b(2) \end{bmatrix}$$

### 3.1 Worked Examples 3 & 4: The Pauli Floor ($2.5\times$) and Metal Stiffness

Look at what happens immediately if you try to put **two identical spin-aligned fermions** into the **exact same single-particle state** ($\chi_a = \chi_b$) or at the **exact same point** ($x_1 = x_2$ with identical spin):

$$\Psi_-(1, 2) = \frac{1}{\sqrt{2}}\big[\chi_a(1)\chi_a(2) - \chi_a(1)\chi_a(2)\big] \equiv \mathbf{0}$$

The state vanishes identically—not *"unlikely,"* strictly **impossible** (**Pauli Exclusion Principle**)!

Let us calculate a concrete numerical comparison (**Worked Example 4**): pack two spin-up electrons ($\uparrow, \uparrow$, symmetric spin $\implies$ antisymmetric spatial wavefunction!) into a 1D metallic nanowire / infinite box of length $L$ with single-particle levels $E_n = n^2 E_0$:
- **If they were Bosons (symmetric spatial state):** Both occupy $n = 1$, giving total ground energy:
  $$E_{\text{bosons}} = E_1 + E_1 = 1 E_0 + 1 E_0 = \mathbf{2 E_0}$$
- **Because they are spin-aligned Fermions (antisymmetric spatial state $\frac{1}{\sqrt{2}}(\phi_1(x_1)\phi_2(x_2) - \phi_2(x_1)\phi_1(x_2))$):** The second electron is blocked from $n = 1$ and forced up to $n = 2$, raising total energy to:
  $$E_{\text{fermions}} = E_1 + E_2 = 1 E_0 + 4 E_0 = \mathbf{5 E_0}$$

Just for 2 particles, Pauli exclusion **raises the minimum energy floor by $5 / 2 = \mathbf{2.5\times}$**! Now scale that exclusion staircase to $N$ conduction electrons in volume $V$ (number density $n_e = N/V$): pushing electrons up the **Fermi sea** gives free-electron kinetic energy density $U_{\text{kin}}/V \propto n_e^{5/3}$, a large repulsive kinetic pressure $P_F \propto n_e^{5/3} \propto V^{-5/3}$, and a free-electron bulk-modulus scale $B_{\text{FEG}} = -V\frac{\partial P_F}{\partial V} = \frac{5}{3}P_F$:

$$P_F = -\frac{\partial E_{\text{kin}}}{\partial V} = \frac{(3\pi^2)^{2/3}\hbar^2}{5 m_e}\, n_e^{5/3}, \qquad B_{\text{FEG}} = -V\frac{\partial P_F}{\partial V} = \frac{5}{3}P_F \sim 10^{10}\text{–}10^{11}\,\text{Pa}$$

Stop and keep the physics exact: **Pauli exclusion contributes a large repulsive kinetic pressure (roughly $5\text{–}140\,\text{GPa}$ across simple metals: $\sim 5.5\,\text{GPa}$ in Na, $\sim 38\,\text{GPa}$ in Cu, $\sim 135\,\text{GPa}$ in Al), balanced at equilibrium ($P = 0$) by electron-ion attraction and other bonding terms.** The measured bulk modulus $B = V\,\frac{d^2 E_{\text{tot}}}{dV^2}$ is therefore the curvature of the *total* energy—including exchange-correlation, ion-ion, and (in Fe/steel) $d$-band bonding—so free-electron $B_{\text{FEG}} = \frac{5}{3}P_F$ serves as an order-of-magnitude estimate only (missing measured values in both directions: Na $\sim 9.2$ vs. $6.3\,\text{GPa}$, Cu $\sim 64$ vs. $134\text{–}140\,\text{GPa}$, Al $\sim 226$ vs. $76\,\text{GPa}$). Still, without antisymmetric fermions, electrons would sink into $1s$ shells and ordinary solid matter could not sustain its observed density and stiffness.

> **Important Note on Spin-Singlet vs. Spin-Triplet:** Two electrons CAN share the same spatial orbital (for example, both in $n=1$ of Helium or a chemical covalent bond) **only** if their spin part is the antisymmetric **spin singlet** $\lvert S\rangle = \frac{1}{\sqrt{2}}(\lvert\uparrow\downarrow\rangle - \lvert\downarrow\uparrow\rangle)$, leaving their spatial wavefunction symmetric under exchange!

---

## 4. Chapter Cheat Sheet & Common Pitfalls

| Concept | Core Formula | Mechanical Engineering Meaning |
| :--- | :--- | :--- |
| **Angular Algebra** | $[\hat{L}_i, \hat{L}_j] = i\hbar\epsilon_{ijk}\hat{L}_k$, $[\hat{L}^2, \hat{L}_z] = 0$ | Non-commuting 3D axes; total norm + $z$-tilt commute |
| **Eigenvalues** | $\lvert\vec{L}\rvert = \sqrt{\ell(\ell+1)}\,\hbar$, $L_z = m\hbar$ | Spherical acoustic/pressure-vessel mode numbers $(\ell, m)$ |
| **Hydrogen Spectrum** | $E_n = -13.6057\,\text{eV}/n^2$, $a_0 = 0.529\,\text{Å}$ | Quantized shells with $n^2$ spatial ($2n^2$ spin) degeneracy |
| **Radial Shell Odds** | $P_{n,\ell}(r) = r^2\lvert R_{n\ell}(r)\rvert^2$ | Spherical shell probability weight (radial nodes $= n-\ell-1$) |
| **Pauli Antisymmetry** | $\Psi_-(1,2) = -\Psi_-(2,1) \implies \Psi_-(x,x)=0$ | Forces Fermi energy staircase; repulsive term in metal stiffness |

| Common Misconception | Reality Check |
| :--- | :--- |
| *"For $m = \ell$, the angular momentum vector points straight along $+z$."* | No! $\lvert\vec{L}\rvert = \sqrt{\ell(\ell+1)}\hbar > \ell\hbar = L_z$ for all $\ell \ge 1$; zero-point uncertainty keeps $L_x, L_y$ nonzero. |
| *"The $1s$ electron most likely sits at the proton ($r=0$) because $\lvert R_{10}(r)\rvert^2$ peaks at $r=0$."* | Volume element $4\pi r^2 dr$ vanishes at $r=0$! Radial shell probability $P_{10}(r) = r^2\lvert R_{10}\rvert^2$ vanishes at $r=0$ and peaks at $r = a_0$. |
| *"Pauli exclusion is an electromagnetic Coulomb repulsion force between electrons."* | False! Even completely uncharged non-interacting fermions obey $\Psi(1,2)=-\Psi(2,1)$ and stay excluded purely by exchange symmetry. |
| *"Two electrons can never occupy the same spatial orbital."* | They can share the same spatial orbital (like $1s^2$ in Helium) provided their spins form an antisymmetric spin singlet ($\uparrow\downarrow - \downarrow\uparrow$). |

---

## 5. Self-Check Practice Problems

**Problem 1 (3D Angular Cone):** An electron sits in a $4f$ orbital ($\ell = 3$) with $m = +2$. Calculate $\lvert\vec{L}\rvert / \hbar$, $L_z / \hbar$, and the polar cone half-angle $\theta$ from $+z$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. With $\ell = 3$, $\lvert\vec{L}\rvert = \sqrt{3(3+1)}\,\hbar = \sqrt{12}\,\hbar \approx \mathbf{3.4641\,\hbar}$.
2. With $m = +2$, $L_z = \mathbf{+2\,\hbar}$, giving $\cos\theta = 2 / \sqrt{12} = 1/\sqrt{3} \approx 0.5774 \implies \theta = \arccos(1/\sqrt{3}) \approx \mathbf{54.74^\circ}$.

</details>

**Problem 2 (Hydrogen Lyman Series):** Compute the energy (eV) and ultraviolet photon wavelength (nm) emitted when an electron relaxes from $n = 2$ down to the ground state $n = 1$ (Lyman-alpha).

<details>
<summary>Show Step-by-Step Solution</summary>

1. $E_2 = -13.6057 / 4 = -3.4014\,\text{eV}$ and $E_1 = -13.6057\,\text{eV}$.
2. Transition energy $\Delta E = E_2 - E_1 = \mathbf{10.2043\,\text{eV}}$. Using $hc = 1239.84\,\text{eV}\cdot\text{nm}$, $\lambda = 1239.84 / 10.2043 \approx \mathbf{121.5\,\text{nm}}$ (vacuum ultraviolet).

</details>

**Problem 3 (Shell Counting & Radial Nodes):** How many total quantum states (including electron spin) exist in the Hydrogen $n = 3$ energy level, and how many radial nodes does a $3s$ ($n=3, \ell=0$) wavefunction have versus a $3d$ ($n=3, \ell=2$) wavefunction?

<details>
<summary>Show Step-by-Step Solution</summary>

1. Total $n=3$ spatial states $= n^2 = 3^2 = 9$ ($1$ from $3s$, $3$ from $3p$, $5$ from $3d$). Multiplying by $2$ spin orientations ($\uparrow, \downarrow$) gives $2n^2 = \mathbf{18}$ states.
2. Using radial nodes $= n - \ell - 1$: $3s$ has $3 - 0 - 1 = \mathbf{2}$ radial nodes, whereas $3d$ has $3 - 2 - 1 = \mathbf{0}$ radial nodes.

</details>

**Problem 4 (Fermions vs. Bosons in a 1D Box):** Three identical spin-polarized fermions occupy a 1D infinite well with single-particle levels $E_n = n^2 E_0$. Compare the minimum total ground energy against three identical spinless bosons in the exact same well.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Three Bosons:** All three stack into $n=1$, yielding $E_{\text{bosons}} = 1^2 + 1^2 + 1^2 = \mathbf{3 E_0}$.
2. **Three Spin-Aligned Fermions:** Pauli exclusion forces them into $n=1, 2, 3$, yielding $E_{\text{fermions}} = 1^2 + 2^2 + 3^2 = 1 + 4 + 9 = \mathbf{14 E_0}$ ($4.67\times$ higher!). Notice $E_{\text{fermions}} \propto N^3$ in 1D ($N^{5/3}$ density scaling in 3D), supplying a major repulsive contribution to solid bulk stiffness.

</details>
