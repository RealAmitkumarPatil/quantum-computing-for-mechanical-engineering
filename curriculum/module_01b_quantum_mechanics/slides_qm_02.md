---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 2, Lesson 2: Stern–Gerlach, Spin-1/2 & Larmor Precession
### From Leonard Susskind & MIT 8.04 to Gyroscopes and Spin Qubits

- **Big Idea:** Neutral silver atoms through a magnetic gradient split into **two narrow discrete bands** (later understood as spin-$1/2$, $\pm\hbar/2$), exposing complementary spin axes ($[\hat{S}_x, \hat{S}_y] = i\hbar\hat{S}_z$) and the physical realization of a qubit!
- **ME Bridge:** Spinning mechanical flywheel gyroscopes ($\frac{d\mathbf{L}}{dt} = \boldsymbol{\Omega}_L\times\mathbf{L}$), optical polariscopes ($\cos^2\theta \to \cos^2(\theta/2)$), and MRI/ESR Larmor resonance.

---

## Slide 2: Magnetic Dipole Force vs. Uniform-Field Torque
- **Uniform $\mathbf{B} = B_0\hat{\mathbf{z}}$:** Gradient $\partial_z B_z = 0 \implies$ zero net deflection force ($\mathbf{F} = \mathbf{0}$), **pure Larmor torque**.
- **Inhomogeneous Gradient ($\partial_z B_z \neq 0$):** Vertical force depends on vertical magnetic dipole alignment:
  $$F_z = \mu_z \frac{\partial B_z}{\partial z} = \mu\cos\theta \frac{\partial B_z}{\partial z}$$
- Neutral silver atoms ($Z=47$) cancel $46$ core electrons cleanly, leaving **1 outer $5s$ electron** ($l=0$, pure intrinsic spin $\mu_B$).

---

## Slide 3: Frankfurt 1922 Splitting & Millimeter Deflection Sizing

`<!-- FLOW_VISUAL: Stern-Gerlach Silver Atom Two-Spot Splitting | Duration: 8s | Conceptual visualization contrasting a predicted continuous classical dipole smear against the sharp two-beam +hbar/2 and -hbar/2 silver-atom split inside an inhomogeneous magnet -->`

- **Classical $1356\text{ K}$ ($\approx 1083\,^\circ\text{C}$) Oven Prediction:** Smoothly smeared vertical bar ($\cos\theta \in [-1, +1]$).
- **1922 Observation:** TWO narrow discrete bands (read as Bohr–Sommerfeld quantization in 1922; later understood as spin-$1/2$ $\pm\frac{\hbar}{2}$ after 1925)!
- **Worked Millimeter Check ($L=3.5\text{ cm}$, $\partial_z B_z = 1400\text{ T/m}$, $v=560\text{ m/s}$):** $a_z \approx 7.25\times 10^4\text{ m/s}^2 \implies$ upper/lower gap $2\,\Delta z \approx \mathbf{0.28\text{ mm}}$!

---

## Slide 4: Sequential Analyzers & Hidden-Property Refutation
1. **$SG_z \to SG_z$ (keep $+z$):** **$100\%$ $+z$**, $0\%$ $-z$ (repeatable!).
2. **$SG_z \to SG_x$:** Splits **$50\%$ $+x$ ($\lvert +\rangle$)** and **$50\%$ $-x$ ($\lvert -\rangle$)**.
3. **$SG_z \to SG_x\text{ (block } -x\text{)} \to SG_z$:** **$-z$ reappears!** Surviving $+x$ splits $50/50$, yielding **$25\%$ of original $+z$ flux** into $-z$!
- **4-Stage $SG_z \to SG_x \to SG_y \to SG_z$ ($N_0 = 8{,}000$ unpolarized):** $8000 \to 4000 \to 2000 \to 1000 \to \mathbf{500\text{ in }+z,\; 500\text{ in }-z}$!

---

## Slide 5: MIT 8.04 Coherent Path Recombination Paradox

`<!-- FLOW_VISUAL: Sequential Stern-Gerlach Chain and Recombination | Duration: 8s | Conceptual visualization comparing SG_z->SG_x->SG_z filtering where blocking -x revives 50/50 +/-z spots against coherent +x/-x recombination restoring 100% +z -->`

- Keep $SG_x$ ON—merely remove the beam stop on $-x$ and coherently recombine $+x$ and $-x$ paths without tagging:
  $$\frac{1}{\sqrt{2}}\lvert +x\rangle + \frac{1}{\sqrt{2}}\lvert -x\rangle = \frac{1}{2}\bigl((\lvert 0\rangle+\lvert 1\rangle)+(\lvert 0\rangle-\lvert 1\rangle)\bigr) = \lvert 0\rangle \implies \mathbf{100\% +z}$$
- Blocking $-x$ destroys destructive cancellation on $\lvert 1\rangle$, proving $\lvert +x\rangle$ has NO secret classical $+z$/$-z$ tag!

---

## Slide 6: Susskind's Spin-1/2 Matrix Mechanics & $\hat{S}^2 = \frac{3}{4}\hbar^2 I$
$$\hat{S}_x = \frac{\hbar}{2} X, \qquad \hat{S}_y = \frac{\hbar}{2} Y, \qquad \hat{S}_z = \frac{\hbar}{2} Z, \qquad \bigl[\hat{S}_x, \hat{S}_y\bigr] = i\hbar\hat{S}_z$$
- Total spin squared $\hat{S}^2 = \frac{3}{4}\hbar^2 I \implies \lVert\mathbf{S}\rVert = \frac{\sqrt{3}}{2}\hbar > \frac{1}{2}\hbar$ (quantum cone uncertainty in orthogonal axes!).
- Robertson bound on $\lvert +z\rangle$: $\Delta S_x\,\Delta S_y = \frac{\hbar}{2}\cdot\frac{\hbar}{2} = \frac{\hbar^2}{4} \ge \frac{\hbar}{2}\lvert\langle\hat{S}_z\rangle\rvert$ (saturated equality!).

---

## Slide 7: Arbitrary Tilted Analyzer $\hat{S}_n = \hat{\mathbf{n}}\cdot\hat{\mathbf{S}}$ & Spinor Double-Angle
Along $\hat{\mathbf{n}}(\theta, \phi) = (\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta)$:
$$\lvert +\hat{n}\rangle = \begin{bmatrix} \cos(\theta/2) \\ e^{i\phi}\sin(\theta/2) \end{bmatrix} \implies P(+,\theta) = \cos^2\!\left(\frac{\theta}{2}\right), \qquad P(-,\theta) = \sin^2\!\left(\frac{\theta}{2}\right)$$
- **Exact expectation vector check:** $\langle\hat{\mathbf{S}}\rangle = \frac{\hbar}{2}(\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta) = \frac{\hbar}{2}\hat{\mathbf{n}}$.
- **$4\pi$ Spinor Sign Flip:** Physical $360^\circ$ ($2\pi$) rotation yields $\cos\pi = -1 \implies -\lvert\psi\rangle$, needing **$720^\circ$ ($4\pi$)** to return to $+1$ identity!

---

## Slide 8: Worked Tilted Examples — $\theta = 60^\circ$ & 3-Stage Quantum Zeno Step
- **Single $\theta = 60^\circ$ ($+z \to SG_{60^\circ}$):**
  $$\theta/2 = 30^\circ \implies P(+) = \cos^2(30^\circ) = \mathbf{75\%}, \qquad P(-) = \mathbf{25\%}$$
  *(Never use optical Malus $\cos^2 60^\circ = 25\%$ — spin orthogonality sits at $180^\circ$, not $90^\circ$!)*
- **3-Stage Chain $SG_{0^\circ}(+) \to SG_{60^\circ}(+) \to SG_{90^\circ}(+)$:**
  $P = \cos^2(30^\circ)\cos^2(15^\circ) = 0.75 \times 0.9330 \approx \mathbf{69.98\%}$ (beating direct $50\%$ via intermediate projection!).

---

## Slide 9: Uniform Field Larmor Precession ($\omega_0 = \gamma B_0$)

`<!-- FLOW_VISUAL: Larmor Spin Precession vs Mechanical Gyroscope | Duration: 8s | Conceptual visualization pairing a precessing mechanical flywheel gyroscope around vertical gravity with a quantum spin arrow rotating smoothly in the XY plane around a vertical uniform B_z field -->`

- Uniform $B_0\hat{\mathbf{z}}$ drives $U(t) = e^{-i(\omega_0 t/2)Z} \equiv R_z(\omega_0 t)$ ($\omega_0 = \lvert\gamma\rvert B_0$).
- Starting at $\lvert +x\rangle$: $\langle\hat{S}_x(t)\rangle = \frac{\hbar}{2}\cos(\omega_0 t)$, $\langle\hat{S}_y(t)\rangle = \frac{\hbar}{2}\sin(\omega_0 t)$, $\langle\hat{S}_z\rangle = 0$.
- **Gyroscope Torque Twin:** $\frac{d}{dt}\langle\hat{\mathbf{S}}\rangle = \boldsymbol{\Omega}_L \times \langle\hat{\mathbf{S}}\rangle$ rotates continuously around $+Z$!

---

## Slide 10: Electron Spin Qubit ($19.61\text{ GHz}$ at $0.70\text{ T}$) vs. Hospital MRI ($63.87\text{ MHz}$ at $1.50\text{ T}$)
- Add weak horizontal $B_1\cos(\omega_{\text{drive}} t)\,\hat{\mathbf{x}}$ tuned to resonance $\omega_{\text{drive}} = \omega_0$ to flip $\lvert 0\rangle \leftrightarrow \lvert 1\rangle$ at Rabi rate $\Omega_R = \frac{1}{2}\gamma B_1$ ($X$-gate!).
- **Silicon e-spin qubit ($B_0 = 0.70\text{ T}$, $\lvert\gamma_e\rvert/2\pi = 28.02\text{ GHz/T}$):** $f_0 \approx \mathbf{19.61\text{ GHz}}$ ($25.5\text{ ps}$ $\pi$-phase clock).
- **Medical MRI $^1\text{H}$ proton ($B_0 = 1.50\text{ T}$, $\gamma_p/2\pi = 42.58\text{ MHz/T}$):** $f_0 \approx \mathbf{63.87\text{ MHz}}$ (safe VHF radio; equal-field ratio $\lvert\gamma_e\rvert/\gamma_p \approx 658$: $42.04\text{ GHz}$ vs. $63.87\text{ MHz}$ at $1.50\text{ T}$, or $19.61\text{ GHz}$ vs. $29.80\text{ MHz}$ at $0.70\text{ T}$).

---

## Slide 11: Physics Integrity — Conceptual Animation vs. Exact Spin Matrices
- **Google Flow Clips (`media/flow_videos/`):** Illustrate neutral-beam splitting, coherent path recombination, and gyroscope precession visually.
- **Exact NumPy Solver (`web/lesson_qm_02.html`):** Computes exact $2\times 2$ $e^{-i\omega_0 t Z/2}$ unitarity, tilted half-angle branches $\cos^2(\theta/2) + \sin^2(\theta/2) = 1$, and Ehrenfest precession curves.

---

## Slide 12: Common Pitfalls & Hardware Design Summary
- **Malus Trap:** Spin uses $\theta/2$, light polarizers use $\theta$.
- **Gradient vs. Uniform Field:** Spatial gradients ($\nabla B \neq 0$) split beams into two narrow bands; uniform fields ($B_0\hat{\mathbf{z}}$) precess spins without splitting!
- **Charge Neutrality:** Using neutral $\text{Ag}$ eliminated $q\mathbf{v}\times\mathbf{B}$ Lorentz swamping.

---

## Slide 13: Practice & Bridge to Lesson 2.3 (Schrödinger Equation & Wells)
- **Self-Check Mastery (`lesson_02_stern_gerlach_and_spin.md`):** 4-box SG cascade, exact $\langle\hat{n}\vert\hat{\mathbf{S}}\vert\hat{n}\rangle$ proof, $\lvert +x\rangle$ Robertson edge check, and $60^\circ$-tilted Ramsey clock.
- **Next Lesson (`lesson_qm_03.html`):** Unify wave mechanics and matrix mechanics via the continuous **Time-Dependent Schrödinger Equation** and **Infinite/Finite Potential Wells**!
