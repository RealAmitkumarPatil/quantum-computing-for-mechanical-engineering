# Module 2, Lesson 3: The Schrödinger Equation, Probability Current, Ehrenfest's Theorem & Potential Wells

> **Pedagogy Anchor:** Follows **Ramamurti Shankar's** *Yale PHYS 201 (Lectures 21–24)* progression—extending finite-dimensional bra-ket algebra into continuous wavefunctions $\psi(x,t)$, proving $[\hat{x}, \hat{p}] = i\hbar$ from differential operators, deriving fluid probability conservation $\partial_t\rho + \partial_x J = 0$ and **Ehrenfest's Theorem** ("Newton's law for quantum averages"), and solving standing modes in 1D/2D Infinite and Finite Potential Wells alongside pinned beams and compliant structural foundations.

---

## 0. Warm-Up: Continuous Wavefunctions $\psi(x, t)$ & Differential Operators $\hat{x}, \hat{p}$

In Module 1 and Lesson 2.2, states lived inside finite column vectors $\mathbb{C}^2$ satisfying $\lvert\alpha\rvert^2 + \lvert\beta\rvert^2 = 1$. When a particle moves along a continuous spatial coordinate $x \in (-\infty, +\infty)$, discrete basis labels $0, 1$ generalize to continuous positions $x$, and component sums generalize to spatial integrals over complex **wavefunction** $\psi(x, t)$:

$$P(a \le x \le b,\, t) = \int_a^b \lvert \psi(x, t)\rvert^2\,dx, \qquad \int_{-\infty}^{+\infty} \lvert \psi(x, t)\rvert^2\,dx = 1$$

Here $\rho(x, t) \equiv \lvert\psi(x, t)\rvert^2 = \psi^*(x,t)\psi(x,t)$ has units of probability **density** ($1/\text{length}$, $\text{m}^{-1}$), matching normalized linear mass density in a continuum beam! Similarly, inner products $\langle\phi\vert\psi\rangle$ and observable expectation sandwiches $\langle\hat{A}\rangle$ become spatial integrals:

$$\langle\phi\vert\psi\rangle = \int_{-\infty}^{+\infty} \phi^*(x)\,\psi(x)\,dx, \qquad \langle\hat{A}\rangle = \langle\psi\vert\hat{A}\vert\psi\rangle = \int_{-\infty}^{+\infty} \psi^*(x)\,\bigl(\hat{A}\psi(x)\bigr)\,dx$$

How do position $\hat{x}$ and linear momentum $\hat{p}$ act as linear operators on $\psi(x)$?
- **Position Operator ($\hat{x}$):** Multiply directly by $x$: $(\hat{x}\psi)(x) = x\,\psi(x)$.
- **Momentum Operator ($\hat{p}$):** Differentiate with respect to $x$:
  $$(\hat{p}\psi)(x) = -i\hbar \frac{\partial \psi(x)}{\partial x}$$
  Check why $-i\hbar \frac{\partial}{\partial x}$ makes complete physical sense! Test a single plane wave $\psi_k(x) = e^{ikx}$ carrying de Broglie momentum $p = \hbar k$:
  $$\hat{p}\bigl(e^{ikx}\bigr) = -i\hbar(ik\,e^{ikx}) = (-i^2)\hbar k\,e^{ikx} = \mathbf{+\hbar k\,e^{ikx} = p\,\psi_k(x)}$$
  Plus verify $\hat{p}$ is **Hermitian** ($\langle\phi\vert\hat{p}\psi\rangle = \langle\hat{p}\phi\vert\psi\rangle$) on square-integrable wavefunctions vanishing at $\pm\infty$: integrate by parts cleanly once:
  $$\int_{-\infty}^{+\infty} \phi^*(x)\!\left(-i\hbar\frac{d\psi}{dx}\right)dx = \underbrace{\Bigl[-i\hbar\phi^*\psi\Bigr]_{-\infty}^{+\infty}}_{=\,0} - \int_{-\infty}^{+\infty}\!\left(-i\hbar\frac{d\phi^*}{dx}\right)\psi\,dx = \int_{-\infty}^{+\infty}\!\left(-i\hbar\frac{d\phi}{dx}\right)^*\psi(x)\,dx\;\checkmark$$

> **Worked Example 1 — Three-Line Product-Rule Proof of Canonical Commutator $[\hat{x}, \hat{p}] = i\hbar$:**
> Apply $(\hat{x}\hat{p} - \hat{p}\hat{x})$ to ANY smooth test wavefunction $\psi(x)$:
> 1. **Apply $\hat{p}$ first, then $\hat{x}$:**
>    $$\hat{x}\hat{p}\,\psi(x) = x\!\left(-i\hbar\frac{d\psi}{dx}\right) = -i\hbar x \frac{d\psi}{dx}$$
> 2. **Apply $\hat{x}$ first, then $\hat{p}$ (using Leibniz product rule $\frac{d}{dx}(x\psi) = 1\cdot\psi + x\frac{d\psi}{dx}$):**
>    $$\hat{p}\hat{x}\,\psi(x) = -i\hbar\frac{d}{dx}\bigl(x\,\psi(x)\bigr) = -i\hbar\,\psi(x) - i\hbar x\frac{d\psi}{dx}$$
> 3. **Subtract (notice $-i\hbar x\frac{d\psi}{dx}$ cancels cleanly!):**
>    $$\bigl(\hat{x}\hat{p} - \hat{p}\hat{x}\bigr)\psi(x) = -i\hbar x\frac{d\psi}{dx} - \left(-i\hbar\,\psi(x) - i\hbar x\frac{d\psi}{dx}\right) = \mathbf{+i\hbar\,\psi(x)}$$
> Dropping the arbitrary dummy test function $\psi(x)$ leaves the fundamental canonical quantization law:
> $$\boxed{[\hat{x}, \hat{p}] = i\hbar}$$
> Plugging $[\hat{x}, \hat{p}] = i\hbar$ directly into Module 1's Robertson inequality $\Delta A\,\Delta B \ge \frac{1}{2}\lvert\langle[A,B]\rangle\rvert$ immediately yields $\Delta x\,\Delta p \ge \frac{\hbar}{2}$ for **every** continuous wavefunction in nature!

---

## 1. Time-Dependent Schrödinger Equation, Fluid Continuity & Ehrenfest's Theorem

In classical structural dynamics, Newton's Second Law $\mathbf{F} = m\ddot{\mathbf{x}} = -\nabla V(\mathbf{x})$ steps position and velocity forward deterministically. In wave mechanics (Shankar Lecture 24), total mechanical energy is kinetic plus potential $\hat{H} = \frac{\hat{p}^2}{2m} + V(\hat{x})$. Substituting $\hat{p} = -i\hbar\partial_x$ gives $\hat{p}^2 = -\hbar^2 \frac{\partial^2}{\partial x^2}$, forming the **1D Time-Dependent Schrödinger Equation (TDSE)**:

$$i\hbar \frac{\partial\psi(x,t)}{\partial t} = \left(-\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2} + V(x)\right)\psi(x,t) = \hat{H}\psi(x,t)$$

Look carefully at the PDE structure and compare it directly against continuum transport equations you already know:
- Heat diffusion equation: $\frac{\partial T}{\partial t} = +\alpha \frac{\partial^2 T}{\partial x^2}$ (purely real coefficient $\alpha > 0 \implies$ amplitude decays irreversibly to uniform equilibrium).
- **Schrödinger equation ($V=0$):** $\frac{\partial\psi}{\partial t} = +i\frac{\hbar}{2m}\frac{\partial^2\psi}{\partial x^2}$ — that imaginary factor $i$ turns diffusion into **lossless dispersive oscillation**, rotating phase coherently while conserving total $\int\lvert\psi\rvert^2 dx = 1$ forever!

### 1.1 Exact Derivation of Fluid Probability Continuity ($\partial_t\rho + \partial_x J = 0$)

Let us prove directly from the TDSE that probability acts like a conserved compressible fluid:
1. Multiply the TDSE by $\psi^*$ and subtract $\psi$ times the complex-conjugate TDSE ($-i\hbar\partial_t\psi^* = -\frac{\hbar^2}{2m}\psi^*_{xx} + V\psi^*$ — notice real potential $V(x)\psi^*\psi$ cancels completely!):
   $$i\hbar\left(\psi^*\frac{\partial\psi}{\partial t} + \psi\frac{\partial\psi^*}{\partial t}\right) = -\frac{\hbar^2}{2m}\left(\psi^*\frac{\partial^2\psi}{\partial x^2} - \psi\frac{\partial^2\psi^*}{\partial x^2}\right)$$
2. Recognize the left parenthesis as $\frac{\partial}{\partial t}(\psi^*\psi) = \frac{\partial\rho}{\partial t}$ and the right parenthesis via product rule as $\frac{\partial}{\partial x}\!\left(\psi^*\frac{\partial\psi}{\partial x} - \psi\frac{\partial\psi^*}{\partial x}\right)$. Divide through by $i\hbar$:
   $$\frac{\partial\rho}{\partial t} + \frac{\partial J}{\partial x} = 0, \qquad J(x,t) \equiv \frac{\hbar}{2mi}\left(\psi^*\frac{\partial\psi}{\partial x} - \psi\frac{\partial\psi^*}{\partial x}\right) = \frac{\hbar}{m}\,\text{Im}\!\left(\psi^*(x,t)\frac{\partial\psi(x,t)}{\partial x}\right)$$

Look at the **exact continuum mechanics twin**: 1D compressible fluid mass conservation $\frac{\partial\rho_{\text{fluid}}}{\partial t} + \frac{\partial(\rho_{\text{fluid}} u)}{\partial x} = 0$! Probability **never vanishes in one spot and pops up somewhere else instantaneously**: whenever probability density $\rho$ drops inside any tiny beam element $[x_1, x_2]$, that exact probability flows outward through faces $x_1$ and $x_2$ via flux $J(x,t)$!

### 1.2 Ehrenfest's Theorem: Recovering Newton's Second Law ($F = m\,\frac{d^2\langle x\rangle}{dt^2}$)

Wait: if $\psi(x,t)$ spreads across space like a fluid wave, why do macroscopic baseballs and bridge trusses still obey Newton's $\mathbf{F} = m\mathbf{a}$ cleanly? Differentiate average position $\langle x\rangle = \int x\rho\,dx$ using continuity $\partial_t\rho = -\partial_x J$ and integrate by parts once (boundary terms vanish at $\pm\infty$):

$$\frac{d\langle x\rangle}{dt} = \int_{-\infty}^{+\infty} x\left(-\frac{\partial J}{\partial x}\right)dx = \int_{-\infty}^{+\infty} J(x,t)\,dx = \frac{1}{m}\int_{-\infty}^{+\infty}\psi^*\!\left(-i\hbar\frac{\partial\psi}{\partial x}\right)dx = \frac{\langle \hat{p}\rangle}{m}$$

Now differentiate average momentum $\langle \hat{p}\rangle = \int \psi^*(-i\hbar\partial_x)\psi\,dx$ using TDSE ($i\hbar\partial_t\psi = \hat{H}\psi$): via Module 1's Hermitian commutator identity $\frac{d}{dt}\langle\hat{A}\rangle = \frac{i}{\hbar}\langle[\hat{H}, \hat{A}]\rangle$, evaluating $[\hat{H}, \hat{p}] = [V(\hat{x}), -i\hbar\partial_x] = i\hbar\frac{dV}{dx}$ gives:

$$\boxed{\frac{d\langle\hat{x}\rangle}{dt} = \frac{\langle\hat{p}\rangle}{m}, \qquad \frac{d\langle\hat{p}\rangle}{dt} = \left\langle -\frac{dV(\hat{x})}{dx}\right\rangle = \langle F(\hat{x})\rangle}$$

That pair is **Ehrenfest's Theorem**: the centroid of a localized narrow wavepacket ($\langle F(\hat{x})\rangle \approx F(\langle\hat{x}\rangle)$) **follows Newton's Second Law identically**! Quantum departures appear ONLY when wavepacket width spans regions where curvature $V''(x)$ changes rapidly—like tiny atomic wells and sharp potential barriers!

---

## 2. Separation of Variables $\to$ TISE & Two-Mode Quantum Sloshing ($J \neq 0$)

Try a standing-wave product solution $\psi(x,t) = \phi(x)\,T(t)$. Dividing the TDSE by $\phi(x)T(t)$ equates a pure function of time $t$ to a pure function of position $x$, forcing both to equal a real separation constant **energy $E$**:
- **Time clock:** $i\hbar\frac{dT}{dt} = E\,T(t) \implies T(t) = e^{-iEt/\hbar}$ (a unit-modulus clock on the complex unit circle!).
- **Space eigenvalue ODE — Time-Independent Schrödinger Equation (TISE):**
  $$-\frac{\hbar^2}{2m}\frac{d^2\phi(x)}{dx^2} + V(x)\phi(x) = E\,\phi(x)$$

Notice two profoundly different behaviors:
1. **Single Energy Eigenstate ($\psi_n(x,t) = \phi_n(x)e^{-iE_n t/\hbar}$):** Look at $\rho_n(x,t) = \lvert\phi_n(x)e^{-iE_n t/\hbar}\rvert^2 = \lvert\phi_n(x)\rvert^2$. Every point's time phase cancels! Furthermore, for any real spatial bound-state mode $\phi_n(x)$, $\text{Im}(\phi_n^* \phi_n') = 0$, making **probability current $J_n(x,t) \equiv 0$ everywhere**. Hence physicists call $\psi_n$ a **stationary state**—its probability cloud stands frozen forever!
2. **Two-Mode Superposition ($\phi_1 + \phi_2$):** Prepare a linear combination of two bound states $E_2 \neq E_1$:
   $$\psi(x,t) = c_1\phi_1(x)e^{-iE_1 t/\hbar} + c_2\phi_2(x)e^{-iE_2 t/\hbar}$$
   Now compute density $\rho(x,t) = |\psi(x,t)|^2$ (assuming real modes $\phi_1, \phi_2$ and real weights $c_1, c_2$):
   $$\rho(x,t) = c_1^2\phi_1^2(x) + c_2^2\phi_2^2(x) + 2c_1 c_2 \phi_1(x)\phi_2(x)\cos\!\left(\frac{E_2 - E_1}{\hbar}t\right)$$
   Look at that cross-term: because $\phi_1(x)$ is symmetric across box center while $\phi_2(x)$ switches sign (positive on left, negative on right), $\rho(x,t)$ and centroid $\langle x(t)\rangle$ **slosh back and forth cyclically at Bohr transition beat frequency $\omega_{21} = \frac{E_2 - E_1}{\hbar}$**, driven by live oscillating probability current $J(x,t) \neq 0$ across the center plane!

> **Worked Example 2 — Exact Sloshing Current at Box Center $x = L/2$ ($\psi = \frac{1}{\sqrt{2}}(\phi_1 + \phi_2)$):**
> Take real infinite-well modes $\phi_1(x) = \sqrt{\frac{2}{L}}\sin\frac{\pi x}{L}$ and $\phi_2(x) = \sqrt{\frac{2}{L}}\sin\frac{2\pi x}{L}$ ($\phi_1(L/2) = \sqrt{\frac{2}{L}}$, $\phi_1'(L/2) = 0$; while $\phi_2(L/2) = 0$, $\phi_2'(L/2) = -\frac{2\pi}{L}\sqrt{\frac{2}{L}}$). Evaluate $J(L/2, t) = \frac{\hbar}{m}\,\text{Im}(\psi^*\psi')$ directly at the midpoint $x = L/2$:
> $$\psi(L/2, t) = \frac{1}{\sqrt{2}}\sqrt{\frac{2}{L}}\,e^{-iE_1 t/\hbar}, \qquad \psi'(L/2, t) = \frac{1}{\sqrt{2}}\left(-\frac{2\pi}{L}\sqrt{\frac{2}{L}}\right)e^{-iE_2 t/\hbar}$$
> $$\psi^*\psi' = -\frac{2\pi}{L^2} e^{-i\omega_{21} t} \implies J\!\left(\frac{L}{2}, t\right) = \frac{\hbar}{m}\,\text{Im}\!\left(-\frac{2\pi}{L^2}(\cos\omega_{21}t - i\sin\omega_{21}t)\right) = \mathbf{+\frac{2\pi\hbar}{m L^2}\sin(\omega_{21} t)}$$
> Half-cycle by half-cycle, fluid probability sloshes rightward ($J > 0$ while $\sin\omega_{21}t > 0$), pauses at turn-around ($\omega_{21}t = \pi$), and surges back leftward ($J < 0$)!

<!-- FLOW_VISUAL: Probability Current and Two-Mode Quantum Sloshing | Duration: 8s | Conceptual visualization showing a frozen stationary n=1 probability density beside a superposed n=1+2 state sloshing back and forth at beat frequency (E2-E1)/hbar with flowing probability current arrows J -->

---

## 3. 1D & 2D Infinite Square Wells ($\phi_n, E_n$) vs. Pinned Beams & Membranes

Confine a particle of mass $m$ between infinitely stiff walls at $x = 0$ and $x = L$ ($V(x) = 0$ on $0 < x < L$, $V(x) = \infty$ outside). Infinite wall potential forces the wavefunction strictly to zero outside, enforcing pinned Dirichlet boundary conditions $\phi(0) = \phi(L) = 0$.

Inside $0 < x < L$, rewrite the TISE ($\phi'' = -\frac{2mE}{\hbar^2}\phi$) using wavenumber $k \equiv \frac{\sqrt{2mE}}{\hbar}$:

$$\frac{d^2\phi}{dx^2} + k^2\phi(x) = 0 \implies \phi(x) = A\sin(kx) + B\cos(kx)$$

Now impose BOTH structural boundary conditions cleanly:
1. **Left wall $\phi(0) = 0$:** $\phi(0) = A(0) + B(1) = 0 \implies B = 0$, leaving $\phi(x) = A\sin(kx)$.
2. **Right wall $\phi(L) = 0$:** $A\sin(kL) = 0$. Picking $A = 0$ yields the trivial dead solution $\phi \equiv 0$ (zero probability anywhere!), so nature forces $\sin(kL) = 0 \implies k_n L = n\pi$ ($n = 1, 2, 3, \dots$).
3. **Normalize $\int_0^L A^2\sin^2(n\pi x/L)\,dx = A^2 \frac{L}{2} = 1 \implies A = \sqrt{\frac{2}{L}}$:**

$$\phi_n(x) = \sqrt{\frac{2}{L}}\sin\!\left(\frac{n\pi x}{L}\right), \qquad E_n = \frac{\hbar^2 k_n^2}{2m} = \frac{n^2\pi^2\hbar^2}{2m L^2} = n^2 E_1 \qquad (n = 1, 2, 3, \dots)$$

| Structural Mechanics vs. Quantum Mechanics | Spatial Boundary ODE | Eigenmode Shape | Spectrum Scaling |
| :--- | :--- | :--- | :--- |
| Pinned taut guitar string (tension $T$, density $\mu$) | $y''(x) + (\omega/c)^2 y = 0$, $y(0)=y(L)=0$ | $\sin(n\pi x/L)$ ($n-1$ internal nodes) | Linear harmonics $\omega_n = n\,\omega_1$ ($1:2:3:4$) |
| Pinned Euler–Bernoulli beam ($EI$, density $\rho A$) | $y''''(x) - \beta^4 y = 0$ ($y = y'' = 0$ at ends) | $\sin(n\pi x/L)$ | Quadratic $\omega_n = n^2\omega_1$ ($1:4:9:16$) |
| **1D Infinite Quantum Well** | **$\phi''(x) + k^2\phi = 0$, $\phi(0)=\phi(L)=0$** | **$\sqrt{\frac{2}{L}}\sin(n\pi x/L)$** | **Quadratic $E_n = n^2 E_1$ ($1:4:9:16$)** |

**Check Two Crucial Physical Takeaways:**
1. **Unavoidable Zero-Point Confinement Energy ($E_1 > 0$):** Because $n = 0$ collapses $\phi_0 \equiv 0$, the lowest energy state is $n = 1$ with $E_1 = \frac{\pi^2\hbar^2}{2m L^2} > 0$. Notice how closely this matches Heisenberg uncertainty: confining to width $\Delta x \sim L$ forces $\Delta p \gtrsim \hbar/L$, giving kinetic energy $\frac{(\Delta p)^2}{2m} \sim \frac{\hbar^2}{m L^2}$!
2. **Exact Orthonormality ($\int_0^L \phi_m\phi_n dx = \delta_{mn}$):** Just like mass-orthonormal FEA mode shapes $\boldsymbol{\phi}_m^T\mathbf{M}\boldsymbol{\phi}_n = \delta_{mn}$, distinct quantum modes sit $90^\circ$ perpendicular in $L^2[0, L]$ Hilbert space!

> **Worked Example 3 — Exact Center-Half Probability & 2D Square Plate Degeneracy:**
> 1. **Ground-state ($n=1$) probability inside central half $[L/4,\, 3L/4]$:** Using $\sin^2 u = \frac{1 - \cos(2u)}{2}$:
>    $$P\!\left(\frac{L}{4} \le x \le \frac{3L}{4}\right) = \frac{2}{L}\int_{L/4}^{3L/4}\sin^2\!\left(\frac{\pi x}{L}\right)dx = \frac{1}{L}\left[x - \frac{L}{2\pi}\sin\!\left(\frac{2\pi x}{L}\right)\right]_{L/4}^{3L/4}$$
>    $$= \frac{1}{L}\!\left[\left(\frac{3L}{4} - \frac{L}{2\pi}(-1)\right) - \left(\frac{L}{4} - \frac{L}{2\pi}(+1)\right)\right] = \frac{1}{2} + \frac{1}{\pi} \approx \mathbf{81.83\%}$$
>    Whereas a classical particle bouncing back and forth spends uniform time everywhere ($50\%$), the quantum ground state piles up smoothly at the antinode $x = L/2$ ($81.83\%$)! Check $n = 100$: integrating over $50$ rapid sine oscillations averages cleanly back to **$\mathbf{50.0\%}$** (Bohr's Correspondence Principle!).
> 2. **2D Square Quantum Box / Pinned Square Plate ($0 \le x, y \le L$):**
>    By separation $\phi_{n_x,n_y}(x,y) = \phi_{n_x}(x)\phi_{n_y}(y)$, total energy adds quadratically:
>    $$E_{n_x, n_y} = E_1\bigl(n_x^2 + n_y^2\bigr)$$
>    - Ground mode $(1,1)$: $E_{1,1} = 2 E_1$ (unique, non-degenerate).
>    - **First excited level:** BOTH $(2,1)$ and $(1,2)$ give $2^2 + 1^2 = 1^2 + 2^2 = \mathbf{5 E_1}$ (**2-fold symmetry degeneracy**—identical to degenerate $(2,1)$ and $(1,2)$ Chladni vibration patterns on a square aluminum plate!).
>    - **Even accidental degeneracy:** $(5,5)$ gives $50 E_1$, AND $(7,1)$ and $(1,7)$ ALSO give $7^2 + 1^2 = 50 E_1$ (**3-fold** degenerate)! Notice how higher spatial dimension automatically introduces degenerate eigenspaces!

<!-- FLOW_VISUAL: Infinite Square Well Modes vs Vibrating String | Duration: 8s | Conceptual visualization pairing a pinned mechanical string in harmonics n=1, 2, 3 beside an infinite potential well showing standing wavefunctions phi_n, nodes, and quadratic 1:4:9 energy rungs -->

---

## 4. Finite Potential Well: Evanescent Barrier Penetration & Transcendental Eigenvalues

Real nanoscale quantum wells (such as an $8\text{ nm}$ GaAs semiconductor layer sandwiched between AlGaAs barrier walls in a quantum-well laser) have **finite** wall height $V_0 > 0$, not infinite walls! Center coordinates at $x = 0$ with half-width $a$ ($L = 2a$ total width):
- **Inside well ($\lvert x\rvert \le a$, $V = 0$, $0 < E < V_0$):** TISE gives oscillatory modes with wavenumber $k = \frac{\sqrt{2mE}}{\hbar}$:
  $$\phi_{\text{in}}(x) = A\cos(kx) \quad (\text{even modes}) \qquad \text{or} \qquad B\sin(kx) \quad (\text{odd modes})$$
- **Inside classically forbidden walls ($\lvert x\rvert > a$, $V = V_0 > E$):** Kinetic term $E - V_0 < 0$ flips curvature sign cleanly:
  $$\frac{d^2\phi}{dx^2} = +\kappa^2\phi(x), \qquad \kappa \equiv \frac{\sqrt{2m(V_0 - E)}}{\hbar} > 0$$
  To stay normalizable ($\int_{-\infty}^{+\infty}\lvert\phi\rvert^2 dx = 1$), reject growing exponentials $e^{+\kappa\lvert x\rvert}$ and retain ONLY **evanescent decaying tails**:
  $$\phi_{\text{wall}}(x) = C\,e^{-\kappa \lvert x\rvert} \neq 0$$

### Matching $\phi$ and $\phi'$ Smoothly at $x = a$ (Why $E_{1,\text{finite}} < E_{1,\text{infinite}}$!)

Why must **both** $\phi(x)$ AND its first derivative $\phi'(x)$ be continuous across finite steps $x = \pm a$? Because integrating $-\frac{\hbar^2}{2m}\phi'' = (E - V)\phi$ across $[a-\epsilon, a+\epsilon]$ gives $\phi'(a^+) - \phi'(a^-) = -\frac{2m}{\hbar^2}\int_{a-\epsilon}^{a+\epsilon}(E-V)\phi\,dx \to 0$ whenever step $V_0$ is finite! (Only infinite walls allow a kink in $\phi'$!)

Check the **even-parity bound modes** ($\phi_{\text{in}}(x) = A\cos(kx)$, $\phi_{\text{out}}(x) = C e^{-\kappa x}$ for $x > a$): divide continuity of slope $-k A\sin(ka) = -\kappa C e^{-\kappa a}$ by continuity of value $A\cos(ka) = C e^{-\kappa a}$:

$$k\tan(ka) = \kappa \quad \Longleftrightarrow \quad \boxed{u\tan(u) = \sqrt{z_0^2 - u^2}} \qquad \text{(even modes)}$$

$$(u\,(-\cot u) = \sqrt{z_0^2 - u^2} \quad \text{for odd modes})$$

where we defined dimensionless wavenumber $u \equiv ka \in (0, z_0)$ and dimensionless **well-strength parameter** $z_0 \equiv \frac{a}{\hbar}\sqrt{2m V_0}$ (checking $k^2 a^2 + \kappa^2 a^2 = \frac{2ma^2}{\hbar^2}(E + (V_0 - E)) = z_0^2$!).

Look what engineering insights drop out immediately from $u\tan u = \sqrt{z_0^2 - u^2}$:
1. **Always At Least ONE Bound State in 1D:** Near $u \to 0^+$, left side $u\tan u \to 0$ while right side $\sqrt{z_0^2 - u^2} \to z_0 > 0$, rising monotonically until diverging at $u = \pi/2$. Thus curves **always intersect at least once inside $0 < u_1 < \frac{\pi}{2}$**, no matter how shallow $V_0$ is!
2. **Ground Energy Drops Strictly Below Infinite Well ($E_{1,\text{finite}} < E_{1,\text{inf}}$):** In an infinite well ($z_0 \to \infty$), $u_1 = \frac{\pi}{2}$ ($k_1(2a) = \pi$). In ANY finite well, the evanescent exponential bleed pushes the turning point outward into the walls, stretching effective wavelength and locking $u_1 < \frac{\pi}{2}$, guaranteeing **$E_{1,\text{finite}} = \left(\frac{u_1}{\pi/2}\right)^2 E_{1,\text{inf}} < E_{1,\text{inf}}$**!
   *(Mechanical twin: clamping a cantilevered or simply supported beam inside compliant elastomer/spring sockets instead of infinitely rigid walls lengthens its effective flexural span and **lowers** its fundamental natural frequency!)*
3. **Exact Bound-State Count:** Every odd/even branch adds a new crossing every $\pi/2$ step in $z_0$, giving total number of bound levels **$N_{\text{bound}} = \left\lceil \frac{2 z_0}{\pi} \right\rceil$**.

> **Worked Example 4 — Solving a Finite Semiconductor Quantum Well ($z_0 = 2.0$):**
> Suppose an electron sits in a symmetric well of dimensionless strength $z_0 = \frac{a}{\hbar}\sqrt{2m V_0} = 2.0$ (where full infinite-well ground energy corresponds to $u = \pi/2 \approx 1.5708$, so $V_0 = z_0^2\frac{\hbar^2}{2ma^2} = \left(\frac{2.0}{\pi/2}\right)^2 E_{1,\text{inf}} \approx 1.621\, E_{1,\text{inf}}$).
> 1. **Total bound states:** $\frac{2 z_0}{\pi} = \frac{4.0}{3.1416} \approx 1.273 \implies \lceil 1.273 \rceil = \mathbf{2}$ bound states (1 even ground mode $n=1$ in $(0, \pi/2)$ and 1 odd excited mode $n=2$ in $(\pi/2, \pi)$, since $\pi/2 \approx 1.5708 < 2.0 < \pi$).
> 2. **Solve even ground mode $u_1\tan(u_1) = \sqrt{4 - u_1^2}$ iteratively:**
>    - Try $u = 1.00$: LHS $= 1.00\tan(1.00) = 1.5574$, RHS $= \sqrt{3} = 1.7321$ (LHS too small).
>    - Try $u = 1.03$: LHS $= 1.03(1.6652) = 1.715$, RHS $= \sqrt{4 - 1.0609} = 1.7144 \approx 1.715$!
>    Exact root: **$u_1 \approx 1.0299\text{ rad}$** ($< \pi/2 = 1.5708$!).
> 3. **Fractional energy reduction & wall penetration length:**
>    $$\frac{E_1}{V_0} = \left(\frac{u_1}{z_0}\right)^2 = \left(\frac{1.0299}{2.0}\right)^2 \approx \mathbf{26.5\%\text{ of wall height}}$$
>    Compared against the infinite-well floor: $\frac{E_{1,\text{finite}}}{E_{1,\text{inf}}} = \left(\frac{1.0299}{\pi/2}\right)^2 \approx \mathbf{43.0\%}$—letting tails leak into finite walls slashed zero-point confinement energy by more than half! Notice decay parameter $\kappa a = \sqrt{4 - 1.0299^2} \approx 1.714 \implies \text{penetration depth } 1/\kappa \approx \mathbf{0.58\,a}$ into the classically forbidden semiconductor cladding!

<!-- FLOW_VISUAL: Finite Well Evanescent Tails Inside Walls | Duration: 8s | Conceptual visualization contrasting a pinned zero-at-wall infinite box wavefunction against a finite well where exponential evanescent tails bleed softly into both shaded potential walls -->

---

## 5. Physics Integrity & Simulation Boundaries

- **Conceptual Visualizations (`media/flow_videos/` & Google Flow tags):** Stylized animations contrast static single-eigenstate clouds against two-mode sloshing and highlight exponential wall bleed—no real-time grid integrator drives video pixel colors.
- **Exact Numerical Solvers (`projects/project_01b_quantum_mechanics_waves_and_spin/` & `web/lesson_qm_03.html`):** All infinite-well and finite-well eigenenergies $E_n$, bound eigenstates $\phi_n(x)$, continuity current traces $J(x,t)$, and finite-well wall-leakage fractions are computed using an exact SciPy symmetric tridiagonal second-difference Hamiltonian matrix solver (`spsolve`/`eigh`) verifying $\int|\phi_n|^2 dx = 1$ and $\partial_t\rho + \partial_x J = 0$.

---

## 6. Formula & Concept Quick-Reference Cheat Sheet

| Concept / Equation | Exact Formula | Domain / Units | Structural & Fluid Twin |
| :--- | :--- | :--- | :--- |
| Position & momentum operators | $\hat{x}\psi = x\psi$, $\hat{p}\psi = -i\hbar\frac{\partial\psi}{\partial x}$ | Hermitian on $L^2(\mathbb{R})$ | Coordinate multiplication & spatial derivative |
| Canonical commutator | $[\hat{x}, \hat{p}] = i\hbar$ | Forces $\Delta x\,\Delta p \ge \hbar/2$ | Weak-form product-rule integration term |
| 1D TDSE | $i\hbar\frac{\partial\psi}{\partial t} = \left(-\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2}+V(x)\right)\psi$ | Complex PDE | Conservative dispersive beam/wave analog |
| Fluid probability continuity | $\frac{\partial\rho}{\partial t} + \frac{\partial J}{\partial x} = 0$, $J = \frac{\hbar}{m}\text{Im}(\psi^*\psi_x)$ | $\rho=\lvert\psi\rvert^2$ ($\text{m}^{-1}$), $J$ ($\text{s}^{-1}$) | 1D fluid mass balance $\partial_t\rho + \partial_x(\rho u) = 0$ |
| Ehrenfest's Theorem | $\frac{d\langle x\rangle}{dt} = \frac{\langle p\rangle}{m}$, $\frac{d\langle p\rangle}{dt} = \langle -\frac{dV}{dx}\rangle$ | Exact expectation laws | Newton's Second Law for packet centroids |
| 1D infinite well $[0, L]$ | $\phi_n = \sqrt{\frac{2}{L}}\sin\frac{n\pi x}{L}$, $E_n = \frac{n^2\pi^2\hbar^2}{2mL^2}$ | $n = 1, 2, 3, \dots$ ($E_n \propto n^2$) | Pinned taut string shapes / beam $\omega_n \propto n^2$ |
| 2D square box $[0, L]^2$ | $E_{n_x,n_y} = E_1(n_x^2 + n_y^2)$ | Symmetry degeneracies $(2,1),(1,2)$ | Square Chladni vibration plate modes |
| Finite well ($z_0 = \frac{a}{\hbar}\sqrt{2mV_0}$) | $\phi_{\text{wall}}\propto e^{-\kappa\lvert x\rvert}$, $u\tan u = \sqrt{z_0^2-u^2}$ | $N_{\text{bound}} = \lceil 2 z_0 / \pi \rceil$ | Compliant spring-mounted vibrating beam |

---

## 7. Common Misconceptions & Engineering Pitfalls

| Misconception | Why It Fails | Correct Quantum Principle |
| :--- | :--- | :--- |
| *"A stationary state means the particle sits motionless at $E_1 = 0$."* | $n=0$ gives $\psi \equiv 0$; $n=1$ has nonzero zero-point kinetic curvature $\frac{\hbar^2\pi^2}{2mL^2}$. | "Stationary" means **probability density $\lvert\psi_n\rvert^2$ does not vary in time** ($J=0$), NOT zero kinetic energy! |
| *"A particle in a finite well stops abruptly at $x = \pm a$ because $E < V_0$."* | Forcing $\phi(\pm a) = 0$ creates a kink in $\phi'$ implying infinite step potential energy. | Smooth continuity of $\phi$ and $\phi'$ produces non-zero exponential tails $\propto e^{-\kappa\lvert x\rvert}$ inside walls. |
| *"Infinite-well probability in the middle half $[L/4, 3L/4]$ is always $50\%$."* | Classical uniform motion gives $50\%$; quantum $n=1$ peaks sharply at $L/2$ yielding $81.83\%$. | Only in high quantum numbers ($n \gg 1$) do rapid oscillations average back toward the classical $50\%$ limit. |
| *"The finite well raises ground energy $E_1$ compared to a rigid box."* | Walls soften confinement, stretching effective wavelength longer ($\lambda_{\text{finite}} > 2L$). | Longer wavelength lowers wavenumber $k$ and **reduces** confinement kinetic energy: $E_{1,\text{finite}} < E_{1,\text{inf}}$. |

---

## 8. Self-Check Practice Problems (Worked Step-by-Step)

### Problem 1 — Probability Current of a Traveling Plane Wave vs. Standing Cosine
Evaluate exact probability density $\rho(x,t)$ and probability current $J(x,t) = \frac{\hbar}{m}\,\text{Im}(\psi^*\frac{\partial\psi}{\partial x})$ for two unnormalized wavefunctions on free space:
1. A pure rightward traveling wave $\psi_{\text{trav}}(x,t) = A e^{i(kx - \omega t)}$ ($A \in \mathbb{R}$).
2. An equal standing wave $\psi_{\text{stand}}(x,t) = 2A\cos(kx)\,e^{-i\omega t} = A\bigl(e^{ikx} + e^{-ikx}\bigr)e^{-i\omega t}$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Rightward traveling wave:**
   - Density: $\rho(x,t) = \lvert A e^{i(kx-\omega t)}\rvert^2 = \mathbf{A^2}$.
   - Derivative: $\frac{\partial\psi_{\text{trav}}}{\partial x} = i k A e^{i(kx-\omega t)} = i k \psi_{\text{trav}}$.
   - Current:
     $$J_{\text{trav}} = \frac{\hbar}{m}\,\text{Im}\!\bigl(\psi_{\text{trav}}^*\,(i k \psi_{\text{trav}})\bigr) = \frac{\hbar}{m}\,\text{Im}\bigl(i k A^2\bigr) = A^2 \frac{\hbar k}{m} = \mathbf{\rho\, v_{\text{classical}}}$$
     Matches classical fluid mass flux $\rho u$ identically!
2. **Standing cosine wave ($\psi = 2A\cos(kx) e^{-i\omega t}$):**
   - Spatial derivative: $\frac{\partial\psi_{\text{stand}}}{\partial x} = -2k A\sin(kx) e^{-i\omega t}$.
   - Product $\psi^*\psi_x = -4 k A^2 \cos(kx)\sin(kx)\,e^{+i\omega t}e^{-i\omega t} = -2kA^2\sin(2kx)$ — purely **real**!
   - Therefore $\text{Im}(\psi^*\psi_x) = \mathbf{0} \implies J_{\text{stand}}(x,t) \equiv \mathbf{0}$ everywhere! Physically, equal $+k$ and $-k$ probability streams cancel identically at every plane!

</details>

---

### Problem 2 — Infinite Well Superposition Sloshing & Node Expectation Value
An electron in an infinite square well $[0, L]$ starts at $t = 0$ in an equal superposition of $n=1$ and $n=2$ eigenstates:
$$\psi(x, 0) = \frac{1}{\sqrt{2}}\phi_1(x) + \frac{1}{\sqrt{2}}\phi_2(x)$$
1. Check total normalization $\int_0^L \lvert\psi(x,t)\rvert^2 dx = 1$ for all $t \ge 0$.
2. Compute mean energy $\langle \hat{H}\rangle$ in multiples of ground energy $E_1 = \frac{\pi^2\hbar^2}{2mL^2}$.
3. Using the exact infinite-well integral $\int_0^L x\,\phi_1(x)\phi_2(x)\,dx = -\frac{16 L}{9\pi^2}$, write $\langle x(t)\rangle$ as a function of time $t$ and state the shortest time $t_{\text{rev}}$ required for the particle to slosh cleanly to the opposite side of the box!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Time-evolved state & normalization:**
   $$\psi(x,t) = \frac{1}{\sqrt{2}}\phi_1(x)e^{-iE_1 t/\hbar} + \frac{1}{\sqrt{2}}\phi_2(x)e^{-iE_2 t/\hbar}$$
   By orthonormality $\int_0^L \phi_m\phi_n dx = \delta_{mn}$:
   $$\int_0^L \lvert\psi(x,t)\rvert^2 dx = \frac{1}{2}(1) + \frac{1}{2}(1) + 0 = \mathbf{1}\;\checkmark$$
2. **Expectation energy (time-independent!):** With $E_1 = 1\cdot E_1$ and $E_2 = 2^2 E_1 = 4 E_1$:
   $$\langle\hat{H}\rangle = P_1 E_1 + P_2 E_2 = \frac{1}{2}E_1 + \frac{1}{2}(4E_1) = \mathbf{2.5\,E_1}$$
3. **Centroid oscillation $\langle x(t)\rangle$:** By symmetry around $x = L/2$, $\int_0^L x\phi_1^2 dx = \frac{L}{2}$ and $\int_0^L x\phi_2^2 dx = \frac{L}{2}$. Thus:
   $$\langle x(t)\rangle = \frac{1}{2}\left(\frac{L}{2}\right) + \frac{1}{2}\left(\frac{L}{2}\right) + 2\left(\frac{1}{2}\right)\left(-\frac{16L}{9\pi^2}\right)\cos\!\left(\frac{E_2 - E_1}{\hbar}t\right) = \mathbf{\frac{L}{2} - \frac{16L}{9\pi^2}\cos\!\left(\frac{3 E_1 t}{\hbar}\right)}$$
   At $t = 0$, $\langle x(0)\rangle \approx (0.5 - 0.1801)L = 0.320 L$ (bunched on the **left** half!). Wait a half-beat $\omega_{21}t_{\text{rev}} = \pi \implies t_{\text{rev}} = \mathbf{\frac{\pi\hbar}{3 E_1}}$, where $\cos(\pi) = -1$ swings centroid smoothly across center to $(0.5 + 0.1801)L = \mathbf{0.680 L}$ on the **right** half!

</details>

---

### Problem 3 — Checking Ehrenfest's Theorem for a Harmonic Potential $V(x) = \frac{1}{2}m\omega^2 x^2$
Show algebraically using $[\hat{H}, \hat{x}]$ and $[\hat{H}, \hat{p}]$ (with $\hat{H} = \frac{\hat{p}^2}{2m} + V(\hat{x})$) that for ANY normalized 1D wavefunction $\psi(x,t)$:
1. $\frac{d\langle\hat{x}\rangle}{dt} = \frac{\langle\hat{p}\rangle}{m}$
2. $\frac{d\langle\hat{p}\rangle}{dt} = \langle -\frac{dV}{dx}\rangle = -m\omega^2 \langle\hat{x}\rangle$ for a harmonic spring, proving $\langle\hat{x}(t)\rangle$ oscillates at exact classical frequency $\omega$ regardless of packet shape!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Evaluate $[\hat{H}, \hat{x}]$ using $[A^2, B] = A[A,B] + [A,B]A$ and $[\hat{p}, \hat{x}] = -i\hbar$:**
   Notice $[V(\hat{x}), \hat{x}] = 0$ because functions of $x$ commute. Thus:
   $$[\hat{H}, \hat{x}] = \frac{1}{2m}[\hat{p}^2, \hat{x}] = \frac{1}{2m}\bigl(\hat{p}[\hat{p},\hat{x}] + [\hat{p},\hat{x}]\hat{p}\bigr) = \frac{-2i\hbar\hat{p}}{2m} = -\frac{i\hbar}{m}\hat{p}$$
   Plug into Heisenberg's expectation equation $\frac{d\langle\hat{A}\rangle}{dt} = \frac{i}{\hbar}\langle[\hat{H}, \hat{A}]\rangle$:
   $$\frac{d\langle\hat{x}\rangle}{dt} = \frac{i}{\hbar}\left(-\frac{i\hbar}{m}\langle\hat{p}\rangle\right) = \mathbf{+\frac{\langle\hat{p}\rangle}{m}}\;\checkmark$$
2. **Evaluate $[\hat{H}, \hat{p}]$:** Now $[\hat{p}^2, \hat{p}] = 0$, leaving $[V(\hat{x}), \hat{p}]$ acting on test function $f(x)$:
   $$\bigl(V\hat{p} - \hat{p}V\bigr)f = V(-i\hbar f') - (-i\hbar)(V f)' = -i\hbar V f' + i\hbar V' f + i\hbar V f' = +i\hbar V'(x) f(x)$$
   Therefore $[\hat{H}, \hat{p}] = +i\hbar \frac{dV}{dx}$, giving:
   $$\frac{d\langle\hat{p}\rangle}{dt} = \frac{i}{\hbar}\left(+i\hbar\left\langle\frac{dV}{dx}\right\rangle\right) = \mathbf{\left\langle -\frac{dV}{dx}\right\rangle}\;\checkmark$$
   For a linear spring $V(x) = \frac{1}{2}m\omega^2 x^2$, $-\frac{dV}{dx} = -m\omega^2 x$, so $\frac{d^2\langle\hat{x}\rangle}{dt^2} = -\omega^2\langle\hat{x}\rangle$ **EXACTLY** for every quantum state (coherent wavepackets, squeezed states, even high-$n$ superpositions)!

</details>

---

### Problem 4 — Counting Bound States in a Finite Quantum Well & Wall Tunneling Tail Fraction
An electron sits inside a GaAs/AlGaAs semiconductor quantum well of total width $2a = 10.0\text{ nm}$ ($a = 5.0\text{ nm}$) and barrier step height $V_0 = 0.30\text{ eV}$ ($m_{\text{eff}} = 0.067\,m_e$, typical electron effective mass inside GaAs!). *(Use $\frac{\hbar^2}{2 m_e} = 0.03810\text{ eV}\cdot\text{nm}^2$, so $\frac{\hbar^2}{2 m_{\text{eff}}} = \frac{0.03810}{0.067} \approx 0.5687\text{ eV}\cdot\text{nm}^2$.)*
1. Compute the characteristic infinite-well parameter scale $\frac{\hbar^2}{2 m_{\text{eff}} a^2}$ in $\text{eV}$.
2. Compute dimensionless well strength $z_0 = a\sqrt{\frac{2 m_{\text{eff}} V_0}{\hbar^2}}$, and determine how many bound states ($N_{\text{bound}} = \lceil 2 z_0/\pi \rceil$) exist inside this quantum well!
3. If the ground state sits near $u_1 = k_1 a \approx 1.25\text{ rad}$ (solve/check $u_1\tan u_1$ vs $\sqrt{z_0^2 - u_1^2}$!), calculate $E_1$ in $\text{meV}$ and decay depth $1/\kappa_1$ into the AlGaAs cladding in nanometers!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Characteristic confinement energy scale:** With $a = 5.0\text{ nm}$ ($a^2 = 25.0\text{ nm}^2$):
   $$E_a \equiv \frac{\hbar^2}{2 m_{\text{eff}} a^2} = \frac{0.5687\text{ eV}\cdot\text{nm}^2}{25.0\text{ nm}^2} \approx \mathbf{0.02275\text{ eV} = 22.75\text{ meV}}$$
   *(Note: an infinite well of width $2a$ would have ground energy $\left(\frac{\pi}{2}\right)^2 E_a \approx 2.467 \times 22.75 \approx 56.1\text{ meV}$.)*
2. **Well strength & bound-state count:**
   $$z_0 = \sqrt{\frac{V_0}{E_a}} = \sqrt{\frac{0.300\text{ eV}}{0.02275\text{ eV}}} \approx \sqrt{13.19} \approx \mathbf{3.632}$$
   Check count: $\frac{2 z_0}{\pi} = \frac{7.264}{3.1416} \approx 2.312 \implies \lceil 2.312\rceil = \mathbf{3}$ bound states ($n=1$ even, $n=2$ odd, $n=3$ even)!
3. **Ground-state root check & evanescent wall penetration:**
   Check $u = 1.24$: LHS $= 1.24\tan(1.24) = 1.24(2.912) = 3.61$; RHS $= \sqrt{13.19 - 1.538} = \sqrt{11.65} = 3.41$ (slightly past root). Try $u_1 = \mathbf{1.225\text{ rad}}$: LHS $= 1.225\tan(1.225) = 1.225(2.779) = \mathbf{3.404}$; RHS $= \sqrt{13.19 - 1.501} = \mathbf{3.419} \approx 3.41$ (root $u_1 \approx 1.226\text{ rad}$)!
   - Ground energy: $E_1 = u_1^2\,E_a = (1.226)^2 (22.75\text{ meV}) \approx \mathbf{34.2\text{ meV}}$ (significantly below the $56.1\text{ meV}$ rigid-wall floor!).
   - Decay depth into barrier: $\kappa_1 a = \sqrt{z_0^2 - u_1^2} \approx 3.418 \implies \frac{1}{\kappa_1} = \frac{5.0\text{ nm}}{3.418} \approx \mathbf{1.46\text{ nm}}$—the electron wavefunction penetrates over a full nanometer inside the solid barrier wall! That evanescent overlap enables **quantum cascade lasers** and **tunneling diodes** when adjacent wells lie $2\text{--}3\text{ nm}$ apart!

</details>

---

## 9. Summary & Bridge Forward to Lesson 2.4 (Tunneling, Harmonic Oscillator & Qubits)
- **Wave Mechanics PDE:** Replacing $(\hat{x}, \hat{p}) \to (x, -i\hbar\partial_x)$ builds $[\hat{x}, \hat{p}] = i\hbar$ and turns $E = p^2/2m + V$ into the TDSE, enforcing exact probability conservation $\partial_t\rho + \partial_x J = 0$ and Ehrenfest's Newtonian centroid dynamics.
- **Standing Modes vs. Finite Bleed:** Rigid infinite walls yield pinned string/beam harmonics ($\phi_n \propto \sin(n\pi x/L)$, $E_n \propto n^2$), while finite walls introduce continuous evanescent tails $e^{-\kappa\lvert x\rvert}$ that lower bound energies and let wavefunctions leak inside barriers.
- **Verify Live:** Open `web/lesson_qm_03.html` to run the live interactive TDSE two-mode sloshing `<canvas>` visualizer ($J(x,t) \neq 0$) and compare against our exact SciPy tridiagonal solver in `projects/project_01b_quantum_mechanics_waves_and_spin/` (`lesson_qm_03_wells_and_modes.png`).
- **Next Up (Lesson 2.4 — Tunneling, Harmonic Oscillator & Transmon Qubits):** What happens when a finite barrier wall is made *thin* instead of semi-infinite? Exponentially decaying wall tails emerge on the far side—creating **quantum tunneling** ($T \propto e^{-2\kappa a}$), **Scanning Tunneling Microscopy (STM)**, and **Josephson junctions** that convert the linear quantum mass–spring harmonic oscillator into real superconducting qubits!
