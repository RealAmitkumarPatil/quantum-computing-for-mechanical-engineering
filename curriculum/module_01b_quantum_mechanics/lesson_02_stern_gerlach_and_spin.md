# Module 2, Lesson 2: The Stern–Gerlach Experiment, Spin-1/2 & Larmor Precession

> **Pedagogy Anchor:** Built on **Leonard Susskind's** *The Theoretical Minimum: Quantum Mechanics (Stanford Lectures 1–3)* Stern–Gerlach matrix formulation and **Allan Adams's** *MIT 8.04 (Lecture 1)* "Color/Hardness" sequential analyzer + coherent recombination paradox—rigorously anchored to rigid-body gyroscopes, optical polariscopes, and nuclear magnetic resonance (MRI/ESR) hardware.

---

## 0. Warm-Up: Classical Magnetic Dipoles & The 1922 Stern–Gerlach Deflection Experiment

Why did physicists suspect in 1922 that angular momentum at the atomic scale might differ radically from a spinning rotor shaft? Imagine a classical electrically charged sphere spinning at angular velocity $\boldsymbol{\omega}$ like a miniature flywheel carrying magnetic dipole moment $\boldsymbol{\mu}$. Place that classical spinning dipole inside:
1. A **uniform** magnetic field $\mathbf{B} = B_0 \hat{\mathbf{z}}$ ($\frac{\partial B_z}{\partial z} = 0$): potential energy $U = -\boldsymbol{\mu}\cdot\mathbf{B}$ is uniform everywhere in space, so net translational force $\mathbf{F} = -\nabla U = \mathbf{0}$. The dipole experiences **pure torque** $\boldsymbol{\tau} = \boldsymbol{\mu}\times\mathbf{B}$, causing a fast gyroscope to precess horizontally—not deflect up or down!
2. An **inhomogeneous** magnetic field (say a razor-sharp knife-edge North pole facing a flat grooved South pole, creating strong vertical field gradient $\frac{\partial B_z}{\partial z} \neq 0$): now the North tip of the tiny dipole feels a slightly stronger vertical force than the South tip, generating a net vertical force proportional to the vertical alignment $\mu_z = \mu\cos\theta$:

$$F_z = -\frac{\partial (-\boldsymbol{\mu}\cdot\mathbf{B})}{\partial z} = \mu_z \frac{\partial B_z}{\partial z} = \mu \cos\theta \frac{\partial B_z}{\partial z}$$

Consider a thermal furnace beam of **neutral silver atoms ($Z = 47$)** shooting along $+Y$ at speed $v$ across a magnet pole face of length $L$:
- Why silver? Each neutral silver atom has $46$ paired inner-shell electrons whose spins and orbital currents cancel cleanly to zero, leaving **one lone valence $5s$ electron** ($l = 0$, spherical $s$-orbital with zero orbital angular momentum!) plus a negligible nuclear moment (set by the nuclear magneton $\mu_N = \mu_B/1836$, smaller still for silver). Thus, the atom's entire magnetic dipole comes from **one electron's intrinsic spin magnetic moment**, magnitude $\mu_B = \frac{e\hbar}{2 m_e} = 9.274 \times 10^{-24}\text{ J/T}$ (the **Bohr magneton**!).
- **Classical Prediction:** Atoms boiling out of a $1356\text{ K}$ ($\approx 1083\,^\circ\text{C}$, above silver's $962\,^\circ\text{C}$ melting point) thermal oven emerge with **every random 3D orientation $\theta \in [0, \pi]$** equally likely ($\cos\theta$ spreads smoothly from $-1$ to $+1$). Therefore, classical mechanics predicts **one continuous vertical smudge** on the collector glass plate!

**Experimental Reality (Otto Stern & Walther Gerlach, Frankfurt 1922):**
When Stern and Gerlach finally peeled back the chilly glass collector plate coated with silver sulfide developer, there was **NO continuous central vertical line**—and zero atoms landed in the middle ($\mu_z = 0$)! Instead, the beam forked into **two narrow discrete bands** (famous "cigar lips"): one deflected upward ($S_z = +\frac{\hbar}{2}$, $\lvert +\!z\rangle \equiv \lvert 0\rangle$) and one deflected downward ($S_z = -\frac{\hbar}{2}$, $\lvert -\!z\rangle \equiv \lvert 1\rangle$).

*(Historical Note: In 1922 Stern and Gerlach actually read those two narrow silver bands as confirming **Bohr–Sommerfeld orbital space quantization**—famously "right for the wrong reasons," Friedrich & Herschbach, *Physics Today* 56(12), 53 (2003). Only after Uhlenbeck & Goudsmit proposed intrinsic electron spin in 1925 was the Ag ($5s$, $l = 0$) splitting reinterpreted as spin-$1/2$, $S_z = \pm\hbar/2$!)*

> **Worked Example 1 — Millimeter Beam Deflection Calculation (Frankfurt 1922 Sizing):**
> Estimate the upward beam deflection $\Delta z$ inside a Stern–Gerlach magnet of length $L = 3.5\text{ cm} = 0.035\text{ m}$ and field gradient $\frac{\partial B_z}{\partial z} = 1400\text{ T/m}$ for silver atoms ($m_{\text{Ag}} = 107.87\,\text{u} = 1.791 \times 10^{-25}\text{ kg}$) exiting a $1356\text{ K}$ ($\approx 1083\,^\circ\text{C}$, above silver's $962\,^\circ\text{C}$ melting point) oven at the effusive-beam most-probable speed (and oven-gas RMS speed) $v \approx \sqrt{3 k_B T / m_{\text{Ag}}} \approx 560\text{ m/s}$:
> 1. **Vertical magnetic force ($\mu_z = \pm \mu_B$):**
>    $$F_z = \mu_B \frac{\partial B_z}{\partial z} = (9.274 \times 10^{-24}\text{ J/T})(1400\text{ T/m}) \approx 1.298 \times 10^{-20}\text{ N}$$
> 2. **Vertical acceleration & magnet transit time:**
>    $$a_z = \frac{F_z}{m_{\text{Ag}}} = \frac{1.298 \times 10^{-20}}{1.791 \times 10^{-25}} \approx 7.25 \times 10^4\text{ m/s}^2, \qquad t_{\text{in}} = \frac{L}{v} = \frac{0.035}{560} = 6.25 \times 10^{-5}\text{ s}$$
> 3. **Vertical deflection right at magnet exit:**
>    $$\Delta z = \frac{1}{2} a_z t_{\text{in}}^2 = \frac{1}{2}(7.25 \times 10^4)(6.25 \times 10^{-5})^2 \approx \mathbf{0.14\text{ mm}}$$
>    Between the $+\hbar/2$ upper branch and $-\hbar/2$ lower branch, peak-to-peak band splitting reaches $2\,\Delta z \approx \mathbf{0.28\text{ mm}}$—narrow, yet cleanly resolvable under a metallurgical microscope once collimated through $0.03\text{ mm}$ slits!

<!-- FLOW_VISUAL: Stern-Gerlach Silver Atom Two-Spot Splitting | Duration: 8s | Conceptual visualization contrasting a predicted continuous classical dipole smear against the sharp two-beam +hbar/2 and -hbar/2 silver-atom split inside an inhomogeneous magnet -->

---

## 1. Sequential Stern–Gerlach Analyzers & The MIT 8.04 Recombination Paradox

Wait: could someone argue *"Maybe silver atoms just happen to enter the furnace pre-sorted into tiny north-up magnets and north-down magnets—still totally classical, just quantized before entering?"*

**NO!** Connect Stern–Gerlach boxes in **series** ($SG_z$ oriented vertically along $\hat{Z}$; $SG_x$ rotated $90^\circ$ horizontally along $\hat{X}$), exactly as Leonard Susskind and MIT 8.04 demonstrate, and watch classical "pre-existing hidden property" logic collapse completely:

1. **Test 1 — Repeatability ($SG_z \to SG_z$):** Block the lower $-z$ output of Box 1 so **only $+z$ atoms ($\lvert 0\rangle$) proceed**, and pass them through a second vertical $SG_z$ analyzer:
   - **Result:** **$100\%$ exit $+z$** and **$0\%$ exit $-z$**. Measuring the identical axis twice repeats cleanly.
2. **Test 2 — Orthogonal Split ($SG_z \to SG_x$):** Now rotate Box 2 by $90^\circ$ into a horizontal $SG_x$ analyzer and send pure $+z$ ($\lvert 0\rangle$) atoms inside:
   - **Result:** The beam splits symmetrically **$50\%$ to $+x$ ($\lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$)** and **$50\%$ to $-x$ ($\lvert -\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle - \lvert 1\rangle)$)**!
3. **Test 3 — Three-Stage Erasure ($SG_z \to SG_x \text{ (block } -x\text{)} \to SG_z$):** Take **ONLY** the $+x$ beam from Test 2 (blocking $-x$) and feed it back into a third vertical $SG_z$ box:
   - Classical pre-sorted logic says: *"Every atom here already tested $+z$ at Box 1, and we just threw away $-x$ at Box 2—so $100\%$ must still be $+z$!"*
   - **Experimental Reality:** **$-z$ miraculously reappears!** The $+x$ beam splits **$50\%$ $+z$ and $50\%$ $-z$**! Out of $1000$ initial $+z$ atoms leaving Box 1, $500$ pass $+x$ at Box 2, and $250$ ($\mathbf{25\%}$) emerge as $-z$ at Box 3! Measuring $S_x$ completely **erased** any definite value of $S_z$!

### What Really Happened? Blocking vs. MIT 8.04 Coherent Recombination!

Wait: maybe the magnetic gradient in Box 2 just violently *kicked* or scrambled the tiny atom magnets noisily? **Test that hypothesis directly** with Allan Adams's MIT 8.04 interferometer!
Keep the exact same $SG_x$ box in the middle—**only remove the beam-stop brick blocking $-x$**, and place an inverted magnetic beam-combiner immediately behind $SG_x$ to **recombine both $+x$ and $-x$ paths coherently into one output pipe without looking which path each atom took**! Send that recombined beam into the final $SG_z$ box:

> **Worked Example 2 — Blocking One Arm vs. Coherent Path Recombination:**
> 1. **Initial state entering $SG_x$:**
>    $$\lvert +\!z\rangle = \lvert 0\rangle = \frac{1}{\sqrt{2}}\lvert +\!x\rangle + \frac{1}{\sqrt{2}}\lvert -\!x\rangle$$
> 2. **Coherent recombination (both arms open, zero path sensor):** Re-adding both branches with zero disturbance sums the two spinors directly:
>    $$\lvert\psi_{\text{recomb}}\rangle = \frac{1}{\sqrt{2}}\left(\frac{\lvert 0\rangle + \lvert 1\rangle}{\sqrt{2}}\right) + \frac{1}{\sqrt{2}}\left(\frac{\lvert 0\rangle - \lvert 1\rangle}{\sqrt{2}}\right) = \frac{1}{2}\bigl((\lvert 0\rangle + \lvert 0\rangle) + (\lvert 1\rangle - \lvert 1\rangle)\bigr) = \mathbf{\lvert 0\rangle = \lvert +\!z\rangle}$$
>    Constructive interference restores $+z$ to $100\%$ while destructive interference cancels $-z$ to $\mathbf{0.0\%}$!
> 3. **Block $-x$ arm (or insert a path sensor):** Now only $\frac{1}{\sqrt{2}}\lvert +\!x\rangle$ survives (renormalized to $\lvert +\!x\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$). The $-\lvert 1\rangle$ canceling partner from $\lvert -\!x\rangle$ is gone, so final $SG_z$ measures $P(-z) = |\frac{1}{\sqrt{2}}|^2 = \mathbf{50\%}$ ($25\%$ of total initial flux)!

**Profound Axiom of Quantum Mechanics:** An electron prepared in $\lvert +\!x\rangle$ does **NOT** secretly possess "vertical spin up" or "vertical spin down" waiting inside a hidden lookup table. A spin-$1/2$ particle carries **only enough degrees of freedom (1 complex qubit = 2 Bloch angles)** to specify ONE spin axis cleanly at a time! Asking for $S_z$ on a pure $\lvert +\!x\rangle$ state produces genuinely random $50/50$ outcomes created on measurement!

<!-- FLOW_VISUAL: Sequential Stern-Gerlach Chain and Recombination | Duration: 8s | Conceptual visualization comparing SG_z->SG_x->SG_z filtering where blocking -x revives 50/50 +/-z spots against coherent +x/-x recombination restoring 100% +z -->

---

## 2. Spin-1/2 Matrix Mechanics, $4\pi$ Spinor Half-Angles & Tilted Analyzers

In Leonard Susskind's matrix formulation, every Stern–Gerlach apparatus oriented along axis $\hat{\mathbf{n}} = (n_x, n_y, n_z)$ ($\lVert\hat{\mathbf{n}}\rVert = 1$) corresponds to a $2\times 2$ Hermitian observable operator scaled by angular momentum $\frac{\hbar}{2}$:

$$\hat{S}_x = \frac{\hbar}{2} X = \frac{\hbar}{2}\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, \qquad \hat{S}_y = \frac{\hbar}{2} Y = \frac{\hbar}{2}\begin{bmatrix} 0 & -i \\ i & 0 \end{bmatrix}, \qquad \hat{S}_z = \frac{\hbar}{2} Z = \frac{\hbar}{2}\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$$

Check **four algebraic laws** immediately (every one drops cleanly out of matrix multiplication!):
1. **Discrete Spectrum ($\pm \frac{\hbar}{2}$):** Because $X^2 = Y^2 = Z^2 = I$, each spin matrix obeys $\hat{S}_k^2 = \left(\frac{\hbar}{2}\right)^2 I$, fixing every measurable eigenvalue strictly at $+\frac{\hbar}{2}$ or $-\frac{\hbar}{2}$ along *any* spatial axis $\hat{\mathbf{n}}$.
2. **Total Squared Spin $\hat{S}^2 = s(s+1)\hbar^2 I$:** Summing all three squared components gives:
   $$\hat{S}^2 = \hat{S}_x^2 + \hat{S}_y^2 + \hat{S}_z^2 = \frac{\hbar^2}{4}(X^2 + Y^2 + Z^2) = \frac{3}{4}\hbar^2 I \implies \lVert\mathbf{S}\rVert = \sqrt{\frac{3}{4}}\hbar = \frac{\sqrt{3}}{2}\hbar \approx 0.866\hbar > 0.5\hbar$$
   Why can the spin vector's length $\frac{\sqrt{3}}{2}\hbar$ exceed any measured single component $\pm\frac{1}{2}\hbar$? Because spin sits along a cone around the measured $Z$-axis, preserving minimum non-zero quantum variance in the perpendicular $X$ and $Y$ directions!
3. **SU(2) Non-Commutation Relations (Complementary Incompatible Observables):**
   $$\bigl[\hat{S}_x, \hat{S}_y\bigr] = i\hbar \hat{S}_z, \qquad \bigl[\hat{S}_y, \hat{S}_z\bigr] = i\hbar \hat{S}_x, \qquad \bigl[\hat{S}_z, \hat{S}_x\bigr] = i\hbar \hat{S}_y$$
   Plug into Module 1's Robertson inequality $\Delta A\,\Delta B \ge \frac{1}{2}\lvert\langle [A,B]\rangle\rvert$: on pure $\lvert +z\rangle$ where $\langle \hat{S}_z\rangle = \hbar/2$, perpendicular spreads satisfy $\Delta S_x\,\Delta S_y \ge \frac{\hbar}{2}\left(\frac{\hbar}{2}\right) = \frac{\hbar^2}{4}$!
4. **General Tilted Analyzer $\hat{S}_n = \hat{\mathbf{n}}\cdot\hat{\mathbf{S}}$ — Full Eigenvalue Derivation:**
   Point your Stern–Gerlach magnet along arbitrary spherical angles $(\theta, \phi)$ where $\theta \in [0, \pi]$ is polar tilt from $+Z$ and $\phi \in [0, 2\pi)$ is azimuthal angle from $+X$:
   $$\hat{\mathbf{n}} = (\sin\theta\cos\phi,\; \sin\theta\sin\phi,\; \cos\theta)$$
   Form the directional spin matrix $\hat{S}_n = \frac{\hbar}{2}(n_x X + n_y Y + n_z Z)$ directly using $e^{\pm i\phi} = \cos\phi \pm i\sin\phi$:
   $$\hat{S}_n = \frac{\hbar}{2}\begin{bmatrix} \cos\theta & \sin\theta(\cos\phi - i\sin\phi) \\ \sin\theta(\cos\phi + i\sin\phi) & -\cos\theta \end{bmatrix} = \frac{\hbar}{2}\begin{bmatrix} \cos\theta & e^{-i\phi}\sin\theta \\ e^{i\phi}\sin\theta & -\cos\theta \end{bmatrix}$$
   Now solve $\hat{S}_n \lvert +\hat{n}\rangle = +\frac{\hbar}{2}\lvert +\hat{n}\rangle$ explicitly! Check using double-angle identities $\cos\theta = \cos^2\frac{\theta}{2} - \sin^2\frac{\theta}{2}$ and $\sin\theta = 2\sin\frac{\theta}{2}\cos\frac{\theta}{2}$ that the exact normalized eigenstates are:
   $$\lvert +\hat{n}\rangle = \begin{bmatrix} \cos(\theta/2) \\ e^{i\phi}\sin(\theta/2) \end{bmatrix}, \qquad \lvert -\hat{n}\rangle = \begin{bmatrix} -\sin(\theta/2) \\ e^{i\phi}\cos(\theta/2) \end{bmatrix}$$
   **Verify Row 1 explicitly!**
   $$\cos\theta\,\cos\!\frac{\theta}{2} + e^{-i\phi}\sin\theta\,(e^{i\phi}\sin\!\frac{\theta}{2}) = (\cos^2\!\tfrac{\theta}{2} - \sin^2\!\tfrac{\theta}{2})\cos\!\tfrac{\theta}{2} + 2\sin^2\!\tfrac{\theta}{2}\cos\!\tfrac{\theta}{2} = \cos\!\frac{\theta}{2}(\cos^2\!\tfrac{\theta}{2} + \sin^2\!\tfrac{\theta}{2}) = +\cos\!\frac{\theta}{2}\;\checkmark$$

Therefore, firing a pure $+z$ beam ($\lvert 0\rangle = [1, 0]^T$) into ANY magnet tilted by $\theta$ from $+Z$ gives the universal **Spin-1/2 Half-Angle Law**:

$$P(+,\theta) = \lvert\langle +\hat{n} \vert 0\rangle\rvert^2 = \cos^2\!\left(\frac{\theta}{2}\right), \qquad P(-,\theta) = \lvert\langle -\hat{n} \vert 0\rangle\rvert^2 = \sin^2\!\left(\frac{\theta}{2}\right)$$

### Why Half-Angles $\theta/2$? Orthogonal Polarizers ($90^\circ$) vs. Spinors ($180^\circ$ & $4\pi$ Periodicity!)

Compare an optical stress polariscope (Malus's Law $I/I_0 = \cos^2\theta$) against Stern–Gerlach ($P = \cos^2(\theta/2)$):
- Two optical polarization filters block light cleanly ($0\%$) when rotated $90^\circ$ apart because a vertical wave and horizontal wave live at $90^\circ$ in 3D space.
- Two orthogonal spin states—up ($\lvert +\!z\rangle$, $\theta=0^\circ$) and down ($\lvert -\!z\rangle$, $\theta=180^\circ$)—point in **opposite physical directions $180^\circ$ apart**! Since $\cos^2(\theta/2)$ hits $0$ at $\theta/2 = 90^\circ$, spin space requires **half the physical angle**!
- Wait—check what happens if you physically rotate a spin-$1/2$ state by full circle $\theta = 2\pi$ ($360^\circ$)! $\cos(\frac{2\pi}{2}) = \cos\pi = -1 \implies \lvert\psi(360^\circ)\rangle = \mathbf{-\lvert\psi(0^\circ)\rangle}$! A full $360^\circ$ physical rotation flips the spinor's sign ($-1$ global phase measurable in matter-wave neutron interferometry!), requiring **$720^\circ$ ($4\pi$) to return to $+1$ identity**—the signature of **SU(2) double cover of SO(3)**!

> **Worked Example 3 — Arbitrary Tilt ($\theta = 60^\circ$) & 3-Stage Tilted Filter Chain:**
> 1. **Single tilted analyzer ($\theta = 60^\circ$ from $+Z$ toward $+X$):** Send $\lvert 0\rangle$ into $SG_{60^\circ}$:
>    $$\theta/2 = 30^\circ \implies P(+, 60^\circ) = \cos^2(30^\circ) = \left(\frac{\sqrt{3}}{2}\right)^2 = \mathbf{\frac{3}{4} = 75\%}, \qquad P(-, 60^\circ) = \sin^2(30^\circ) = \mathbf{\frac{1}{4} = 25\%}$$
> 2. **Sequential chain $SG_{0^\circ}(+) \to SG_{60^\circ}(+) \to SG_{90^\circ}(+)$ (keep only $+$-ports at each stage):**
>    - Stage 1 $\to 2$ ($\Delta\theta = 60^\circ$): survival probability $= \cos^2(60^\circ/2) = \cos^2(30^\circ) = 0.75$. Now atoms stand along $\theta = 60^\circ$.
>    - Stage 2 $\to 3$ ($\Delta\theta = 90^\circ - 60^\circ = 30^\circ$): survival probability $= \cos^2(30^\circ/2) = \cos^2(15^\circ) = \frac{1 + \cos 30^\circ}{2} \approx 0.9330$.
>    - **Combined surviving flux at $+x$:** $0.75 \times 0.9330 \approx \mathbf{69.98\%}$—Notice passing through an intermediate $60^\circ$ tilt boosts transmission into $+x$ from $50\%$ up to $70\%$! (A classic demonstration of quantum Zeno stepping: splitting $90^\circ$ into $N$ gentle steps pushes survival probability toward $\cos^{2N}(\frac{\pi}{4N}) \to 100\%$ as $N\to\infty$!)

---

## 3. Time Evolution: Larmor Spin Precession ($\omega_0 = \gamma B_0$) & Resonance Spin Flips (ESR/MRI)

Now remove the magnetic field gradient and place our spin-$1/2$ particle inside a **spatially uniform static magnetic field** $\mathbf{B} = B_0\hat{\mathbf{z}}$. Zero gradient means zero deflection force ($\mathbf{F} = \mathbf{0}$), leaving pure magnetic dipole interaction energy:

$$\hat{H} = -\hat{\boldsymbol{\mu}}\cdot\mathbf{B} = -\gamma B_0 \hat{S}_z = +\frac{\hbar\omega_0}{2} Z = \begin{bmatrix} +\frac{\hbar\omega_0}{2} & 0 \\ 0 & -\frac{\hbar\omega_0}{2} \end{bmatrix}$$

where $\omega_0 = |\gamma| B_0$ is the **Larmor angular precession frequency** set by the particle's **gyromagnetic ratio** $\gamma$ (for an electron spin, $|\gamma_e|/(2\pi) \approx 28.02\text{ GHz/T}$; for a hydrogen proton $^1\text{H}$ nucleus in medical MRI, $\gamma_p/(2\pi) \approx 42.58\text{ MHz/T}$). *(Sign note: since an electron has negative charge $q = -e$, $\boldsymbol{\mu}_e = -\frac{g_e\mu_B}{\hbar}\mathbf{S} \approx -\frac{e}{m_e}\mathbf{S}$ points anti-parallel to $\mathbf{S}$, making the $\lvert 0\rangle$ spin-up energy $+\frac{\hbar\omega_0}{2}$ above $\lvert 1\rangle$; flipping sign leaves all precession rates $|\omega_0|$ identical!)*

Apply Module 1's Schrödinger propagator $U(t) = e^{-i\hat{H}t/\hbar} = e^{-i(\omega_0 t/2)Z} = \begin{bmatrix} e^{-i\omega_0 t/2} & 0 \\ 0 & e^{+i\omega_0 t/2} \end{bmatrix}$ to an initial horizontal spin state $\lvert\psi(0)\rangle = \lvert +\!x\rangle = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}$:

$$\lvert\psi(t)\rangle = U(t)\lvert +\!x\rangle = \frac{1}{\sqrt{2}}\begin{bmatrix} e^{-i\omega_0 t/2} \\ e^{+i\omega_0 t/2} \end{bmatrix} = e^{-i\omega_0 t/2}\frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ e^{+i\omega_0 t} \end{bmatrix}$$

Now evaluate all three spin expectation sandwiches $\langle \hat{S}_k(t)\rangle = \langle\psi(t)\rvert \hat{S}_k\lvert\psi(t)\rangle$:
- **$\langle \hat{S}_z(t)\rangle$:** $\frac{\hbar}{4}\bigl(|e^{-i\omega_0 t/2}|^2 - |e^{+i\omega_0 t/2}|^2\bigr) = \mathbf{0}$ (strictly constant vertical projection—never drifts upward or downward!).
- **$\langle \hat{S}_x(t)\rangle$:** $\frac{\hbar}{4}\bigl(e^{+i\omega_0 t} + e^{-i\omega_0 t}\bigr) = \mathbf{\frac{\hbar}{2}\cos(\omega_0 t)}$
- **$\langle \hat{S}_y(t)\rangle$:** $\frac{\hbar}{4}(-i\,e^{+i\omega_0 t} + i\,e^{-i\omega_0 t}) = \mathbf{\frac{\hbar}{2}\sin(\omega_0 t)}$

Look at what that $3$-vector $\langle \hat{\mathbf{S}}(t)\rangle = \frac{\hbar}{2}\bigl(\cos\omega_0 t,\; \sin\omega_0 t,\; 0\bigr)$ is doing: it **precesses continuously in a horizontal circle around $\mathbf{B}_0 = B_0\hat{\mathbf{z}}$ at angular speed $\omega_0 = \gamma B_0$**, obeying the exact classical **Ehrenfest gyroscope torque equation**:

$$\frac{d}{dt}\langle\hat{\mathbf{S}}\rangle = \boldsymbol{\Omega}_L \times \langle\hat{\mathbf{S}}\rangle, \qquad \boldsymbol{\Omega}_L = \omega_0 \hat{\mathbf{z}}$$

Identical to a fast mechanical flywheel gyroscope precessing horizontally under gravity torque $\boldsymbol{\tau} = \mathbf{r}\times m\mathbf{g} = \boldsymbol{\Omega}\times\mathbf{L}$ without falling over!

### How Hardware Engineers Flip a Spin Qubit (Resonant RF/Microwave Rabi Pulse!)

Wait: a steady vertical field $\mathbf{B}_0 = B_0\hat{\mathbf{z}}$ only spins $\langle\hat{\mathbf{S}}\rangle$ horizontally around the equator—it can never tip $\lvert 0\rangle$ down to $\lvert 1\rangle$! How do nuclear MRI scanners and solid-state spin-qubit chips execute a bit-flip $X$-gate ($\lvert 0\rangle \to \lvert 1\rangle$)?

Add a tiny weak **oscillating horizontal microwave/RF field** $B_1 \cos(\omega_{\text{drive}} t)\,\hat{\mathbf{x}}$ ($B_1 \ll B_0$):
- If $\omega_{\text{drive}} \neq \omega_0$, the tiny horizontal kick falls out of phase with Larmor precession and averages near zero (exactly like pushing a playground swing at the wrong cadence!).
- When **tuned to resonance $\omega_{\text{drive}} = \omega_0 = \gamma B_0$** (matching the exact Bohr energy gap $\hbar\omega_0 = \Delta E$!), in a frame rotating alongside the Larmor clock at $\omega_0$, the tiny horizontal field stays *locked stationary along $X'$*! Now the spin precesses smoothly around the rotating horizontal $X'$ axis at **Rabi frequency** $\Omega_R = \frac{1}{2}\gamma B_1$, flipping cleanly from $\lvert 0\rangle$ to $\lvert 1\rangle$ ($\pi$-pulse duration $t_\pi = \pi / \Omega_R$)!

> **Worked Example 4 — Electron Spin Qubit Clock vs. Medical Hospital MRI Resonance:**
> 1. **Solid-state silicon quantum-dot spin qubit in $B_0 = 0.70\text{ T}$ (Electron $|\gamma_e|/(2\pi) = 28.02\text{ GHz/T}$):**
>    $$f_0 = \frac{\omega_0}{2\pi} = (28.02\text{ GHz/T})(0.70\text{ T}) \approx \mathbf{19.61\text{ GHz}} \quad (\text{microwave Ku/K-band!})$$
>    A half-period Larmor $Z$-phase rotation ($t = \pi/\omega_0 = \frac{1}{2 f_0}$) completes in just **$25.5\text{ ps}$**!
> 2. **Medical hospital MRI $^1\text{H}$ proton resonance in $B_0 = 1.50\text{ T}$ (Proton $\gamma_p/(2\pi) = 42.58\text{ MHz/T}$):**
>    $$f_0 = (42.58\text{ MHz/T})(1.50\text{ T}) \approx \mathbf{63.87\text{ MHz}} \quad (\text{VHF radio wave!})$$
>    Even though both spin-$1/2$ particles obey identical $2\times 2$ Pauli matrices, the gyromagnetic ratio is **not** reduced by the bare mass ratio $m_p/m_e \approx 1836.2$ alone: $|\gamma_e|/\gamma_p \approx 658 = (m_p/m_e)/(g_p/g_e)$, because the proton's anomalous $g$-factor is $g_p \approx 5.586$ rather than $g_e \approx 2.002$. Comparing at **equal magnetic field**: at $B_0 = 1.50\text{ T}$, electron resonance is $42.04\text{ GHz}$ vs. proton $63.87\text{ MHz}$ (ratio $658$); at $B_0 = 0.70\text{ T}$, electron resonance is $19.61\text{ GHz}$ vs. proton $29.80\text{ MHz}$ (ratio $658$)—shifting from microwave frequencies cleanly into harmless VHF radio waves!

<!-- FLOW_VISUAL: Larmor Spin Precession vs Mechanical Gyroscope | Duration: 8s | Conceptual visualization pairing a precessing mechanical flywheel gyroscope around vertical gravity with a quantum spin arrow rotating smoothly in the XY plane around a vertical uniform B_z field -->

---

## 4. Physics Integrity & Simulation Boundaries

- **Conceptual Visualizations (`media/flow_videos/` & Google Flow tags):** Stylized animations visualize discrete furnace splitting, blocked vs. recombined interferometer paths, and gyroscope–Larmor alignment conceptually—no hidden variables or deterministic classical trajectories are implied inside $\lvert +\!x\rangle$.
- **Exact Simulations (`projects/project_01b_quantum_mechanics_waves_and_spin/` & `web/lesson_qm_02.html`):** All Stern–Gerlach branch probabilities ($\cos^2(\theta/2)$, $\sin^2(\theta/2)$), 3-box chain outcomes, commutator checks, and unitary Larmor time trajectories $U(t) = e^{-i\omega_0 t Z/2}$ compute directly from exact $2\times 2$ complex matrix algebra verifying $\lvert\langle 0\vert\psi\rangle\rvert^2 + \lvert\langle 1\vert\psi\rangle\rvert^2 = 1$ to machine precision.

---

## 5. Formula & Concept Quick-Reference Cheat Sheet

| Quantity / Law | Exact Formula | Physical Meaning | Mechanical Engineering Twin |
| :--- | :--- | :--- | :--- |
| Stern–Gerlach gradient force | $F_z = \mu_z \frac{\partial B_z}{\partial z} = \pm \mu_B \frac{\partial B_z}{\partial z}$ | Spatial gradient couples spin to position | Non-uniform load deflecting top/bottom branches |
| Spin-$1/2$ operators | $\hat{S}_{x,y,z} = \frac{\hbar}{2}\sigma_{x,y,z}$ | Hermitian observables with eigenvalues $\pm\frac{\hbar}{2}$ | Principal body-frame inertia/rotation generators |
| Total spin squared | $\hat{S}^2 = \hat{S}_x^2+\hat{S}_y^2+\hat{S}_z^2 = \frac{3}{4}\hbar^2 I$ | Magnitude $\frac{\sqrt{3}}{2}\hbar$ strictly $> \frac{1}{2}\hbar$ | Total angular momentum norm squared |
| Spin commutator | $[\hat{S}_x, \hat{S}_y] = i\hbar \hat{S}_z$ (cyclic) | Non-commuting spin axes forbid simultaneous values | Finite 3D rotations failing to commute around $X, Y$ |
| Tilted $+\hat{n}(\theta,\phi)$ spinor | $\lvert +\hat{n}\rangle = \cos(\frac{\theta}{2})\lvert 0\rangle + e^{i\phi}\sin(\frac{\theta}{2})\lvert 1\rangle$ | $180^\circ$ orthogonal states, $4\pi$ spinor double-cover | Half-angle Bloch sphere coordinate vs. $90^\circ$ polarizer |
| Half-angle probability law | $P(+,\theta) = \cos^2(\theta/2)$, $P(-,\theta) = \sin^2(\theta/2)$ | Applies between any pure state and analyzer tilt $\theta$ | Modified Malus law scaled by factor $1/2$ |
| Larmor precession & torque | $\omega_0 = \lvert\gamma\rvert B_0$, $\frac{d}{dt}\langle\hat{\mathbf{S}}\rangle = \boldsymbol{\Omega}_L\times\langle\hat{\mathbf{S}}\rangle$ | Horizontal spin precession around $\mathbf{B}_0 = B_0\hat{\mathbf{z}}$ | Flywheel gyroscope precessing under constant torque |
| Gate bridge ($R_z$ gate) | $U(t) = e^{-i\omega_0 t Z/2} \equiv R_z(\omega_0 t)$ | Physical Larmor precession IS the $R_z$ quantum gate! | Phase-advancing rotor clock around vertical axis |

---

## 6. Common Misconceptions & Engineering Pitfalls

| Misconception | Why It Fails | Correct Quantum Principle |
| :--- | :--- | :--- |
| *"An electron in $\lvert +\!x\rangle$ already knows whether it is $+z$ or $-z$, just hidden."* | Disproved directly by MIT 8.04 recombination: blocking $-x$ destroys cancellation and creates $-z$ that wasn't there coherently! | Spin-$1/2$ holds only 1 definite direction at a time; $\lvert +\!x\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle+\lvert 1\rangle)$ is a true coherent superposition. |
| *"Using Malus's optical formula $P(+) = \cos^2\theta$ gives $P(+, 60^\circ) = 25\%$."* | Optical light polarizers are spin-1 photons (orthogonal at $90^\circ$), whereas spin-$1/2$ opposite eigenstates sit at $180^\circ$. | Always halve the spatial tilt angle: $P(+, \theta) = \cos^2(\theta/2) \implies \cos^2(30^\circ) = 75\%$. |
| *"Stern–Gerlach splits beams because electrons carry electric charge ($q\mathbf{v}\times\mathbf{B}$)."* | Lorentz force deflects whole charged beams sideways, burying spin; Stern–Gerlach used **electrically neutral** silver atoms! | Neutral atoms avoid Lorentz deflection cleanly, isolating the pure magnetic dipole force $\mu_z \partial_z B_z$. |
| *"A strong uniform magnet $B_0\hat{\mathbf{z}}$ splits spins into two bands."* | Uniform field has $\partial B_z/\partial z = 0 \implies$ zero translational force! | Uniform fields create **Larmor precession** (pure torque), whereas **spatial gradients** ($\nabla B \neq 0$) split beams into two narrow bands. |

---

## 7. Self-Check Practice Problems (Worked Step-by-Step)

### Problem 1 — Four-Box Stern–Gerlach Cascade & Coherent Bypass
Suppose a neutral beam of $N_0 = 8{,}000$ silver atoms exits an oven completely unpolarized ($50\%$ $+z$ and $50\%$ $-z$ statistically; equivalently $50\%$ along any axis). Send it through the sequence:
$$SG_z\text{ (keep } +z\text{)} \;\longrightarrow\; SG_x\text{ (keep } +x\text{)} \;\longrightarrow\; SG_y\text{ (keep } +y\text{)} \;\longrightarrow\; SG_z\text{ (count both } +z\text{ and } -z\text{)}$$
1. How many atoms survive each stage ($N_1, N_2, N_3$), and how many hit the final $+z$ and $-z$ counters?
2. Now remove the block on $-y$ inside $SG_y$ and coherently recombine $+y$ and $-y$ with zero path tagging before the final $SG_z$. How many atoms hit $+z$ vs. $-z$ now?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **All filters active:**
   - **After Box 1 ($SG_z$, keep $+z$):** Unpolarized beam splits $50/50$: $N_1 = 8000 \times 0.5 = \mathbf{4{,}000}$ atoms in pure $\lvert 0\rangle$.
   - **After Box 2 ($SG_x$, $90^\circ$ from $+Z$, keep $+x$):** $P(+x \vert +z) = \cos^2(45^\circ) = 0.5$: $N_2 = 4000 \times 0.5 = \mathbf{2{,}000}$ atoms in $\lvert +\!x\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$.
   - **After Box 3 ($SG_y$, $90^\circ$ from $+X$, keep $+y$):** Notice $\hat{\mathbf{y}}$ is perpendicular to $\hat{\mathbf{x}}$! Explicitly check $\lvert\langle +i \vert +x\rangle\rvert^2 = \left\lvert\frac{1}{2}(1 + (-i))\right\rvert^2 = \frac{1^2 + (-1)^2}{4} = \frac{1}{2}$: $N_3 = 2000 \times 0.5 = \mathbf{1{,}000}$ atoms in $\lvert +i\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + i\lvert 1\rangle)$.
   - **After Box 4 ($SG_z$, $\hat{\mathbf{z}} \perp \hat{\mathbf{y}}$):** Splits $50/50$: **$\mathbf{500}$ atoms** arrive in $+z$ and **$\mathbf{500}$ atoms** arrive in $-z$!
2. **With $SG_y$ coherently recombined (MIT 8.04 trick):**
   Removing the $-y$ block and recombining $+y$ and $-y$ turns Box 3 back into a transparent unitary identity wire on the incoming $\lvert +\!x\rangle$ state! Thus all **$2{,}000$** atoms from $SG_x$ enter the final $SG_z$ still in pure $\lvert +\!x\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$, splitting **$1{,}000$ in $+z$ and $1{,}000$ in $-z$** (double the flux of the blocked setup!). Notice $SG_z$ after $SG_x$ STILL splits 50/50 because $SG_y$ recombined to $\lvert +\!x\rangle$, NOT $\lvert +\!z\rangle$!

</details>

---

### Problem 2 — Arbitrary Angle Matrix Sandwich $\langle +\hat{n} \rvert \hat{\mathbf{S}} \lvert +\hat{n}\rangle$
Using $\lvert +\hat{n}\rangle = \begin{bmatrix} \cos(\theta/2) \\ e^{i\phi}\sin(\theta/2) \end{bmatrix}$, verify by explicit matrix multiplication that the expectation vector $\langle \hat{\mathbf{S}}\rangle = \frac{\hbar}{2}\bigl(\langle X\rangle, \langle Y\rangle, \langle Z\rangle\bigr)$ points identically along $\frac{\hbar}{2}\hat{\mathbf{n}} = \frac{\hbar}{2}(\sin\theta\cos\phi,\; \sin\theta\sin\phi,\; \cos\theta)$. *(Recall Problem 1.2: $\langle X\rangle = 2\,\text{Re}(\alpha^*\beta)$, $\langle Y\rangle = 2\,\text{Im}(\alpha^*\beta)$, $\langle Z\rangle = |\alpha|^2 - |\beta|^2$.)*

<details>
<summary>Show Step-by-Step Solution</summary>

Set $\alpha = \cos(\theta/2)$ (real) and $\beta = e^{i\phi}\sin(\theta/2)$:
1. **$\langle \hat{S}_z\rangle$:**
   $$\langle \hat{S}_z\rangle = \frac{\hbar}{2}\bigl(\cos^2(\theta/2) - \lvert e^{i\phi}\rvert^2\sin^2(\theta/2)\bigr) = \frac{\hbar}{2}\bigl(\cos^2(\theta/2) - \sin^2(\theta/2)\bigr) = \mathbf{\frac{\hbar}{2}\cos\theta}\;\checkmark$$
2. **Compute cross product $\alpha^*\beta$:**
   $$\alpha^*\beta = \cos(\theta/2)\sin(\theta/2)\,e^{i\phi} = \frac{1}{2}\sin\theta\,(\cos\phi + i\sin\phi)$$
3. **$\langle \hat{S}_x\rangle$ and $\langle \hat{S}_y\rangle$:**
   $$\langle \hat{S}_x\rangle = \frac{\hbar}{2}\cdot 2\,\text{Re}(\alpha^*\beta) = \frac{\hbar}{2}\cdot 2\left(\frac{1}{2}\sin\theta\cos\phi\right) = \mathbf{\frac{\hbar}{2}\sin\theta\cos\phi}\;\checkmark$$
   $$\langle \hat{S}_y\rangle = \frac{\hbar}{2}\cdot 2\,\text{Im}(\alpha^*\beta) = \frac{\hbar}{2}\cdot 2\left(\frac{1}{2}\sin\theta\sin\phi\right) = \mathbf{\frac{\hbar}{2}\sin\theta\sin\phi}\;\checkmark$$
This completes the proof that every spin-$1/2$ qubit state maps bijectively onto a 3D unit Bloch expectation direction $\hat{\mathbf{n}}$!

</details>

---

### Problem 3 — Checking Spin-1/2 Commutators and Uncertainty Floor
Compute $\hat{S}_x \hat{S}_y - \hat{S}_y \hat{S}_x$ directly from the $2\times 2$ matrices $\frac{\hbar}{2}X$ and $\frac{\hbar}{2}Y$, verify it equals $i\hbar \hat{S}_z$, and check Robertson's uncertainty bound $\Delta S_x\,\Delta S_y \ge \frac{1}{2}\lvert\langle [\hat{S}_x, \hat{S}_y]\rangle\rvert$ on BOTH $\lvert +\!z\rangle = \lvert 0\rangle$ AND $\lvert +\!x\rangle = \lvert +\rangle$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Direct commutator:**
   $$\hat{S}_x\hat{S}_y = \frac{\hbar^2}{4}\begin{bmatrix}0 & 1\\ 1 & 0\end{bmatrix}\begin{bmatrix}0 & -i\\ i & 0\end{bmatrix} = \frac{\hbar^2}{4}\begin{bmatrix}i & 0\\ 0 & -i\end{bmatrix} = i\frac{\hbar^2}{4}Z$$
   $$\hat{S}_y\hat{S}_x = \frac{\hbar^2}{4}\begin{bmatrix}0 & -i\\ i & 0\end{bmatrix}\begin{bmatrix}0 & 1\\ 1 & 0\end{bmatrix} = \frac{\hbar^2}{4}\begin{bmatrix}-i & 0\\ 0 & i\end{bmatrix} = -i\frac{\hbar^2}{4}Z$$
   Subtract:
   $$[\hat{S}_x, \hat{S}_y] = \frac{\hbar^2}{4}(2iZ) = i\hbar\left(\frac{\hbar}{2}Z\right) = \mathbf{i\hbar\hat{S}_z}\;\checkmark$$
2. **Test on $\lvert +\!z\rangle = \lvert 0\rangle$:** $\langle\hat{S}_x\rangle = \langle\hat{S}_y\rangle = 0$ and $\langle\hat{S}_x^2\rangle = \langle\hat{S}_y^2\rangle = \frac{\hbar^2}{4}$, so $\Delta S_x = \frac{\hbar}{2}$, $\Delta S_y = \frac{\hbar}{2}$, giving $\Delta S_x\Delta S_y = \mathbf{\frac{\hbar^2}{4}}$. Right side: $\frac{1}{2}\lvert i\hbar \langle \hat{S}_z\rangle\rvert = \frac{1}{2}\hbar\left(\frac{\hbar}{2}\right) = \mathbf{\frac{\hbar^2}{4}}$ (equality holds!).
3. **Test on $\lvert +\!x\rangle = \lvert +\rangle$:** Now $\Delta S_x = \mathbf{0}$ (pure eigenstate of $\hat{S}_x$!) and $\Delta S_y = \frac{\hbar}{2}$, giving left side $0 \cdot \frac{\hbar}{2} = \mathbf{0}$. What is the right side? On $\lvert +\!x\rangle$, $\langle\hat{S}_z\rangle = \mathbf{0}$, so right side $= \frac{1}{2}\hbar(0) = \mathbf{0}$! Notice there is **NO** contradiction: certainty in $\hat{S}_x$ collapses $\langle\hat{S}_z\rangle$ to zero cleanly!

</details>

---

### Problem 4 — Tilted-Spin Larmor Precession & Ramsey Clock Measurement
An electron spin starts at $t = 0$ tilted at polar angle $\theta = 60^\circ$ in the $XZ$ plane: $\lvert\psi(0)\rangle = \cos(30^\circ)\lvert 0\rangle + \sin(30^\circ)\lvert 1\rangle$. Place it in a uniform field $\mathbf{B} = B_0\hat{\mathbf{z}}$ with $\hat{H} = \frac{\hbar\omega_0}{2}Z$ for a quarter-turn $t_1 = \frac{\pi}{2\omega_0}$ and then a half-turn $t_2 = \frac{\pi}{\omega_0}$.
1. Compute $\langle \hat{\mathbf{S}}(t)\rangle = (\langle\hat{S}_x\rangle, \langle\hat{S}_y\rangle, \langle\hat{S}_z\rangle)$ at $t = 0$, $t_1$, and $t_2$.
2. If you then pass the atoms at $t_2 = \frac{\pi}{\omega_0}$ into an analyzer tilted along $+60^\circ$ in the $XZ$ plane ($\lvert +\hat{n}\rangle = \cos(30^\circ)\lvert 0\rangle + \sin(30^\circ)\lvert 1\rangle$), what is the probability of getting outcome $+$, and why did $t_2$ drop it below $100\%$?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Expectation vector evolution:** Applying $U(t) = \text{diag}(e^{-i\omega_0 t/2}, e^{+i\omega_0 t/2})$ spins the relative azimuthal angle $\phi(t) = \omega_0 t$ while holding $\theta = 60^\circ$ fixed ($\sin 60^\circ = \frac{\sqrt{3}}{2}$, $\cos 60^\circ = \frac{1}{2}$):
   $$\langle\hat{\mathbf{S}}(t)\rangle = \frac{\hbar}{2}\left(\frac{\sqrt{3}}{2}\cos(\omega_0 t),\; \frac{\sqrt{3}}{2}\sin(\omega_0 t),\; \frac{1}{2}\right)$$
   - At $t = 0$: $\langle\hat{\mathbf{S}}(0)\rangle = \frac{\hbar}{2}(\frac{\sqrt{3}}{2},\; 0,\; \frac{1}{2})$ (cone tilt $60^\circ$ in $+XZ$).
   - At $t_1 = \frac{\pi}{2\omega_0}$ ($\omega_0 t_1 = 90^\circ$): $\langle\hat{\mathbf{S}}(t_1)\rangle = \frac{\hbar}{2}(0,\; \frac{\sqrt{3}}{2},\; \frac{1}{2})$ (precessed into $+YZ$!).
   - At $t_2 = \frac{\pi}{\omega_0}$ ($\omega_0 t_2 = 180^\circ$): $\langle\hat{\mathbf{S}}(t_2)\rangle = \frac{\hbar}{2}(-\frac{\sqrt{3}}{2},\; 0,\; \frac{1}{2})$ (swung to opposite side $-XZ$, $-60^\circ$ tilt!).
2. **Probability along $+60^\circ$ at $t_2$:** State $\lvert\psi(t_2)\rangle = e^{-i\pi/2}\bigl(\cos 30^\circ\lvert 0\rangle - \sin 30^\circ\lvert 1\rangle\bigr)$ has inner product with $\lvert +\hat{n}\rangle$:
   $$\langle +\hat{n}\vert\psi(t_2)\rangle = (-i)\bigl(\cos^2(30^\circ) - \sin^2(30^\circ)\bigr) = -i\cos(60^\circ) = -\frac{i}{2}$$
   $$P(+, t_2) = \left\lvert -\frac{i}{2}\right\rvert^2 = \mathbf{\frac{1}{4} = 25\%}$$
   Physical intuition check: the state vector swung across the cone from $\theta = +60^\circ$ on $+X$ side to $\theta = +60^\circ$ on $-X$ side, making total spatial angle between them $60^\circ + 60^\circ = \mathbf{120^\circ}$! Half-angle formula $\cos^2(120^\circ/2) = \cos^2(60^\circ) = 0.25$ matches identically! Notice how measuring $P(+, t)$ acts as a **Ramsey atomic clock** sensitive to tiny changes in magnetic field $B_0$ or transition frequency $\omega_0$!

</details>

---

## 8. Summary & Bridge Forward to Lesson 2.3 (The Schrödinger Equation & Potential Wells)
- **Discrete Spin-1/2 & Complementarity:** Stern–Gerlach proved spatial spin components are quantized ($\pm\hbar/2$) and mutually incompatible ($[S_x, S_y] = i\hbar S_z$). Coherent recombination preserves interference while blocking/tagging revives opposite outputs.
- **Half-Angles & Larmor Hardware:** Arbitrary spin-1/2 directions obey $P(+,\theta) = \cos^2(\theta/2)$ ($4\pi$ double cover), and uniform magnetic fields drive lossless gyroscope-like Larmor precession $e^{-i\omega_0 t Z/2} \equiv R_z(\omega_0 t)$.
- **Verify Live:** Open `web/lesson_qm_02.html` to steer the live tilted Stern–Gerlach & Larmor precession `<canvas>` simulator, and run `projects/project_01b_quantum_mechanics_waves_and_spin/` (`lesson_qm_02_stern_gerlach_larmor.png`).
- **Next Up (Lesson 2.3 — The Schrödinger Equation & Potential Wells):** Return from discrete $2\times 2$ spins back to continuous spatial waves $\psi(x,t)$, derive probability current continuity $\partial_t\rho + \partial_x J = 0$, prove **Ehrenfest's Theorem** connecting quantum averages back to Newton's Laws, and solve Infinite and Finite Potential Wells alongside vibrating beams!
