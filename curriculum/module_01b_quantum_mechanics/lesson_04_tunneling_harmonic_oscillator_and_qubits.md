# Module 2, Lesson 4: Quantum Tunneling, the Harmonic Oscillator & Bridge to Transmon Qubits

> **Pedagogy Anchor:** Combines **Ramamurti Shankar's** *Yale PHYS 201 (Lecture 23)* rectangular-barrier scattering and tunneling analysis with **Leonard Susskind's** *Theoretical Minimum* algebraic ladder solution of the Quantum Harmonic Oscillator—culminating in a first-principles perturbation derivation showing how replacing a linear $L\text{--}C$ inductor with a nonlinear Josephson tunnel junction creates superconducting **transmon qubits**.

---

## 0. Warm-Up: Classical Turnaround vs. Wave Evanescence Across Thin Barriers

Roll a steel ball bearing of kinetic energy $E = 1.0\text{ eV}$ up a smooth frictionless hill peaking at $V_0 = 2.0\text{ eV}$. At the classical turning height where potential equals $1.0\text{ eV}$, kinetic energy hits zero, velocity reverses cleanly, and the bearing rolls right back—reflection probability **$R = 100\%$**, transmission **$T = 0\%$**, **even if the ridge is paper-thin**!

Yet in Lesson 2.3, solving the Time-Independent Schrödinger Equation inside a finite potential step $V_0 > E$ proved that quantum probability density never stops abruptly at a wall: it forms a decaying **evanescent tail** $\phi(x) \propto e^{-\kappa\lvert x\rvert}$ with decay rate $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$. Notice the immediate continuum engineering question: what if the forbidden barrier has **finite thickness $a$** ($0 \le x \le a$) instead of extending to $+\infty$? Before the evanescent tail finishes decaying completely to zero, it reaches the far face $x = a$ and restarts oscillating as a real sinusoidal wave—allowing a particle to **tunnel straight through** an energy barrier it classically lacks the kinetic energy to climb!

---

## 1. Rectangular Barrier Tunneling ($R + T = 1$) & WKB Approximation

Consider a particle of energy $0 < E < V_0$ propagating rightward from $x < 0$ toward a rectangular barrier of height $V_0$ and width $a$ along $0 \le x \le a$:

1. **Region I ($x < 0$, free propagation $V = 0$):** With free wavenumber $k = \frac{\sqrt{2mE}}{\hbar}$, combine unit incident wave $e^{+ikx}$ and reflected wave $r e^{-ikx}$:
   $$\psi_{\text{I}}(x) = e^{ikx} + r\,e^{-ikx}$$
2. **Region II ($0 \le x \le a$, classically forbidden $V = V_0 > E$):** Inside the finite wall segment, keep *both* decaying and growing real exponentials with $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$ (remember: on a finite segment $[0, a]$, $e^{+\kappa x}$ does NOT blow up at infinity and is essential to satisfy boundary continuity at $x = a$!):
   $$\psi_{\text{II}}(x) = C\,e^{-\kappa x} + D\,e^{+\kappa x}$$
3. **Region III ($x > a$, transmitted propagation $V = 0$):** Only an outgoing rightward wave $t e^{ikx}$ leaves into $x > a$:
   $$\psi_{\text{III}}(x) = t\,e^{ikx}$$

### Four Continuity Equations & Exact Transmission Formula

Matching both wavefunction value $\psi$ and slope $\psi'$ smoothly across both interfaces ($x = 0$ and $x = a$) locks the four complex unknowns $(r, C, D, t)$ cleanly:
- At $x = 0$: $\quad 1 + r = C + D, \qquad ik(1 - r) = \kappa(D - C)$
- At $x = a$: $\quad C e^{-\kappa a} + D e^{+\kappa a} = t e^{ika}, \qquad \kappa\bigl(D e^{+\kappa a} - C e^{-\kappa a}\bigr) = ik\,t e^{ika}$

Solve Region II coefficients in terms of $t e^{ika}$ from the right-wall pair first:
$$C = \frac{1}{2}\left(1 - \frac{ik}{\kappa}\right) t e^{ika} e^{+\kappa a}, \qquad D = \frac{1}{2}\left(1 + \frac{ik}{\kappa}\right) t e^{ika} e^{-\kappa a}$$
Notice how $C + D = t e^{ika}\bigl[\cosh(\kappa a) - i\frac{k}{\kappa}\sinh(\kappa a)\bigr]$ and $D - C = t e^{ika}\bigl[-\sinh(\kappa a) + i\frac{k}{\kappa}\cosh(\kappa a)\bigr]$! Plug both directly into the left-wall sum $(1 + r) + \frac{\kappa}{ik}(D - C) = (1 + r) + (1 - r) = 2$:
$$\frac{2}{t e^{ika}} = 2\cosh(\kappa a) + i\left(\frac{\kappa}{k} - \frac{k}{\kappa}\right)\sinh(\kappa a) \implies \frac{1}{t e^{ika}} = \cosh(\kappa a) + \frac{i(\kappa^2 - k^2)}{2k\kappa}\sinh(\kappa a)$$
Take the squared modulus $\lvert t\rvert^{-2} = \cosh^2(\kappa a) + \frac{(\kappa^2 - k^2)^2}{4k^2\kappa^2}\sinh^2(\kappa a)$ using $\cosh^2 u = 1 + \sinh^2 u$ and $\frac{(\kappa^2 - k^2)^2}{4k^2\kappa^2} + 1 = \frac{(\kappa^2 + k^2)^2}{4k^2\kappa^2} = \frac{V_0^2}{4 E (V_0 - E)}$:

$$T = \lvert t\rvert^2 = \left[1 + \frac{V_0^2 \sinh^2(\kappa a)}{4 E (V_0 - E)}\right]^{-1} \;\xrightarrow{\kappa a \gg 1}\; \frac{16 E (V_0 - E)}{V_0^2}\, e^{-2\kappa a}$$

Because Hamiltonian $\hat{H}$ is Hermitian ($V(x)$ is real), probability current $J$ stays continuous everywhere and unitary evolution guarantees exact **flux conservation**: $R + T = \lvert r\rvert^2 + \lvert t\rvert^2 = 1$ identically (just like reflected plus transmitted acoustic/elastic power across an impedance mismatch step!).

> **Worked Example 1 — Doubling Barrier Thickness for $V_0 = 2E$:**
> Choose barrier height $V_0 = 2E$. The geometric prefactor simplifies to $\frac{V_0^2}{4E(V_0 - E)} = \frac{4E^2}{4E^2} = 1$, leaving exact analytical formula $T = \frac{1}{1 + \sinh^2(\kappa a)} = \text{sech}^2(\kappa a)$:
> - **Thin barrier ($\kappa a = 2.0$):** $\cosh(2.0) \approx 3.7622 \implies T = \frac{1}{(3.7622)^2} \approx \mathbf{7.07\%}$ transmitted ($R = 1 - T \approx \mathbf{92.93\%}$ reflected; $R + T = 100\%$).
> - **Double thickness ($\kappa a = 4.0$):** $\cosh(4.0) \approx 27.308 \implies T = \frac{1}{(27.308)^2} \approx \mathbf{0.134\%}$ transmitted ($R \approx \mathbf{99.866\%}$ reflected)!
> Notice what exponential attenuation $e^{-2\kappa a}$ means: merely **doubling** barrier thickness did not halve $T$—it slashed tunneling probability by over **$52\times$**!

### WKB Approximation for Curved Barriers, Alpha Decay & Scanning Tunneling Microscopes (STM)

Real laboratory barriers—atomic surface vacuum gaps under bias voltage, MOSFET gate oxides, or Coulomb potential walls around atomic nuclei—are sloped trapezoids or smooth $1/r$ curves $V(x)$ rather than flat rectangles. Breaking a smooth slowly varying barrier $[x_1, x_2]$ (between the two classical turning points $V(x_1) = V(x_2) = E$) into thin vertical slices yields the **WKB Tunneling Formula**:

$$T_{\text{WKB}} \approx \exp\!\left(-2\int_{x_1}^{x_2}\frac{\sqrt{2m\bigl(V(x) - E\bigr)}}{\hbar}\,dx\right)$$

Three landmark engineering and physics technologies rely directly on this exponential $e^{-2\kappa a}$ sensitivity:
1. **Scanning Tunneling Microscope (STM):** A sharp metal tip hovers $\sim 0.5\text{ nm}$ ($5\text{ \AA}$) above a conducting crystal with slight bias voltage. Because work functions sit around $\phi \approx 4\text{--}5\text{ eV}$, $\kappa \approx \frac{\sqrt{2 m_e \phi}}{\hbar} \approx 11\text{ nm}^{-1}$. Look what happens if an atomic terrace step raises the surface closer to the tip by just $0.1\text{ nm}$ ($1\text{ \AA}$): tunneling current scales by $\exp\bigl(+2(11\text{ nm}^{-1})(0.1\text{ nm})\bigr) = e^{+2.2} \approx \mathbf{9\text{--}10\times}$! That staggering gain gives STMs sub-atomic vertical resolution without ever scraping mechanical contact!
2. **Flash Memory & Sub-3nm CMOS Gate Oxide Leakage:** Shrinking transistor gate insulators below $\sim 1.5\text{ nm}$ lets conduction electrons tunnel directly across $\text{SiO}_2$ barriers (`Fowler–Nordheim` WKB trapezoid tunneling), imposing a hard physical wall on Moore's Law silicon scaling!
3. **Nuclear Alpha Decay (Gamow, 1928):** An alpha particle trapped inside a uranium nucleus collides with its Coulomb barrier $\sim 10^{21}\text{ times/s}$; tiny shifts in alpha energy $E$ swing $\int\kappa\,dx$ enough to span nuclear half-lives from microseconds to $4.5\text{ billion years}$ ($^{238}\text{U}$)!

> **Worked Example 2 — STM Vacuum Gap Current Gain per Angstrom ($\phi = 4.5\text{ eV}$):**
> An STM needle ($\phi = 4.5\text{ eV}$) stabilizes at tunneling current $I_0 = 1.0\text{ nA}$ across gap width $a_0 = 0.60\text{ nm}$. A single platinum adatom sits under the tip, locally narrowing the gap by $\Delta a = 0.15\text{ nm}$ down to $a = 0.45\text{ nm}$ ($\frac{\hbar^2}{2 m_e} = 0.03810\text{ eV}\cdot\text{nm}^2$):
> 1. **Decay constant $\kappa$:**
>    $$\kappa = \sqrt{\frac{\phi}{0.03810\text{ eV}\cdot\text{nm}^2}} = \sqrt{\frac{4.5}{0.03810}} \approx \mathbf{10.87\text{ nm}^{-1}}$$
> 2. **Tunneling current jump ($I \propto e^{-2\kappa a}$):** Decreasing $a$ by $\Delta a = 0.15\text{ nm}$ multiplies current by:
>    $$\frac{I}{I_0} = e^{+2\kappa\,\Delta a} = e^{2(10.87)(0.15)} = e^{3.26} \approx \mathbf{26.1\times} \implies I \approx \mathbf{26.1\text{ nA}}$$
>    In constant-current feedback mode, a piezo actuator immediately pulls the tip up by exact $0.15\text{ nm}$, mapping the single atom in 3D relief!

<!-- FLOW_VISUAL: Quantum Wavepacket Tunneling Across Thin Barrier | Duration: 8s | Conceptual visualization showing an incoming cyan Gaussian wavepacket splitting at a thin amber barrier into a large reflected wave, exponentially decaying interior amplitude, and small transmitted wavepacket -->

<!-- FLOW_VISUAL: STM Scanning Tunneling Microscope Gap Sensitivity | Duration: 8s | Conceptual visualization showing an atomically sharp conductive tip scanning across crystal atoms where tiny angstrom gap changes amplify exponential electron tunneling current -->

---

## 2. The Quantum Harmonic Oscillator (Mass–Spring Twin & Algebraic Ladder Operators)

Every mechanical engineer memorizes the 1-DOF linear spring–mass oscillator ($k = m\omega^2$, natural frequency $\omega = \sqrt{k/m}$):

$$\hat{H} = \frac{\hat{p}^2}{2m} + \frac{1}{2}m\omega^2 \hat{x}^2$$

You *could* grind through Frobenius power series on $-\frac{\hbar^2}{2m}\phi'' + \frac{1}{2}m\omega^2 x^2\phi = E\phi$, but **Paul Dirac** and **Leonard Susskind** solved the entire spectrum in five lines of pure algebra by factoring $\hat{p}^2 + (m\omega\hat{x})^2$ cleanly! Define dimensionless **lowering ($\hat{a}$) and raising ($\hat{a}^\dagger$) ladder operators**:

$$\hat{a} \equiv \sqrt{\frac{m\omega}{2\hbar}}\left(\hat{x} + \frac{i\hat{p}}{m\omega}\right), \qquad \hat{a}^\dagger \equiv \sqrt{\frac{m\omega}{2\hbar}}\left(\hat{x} - \frac{i\hat{p}}{m\omega}\right)$$

Check their fundamental commutator using $[\hat{x}, \hat{p}] = i\hbar$ (and $[\hat{x}, \hat{x}] = [\hat{p}, \hat{p}] = 0$):
$$\bigl[\hat{a}, \hat{a}^\dagger\bigr] = \frac{m\omega}{2\hbar}\left(\left[\hat{x}, -\frac{i\hat{p}}{m\omega}\right] + \left[\frac{i\hat{p}}{m\omega}, \hat{x}\right]\right) = \frac{1}{2\hbar}\bigl(-i(i\hbar) + i(-i\hbar)\bigr) = \mathbf{1}$$
Now multiply $\hat{a}^\dagger\hat{a}$ explicitly (expanding cross terms gives $\frac{i}{m\omega}(\hat{x}\hat{p} - \hat{p}\hat{x}) = \frac{i(i\hbar)}{m\omega} = -\frac{\hbar}{m\omega}$, leaving $-\frac{1}{2}$ after scaling!):
$$\hbar\omega\left(\hat{a}^\dagger\hat{a} + \frac{1}{2}\right) = \frac{m\omega^2}{2}\hat{x}^2 + \frac{\hat{p}^2}{2m} - \frac{1}{2}\hbar\omega + \frac{1}{2}\hbar\omega = \mathbf{\hat{H}}$$

Defining Hermitian **number operator** $\hat{N} \equiv \hat{a}^\dagger\hat{a}$, let $\lvert n\rangle$ satisfy $\hat{N}\lvert n\rangle = n\lvert n\rangle$. Check two quick identities using $[\hat{N}, \hat{a}] = -\hat{a}$ and $[\hat{N}, \hat{a}^\dagger] = +\hat{a}^\dagger$:
- $\hat{N}(\hat{a}\lvert n\rangle) = (\hat{a}\hat{N} - \hat{a})\lvert n\rangle = (n - 1)(\hat{a}\lvert n\rangle)$ $\implies \hat{a}$ **lowers** the rung by $1$!
- $\hat{N}(\hat{a}^\dagger\lvert n\rangle) = (\hat{a}^\dagger\hat{N} + \hat{a}^\dagger)\lvert n\rangle = (n + 1)(\hat{a}^\dagger\lvert n\rangle)$ $\implies \hat{a}^\dagger$ **raises** the rung by $1$!
- **Why must there be a bottom rung $n = 0$?** Compute norm squared $\lVert\hat{a}\lvert n\rangle\rVert^2 = \langle n\rvert\hat{a}^\dagger\hat{a}\lvert n\rangle = n\langle n\vert n\rangle = n \ge 0$! Repeated lowering can NEVER pass negative $n$ unless some lowest integer hits exact zero ($\hat{a}\lvert 0\rangle = 0$)! Because jumping from non-integers down past zero would yield negative norm squared (impossible!), **$n$ MUST be a non-negative integer $n = 0, 1, 2, \dots$**, yielding normalized ladder relations and uniform energy spectrum:

$$\hat{a}\lvert n\rangle = \sqrt{n}\,\lvert n-1\rangle, \qquad \hat{a}^\dagger\lvert n\rangle = \sqrt{n+1}\,\lvert n+1\rangle, \qquad E_n = \hbar\omega\left(n + \frac{1}{2}\right) \quad (n = 0, 1, 2, \dots)$$

### Deriving Explicit Ground & Excited Hermite Wavefunctions ($\psi_0, \psi_1, \psi_2$) and Virial Equipartition

1. **Ground State $\psi_0(x)$ from $\hat{a}\psi_0 = 0$ (First-order ODE—no second-order pain!):**
   Using $\hat{p} = -i\hbar\frac{d}{dx}$ and characteristic oscillator length scale $x_{\text{zpf}} \equiv \sqrt{\frac{\hbar}{m\omega}}$:
   $$\left(x + \frac{\hbar}{m\omega}\frac{d}{dx}\right)\psi_0(x) = 0 \implies \frac{d\psi_0}{dx} = -\frac{x}{x_{\text{zpf}}^2}\psi_0(x) \implies \psi_0(x) = \left(\frac{1}{\pi x_{\text{zpf}}^2}\right)^{1/4}\exp\!\left(-\frac{x^2}{2 x_{\text{zpf}}^2}\right)$$
   Notice $|\psi_0(x)|^2 \propto \exp(-x^2 / x_{\text{zpf}}^2) = \exp(-x^2 / (2\sigma_x^2))$ has exact Gaussian variance $\sigma_x^2 = \frac{1}{2}x_{\text{zpf}}^2 = \frac{\hbar}{2m\omega}$!
2. **Excited States via Raising Operator $\psi_n(x) = \frac{(\hat{a}^\dagger)^n}{\sqrt{n!}}\psi_0(x)$:**
   - **First excited ($n=1$, 1 central node):** $\psi_1(x) = \hat{a}^\dagger\psi_0 = \frac{1}{\sqrt{2}}\left(\frac{x}{x_{\text{zpf}}} - x_{\text{zpf}}\frac{d}{dx}\right)\psi_0 = \sqrt{2}\,\frac{x}{x_{\text{zpf}}}\psi_0(x)$
   - **Second excited ($n=2$, 2 nodes):** $\psi_2(x) = \frac{1}{\sqrt{2}}\hat{a}^\dagger\psi_1 = \frac{1}{\sqrt{2}}\left(2\frac{x^2}{x_{\text{zpf}}^2} - 1\right)\psi_0(x)$
3. **Exact Position & Momentum Spreads via $\hat{x} = \sqrt{\frac{\hbar}{2m\omega}}(\hat{a}+\hat{a}^\dagger)$ and $\hat{p} = i\sqrt{\frac{m\omega\hbar}{2}}(\hat{a}^\dagger-\hat{a})$:**
   Notice $\hat{a}^2$ and $(\hat{a}^\dagger)^2$ connect states differing by $\pm 2$, leaving zero diagonal expectation $\langle n\vert\hat{a}^2\vert n\rangle = 0$! Only $\hat{a}\hat{a}^\dagger + \hat{a}^\dagger\hat{a} = (n+1) + n = 2n+1$ survives cleanly:
   $$\langle \hat{x}^2\rangle_n = \frac{\hbar}{2m\omega}(2n + 1), \qquad \langle \hat{p}^2\rangle_n = \frac{m\omega\hbar}{2}(2n + 1) \implies \Delta x_n\,\Delta p_n = \left(n + \frac{1}{2}\right)\hbar$$
   Check two miracles immediately:
   - **Exact Quantum Virial / Equipartition:** Average kinetic energy $\langle\hat{K}\rangle = \frac{\langle\hat{p}^2\rangle}{2m} = \frac{1}{2}E_n$ equals average spring potential energy $\langle\hat{V}\rangle = \frac{1}{2}m\omega^2\langle\hat{x}^2\rangle = \frac{1}{2}E_n$ on EVERY rung!
   - **Ground-State Heisenberg Saturation:** At $n = 0$, $\Delta x_0\,\Delta p_0 = \frac{\hbar}{2}$—minimum uncertainty in nature!

> **Worked Example 3 — Why Equal Rung Spacing Breaks Linear Oscillator Qubits (and Molecular IR Spectra):**
> 1. **Diatomic bond vibration (Carbon Monoxide $^{12}\text{C}^{16}\text{O}$ equilibrium harmonic stiffness $k_{\text{bond}} \approx 1902\text{ N/m}$):** With reduced mass $\mu \approx 6.856\text{ u}$, the harmonic oscillator model gives $f_e = \frac{\omega_e}{2\pi} \approx 6.505 \times 10^{13}\text{ Hz}$ ($\tilde{\nu}_e = f_e/c \approx 2170\text{ cm}^{-1}$, mid-infrared), uniform rung spacing $\Delta E = hf_e \approx 0.269\text{ eV}$, and **zero-point vibration energy** $E_0 = \frac{1}{2}hf_e \approx 0.135\text{ eV}$ even at $0\text{ K}$. (Real CO bond anharmonicity, $\omega_e x_e \approx 13.3\text{ cm}^{-1}$, lowers the observed $v = 0 \to 1$ fundamental to $2143\text{ cm}^{-1}$, i.e., $6.425 \times 10^{13}\text{ Hz}$, $0.266\text{ eV}$, corresponding to an effective harmonic stiffness $k_{\text{eff}} \approx 1855.6\text{ N/m}$.)
> 2. **Try using a linear harmonic oscillator ($L\text{--}C$ superconducting circuit) as a qubit:** Tune a microwave drive pulse directly to $\omega_{\text{drive}} = \omega_{01} = \frac{E_1 - E_0}{\hbar} = \omega$ to nudge $\lvert 0\rangle \to \lvert 1\rangle$. Because $\hat{a}^\dagger$ boosts $\lvert 1\rangle \to \lvert 2\rangle$ at the **EXACT same resonant frequency $\omega_{12} = \omega_{01} = \omega$**, the microwave drive continuously climbs the uniform ladder $\lvert 0\rangle \to \lvert 1\rangle \to \lvert 2\rangle \to \lvert 3\rangle\dots$, leaking immediately out of the 2-state $\{\lvert 0\rangle, \lvert 1\rangle\}$ qubit subspace!

---

## 3. Grand Bridge to Module 3: Nonlinear Josephson Junctions $\to$ Superconducting Transmon Qubits

How do Google, IBM, and Rigetti hardware engineers cure the linear oscillator ladder leak? Just as a mechanical engineer trades an ideal Hookean spring ($F = kx$) for a **softening Duffing spring** ($F = kx - \beta x^3$) whose natural frequency shifts down at larger oscillation amplitudes, quantum hardware engineers replace a linear $L\text{--}C$ inductor with a **superconducting aluminum/aluminum-oxide Josephson tunnel junction**!

Across that ultrathin $1\text{--}2\text{ nm}$ oxide tunnel barrier, Cooper electron pairs tunnel coherently with **Josephson tunneling energy $E_J$** (nonlinear spring constant scale) balanced against total island **capacitive charging energy $E_C = \frac{e^2}{2 C_\Sigma}$** (inverse inertia scale, $E_J / E_C \sim 50\text{--}80$ for a transmon!). Using the dimensionless superconducting **phase difference $\hat{\varphi}$** (analog of spring stretch $\hat{x}$) and conjugate Cooper-pair number imbalance $\hat{n}$ (analog of momentum $\hat{p}$, $[\hat{\varphi}, \hat{n}] = i$), the transmon Hamiltonian sits inside a nonlinear **cosine** potential well:

$$\hat{H}_{\text{transmon}} = 4 E_C \hat{n}^2 - E_J \cos\hat{\varphi}$$

Taylor-expand $-E_J\cos\hat{\varphi} = -E_J\left(1 - \frac{\hat{\varphi}^2}{2!} + \frac{\hat{\varphi}^4}{4!} - \dots\right)$ inside the shallow well ($\lvert\hat{\varphi}\rvert \ll 1$, dropping constant baseline $-E_J$):

$$\hat{H}_{\text{transmon}} \approx \underbrace{\left(4 E_C \hat{n}^2 + \frac{1}{2} E_J \hat{\varphi}^2\right)}_{\hat{H}_0:\text{ Linear QHO!}} \;\underbrace{-\; \frac{1}{24} E_J \hat{\varphi}^4}_{\hat{H}_1:\text{ Quartic Softening!}}$$

### Perturbation Derivation of Transmon Anharmonicity ($\alpha_{\text{anh}} \approx -E_C$)

Check the harmonic oscillator scaling right off $\hat{H}_0$: equating $\frac{\hat{p}^2}{2m} \leftrightarrow 4E_C\hat{n}^2$ ($\frac{1}{2m} \leftrightarrow 4E_C$) and $\frac{1}{2}m\omega^2\hat{x}^2 \leftrightarrow \frac{1}{2}E_J\hat{\varphi}^2$ ($m\omega^2 \leftrightarrow E_J$)—because $\hat{\varphi}$ and $\hat{n}$ are dimensionless with $[\hat{\varphi}, \hat{n}] = i$, setting effective Planck scale $\hbar_{\text{eff}} = 1$—gives harmonic frequency $\omega_p = \sqrt{8 E_J E_C}$ and **zero-point phase amplitude** $\hat{\varphi} = \varphi_{\text{zpf}}(\hat{a} + \hat{a}^\dagger)$ where $\varphi_{\text{zpf}} = \left(\frac{2 E_C}{E_J}\right)^{1/4}$!

Wait—plug $\hat{\varphi}^4 = \varphi_{\text{zpf}}^4 (\hat{a} + \hat{a}^\dagger)^4 = \frac{2 E_C}{E_J}(\hat{a} + \hat{a}^\dagger)^4$ straight into $-\frac{1}{24}E_J\hat{\varphi}^4$! Notice how $E_J$ cancels cleanly:
$$\hat{H}_1 = -\frac{1}{24}E_J\left(\frac{2 E_C}{E_J}\right)(\hat{a} + \hat{a}^\dagger)^4 = -\frac{E_C}{12}(\hat{a} + \hat{a}^\dagger)^4$$
To find first-order energy shifts $\Delta E_n^{(1)} = \langle n\rvert\hat{H}_1\lvert n\rangle$, keep ONLY the $\binom{4}{2} = 6$ diagonal terms inside $(\hat{a} + \hat{a}^\dagger)^4$ containing two $\hat{a}$'s and two $\hat{a}^\dagger$'s (each $\langle n\vert \dots\vert n\rangle$ preserves rung $n$!):
- Pair types: $\hat{a}^\dagger\hat{a}^\dagger\hat{a}\hat{a} \to n(n-1)$, $\quad \hat{a}\hat{a}\hat{a}^\dagger\hat{a}^\dagger \to (n+1)(n+2)$, and 4 single-hop products $\hat{a}^\dagger\hat{a}\hat{a}^\dagger\hat{a} + \hat{a}\hat{a}^\dagger\hat{a}\hat{a}^\dagger + \hat{a}^\dagger\hat{a}\hat{a}\hat{a}^\dagger + \hat{a}\hat{a}^\dagger\hat{a}^\dagger\hat{a} \to n^2 + (n+1)^2 + n(n+1) + (n+1)n$.
- Sum all six: $(n^2 - n) + (n^2 + 3n + 2) + (4n^2 + 4n + 1) = \mathbf{6n^2 + 6n + 3}$!
- Multiply by $-\frac{E_C}{12}$:
  $$E_n \approx \hbar\omega_p\left(n + \frac{1}{2}\right) - \frac{E_C}{12}\bigl(6n^2 + 6n + 3\bigr)$$
- Check the transition gaps $E_1 - E_0$ vs. $E_2 - E_1$!
  - $\hbar\omega_{01} = E_1 - E_0 = \hbar\omega_p - \frac{E_C}{12}(15 - 3) = \mathbf{\hbar\omega_p - E_C}$
  - $\hbar\omega_{12} = E_2 - E_1 = \hbar\omega_p - \frac{E_C}{12}(39 - 15) = \mathbf{\hbar\omega_p - 2 E_C}$
  - Subtract to extract **Transmon Anharmonicity $\alpha_{\text{anh}}$**:
    $$\boxed{\alpha_{\text{anh}} \equiv \hbar\omega_{12} - \hbar\omega_{01} \approx \mathbf{-E_C} < 0}$$

Every step up the cosine well shrinks by $-E_C$! That clean negative **anharmonicity** solves the linear-oscillator trap: firing a shaped Gaussian microwave pulse centered at $f_{01}$ rotates ONLY between $\lvert 0\rangle \leftrightarrow \lvert 1\rangle$ cleanly, detuning unwanted leakage $\lvert 1\rangle \to \lvert 2\rangle$ by $\sim 200\text{--}300\text{ MHz}$!

> **Worked Example 4 — Designing a Cryogenic Transmon Qubit ($E_J/h = 15.0\text{ GHz}$, $E_C/h = 250\text{ MHz}$):**
> An experimental superconducting qubit sits cooled inside a dilution refrigerator at $15\text{ mK}$ with $E_J/h = 15.0\text{ GHz}$ and $E_C/h = 0.250\text{ GHz}$ ($E_J/E_C = 60$, solidly in the charge-noise-immune transmon regime!).
> 1. **Plasma harmonic frequency $f_p$:**
>    $$f_p = \frac{\sqrt{8 E_J E_C}}{h} = \sqrt{8(15.0\text{ GHz})(0.250\text{ GHz})} = \sqrt{30.0}\text{ GHz} \approx \mathbf{5.477\text{ GHz}}$$
> 2. **Actual qubit $\lvert 0\rangle \leftrightarrow \lvert 1\rangle$ & leakage $\lvert 1\rangle \leftrightarrow \lvert 2\rangle$ frequencies:**
>    $$f_{01} = f_p - \frac{E_C}{h} = 5.477 - 0.250 = \mathbf{5.227\text{ GHz}}$$
>    $$f_{12} = f_p - 2\frac{E_C}{h} = 5.477 - 0.500 = \mathbf{4.977\text{ GHz}} \qquad (\alpha_{\text{anh}}/h = \mathbf{-250\text{ MHz}})$$
> 3. **Fourier speed limit on quantum gates (Callback to Lesson 2.1!):** Because any ultrafast microwave pulse of duration $\Delta t$ spreads its frequency bandwidth by $\Delta f \gtrsim \frac{1}{2\pi\,\Delta t}$, making a pulse shorter than $\sim \frac{1}{\lvert\alpha_{\text{anh}}\rvert/h} \approx \frac{1}{250\text{ MHz}} = 4\text{ ns}$ splatters frequency sidebands straight across $f_{12}$ and leaks into $\lvert 2\rangle$! Therefore real transmon single-qubit gates operate around **$15\text{--}25\text{ ns}$** with DRAG pulse shaping—illustrating how Heisenberg/Fourier wave-mechanics constraints govern real quantum computer engineering!

<!-- FLOW_VISUAL: Linear QHO vs Anharmonic Josephson Transmon Qubit | Duration: 8s | Conceptual visualization contrasting equally spaced parabolic QHO rungs against an anharmonic Josephson cosine well with unequal 0->1 and 1->2 spacing isolating a superconducting qubit -->

---

## 4. Physics Integrity & Simulation Boundaries

- **Conceptual Visualizations (`media/flow_videos/` & Google Flow tags):** Stylized animations depict incoming/reflected/transmitted barrier packets, atomic STM surface scanning, and parabolic-vs-cosine ladder softening for visual clarity—no ungrounded numbers or fabricated speedups appear.
- **Exact Numerical Solvers (`projects/project_01b_quantum_mechanics_waves_and_spin/` & `web/lesson_qm_04.html`):** All barrier transmission sweeps $T(E/V_0, \kappa a)$, unitarity checks $R + T = 1.000000$, live Crank–Nicolson TDSE wavepacket tunneling propagation, and exact matrix diagonalization of the cosine transmon potential run from verified numerical integrators checking norm conservation $\int\lvert\psi\rvert^2 dx = 1$ at every timestep.

---

## 5. Formula & Concept Quick-Reference Cheat Sheet

| Topic / Law | Exact Formula | Conditions / Parameters | Engineering Twin |
| :--- | :--- | :--- | :--- |
| Barrier decay constant | $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$ | Valid when $E < V_0$ | Cutoff waveguide spatial attenuation constant |
| Exact rectangular barrier $T$ | $T = \left[1 + \frac{V_0^2\sinh^2(\kappa a)}{4E(V_0 - E)}\right]^{-1}$ | $R + T = 1$ identically ($V_0=2E \implies \text{sech}^2(\kappa a)$) | Lossless impedance-step wave transmission |
| Thick-barrier & WKB limit | $T \approx \frac{16 E(V_0-E)}{V_0^2}e^{-2\kappa a}$, $T_{\text{WKB}}\approx e^{-2\int_{x_1}^{x_2}\kappa(x)\,dx}$ | $\kappa a \gg 1$ (STM $1\text{ \AA} \implies \sim 10\times$ gain!) | Sub-angstrom STM gap sensor & oxide leakage |
| QHO ladder operators | $\hat{a} = \sqrt{\frac{m\omega}{2\hbar}}(\hat{x} + \frac{i\hat{p}}{m\omega})$, $[\hat{a},\hat{a}^\dagger]=1$ | $\hat{a}\lvert n\rangle = \sqrt{n}\lvert n-1\rangle$, $\hat{a}^\dagger\lvert n\rangle = \sqrt{n+1}\lvert n+1\rangle$ | Algebraic lowering/raising mode operators |
| QHO spectrum & virial spread | $E_n = \hbar\omega(n + \frac{1}{2})$, $\Delta x_n\Delta p_n = (n + \frac{1}{2})\hbar$ | Ground $E_0 = \frac{1}{2}\hbar\omega$, $\Delta x_0\Delta p_0 = \frac{\hbar}{2}$ | Linear spring–mass $k = m\omega^2$ zero-point jitter |
| Transmon Hamiltonian & anharmonicity | $\hat{H} = 4E_C\hat{n}^2 - E_J\cos\hat{\varphi}$, $\alpha_{\text{anh}} \approx -E_C$ | $f_{01} \approx \frac{\sqrt{8E_J E_C} - E_C}{h}$, $f_{12} \approx f_{01} - \frac{E_C}{h}$ | Softening nonlinear Duffing spring isolating $0\leftrightarrow 1$ |

---

## 6. Common Misconceptions & Engineering Pitfalls

| Misconception | Why It Fails | Correct Quantum Principle |
| :--- | :--- | :--- |
| *"A particle inside the barrier ($0 \le x \le a$) moves with negative kinetic energy!"* | You can never catch a tunneling particle with negative kinetic energy: confirming its position inside the barrier (where the evanescent tail decays on scale $1/\kappa$) requires resolving $\Delta x \lesssim 1/\kappa$, which by Heisenberg's inequality supplies kinetic energy $K \sim \hbar^2\kappa^2/(2m) = V_0 - E$ (strictly $\langle K\rangle \ge (\Delta p)^2/(2m) \ge V_0 - E$ once $\Delta x \le 1/(2\kappa)$). | Inside $0 \le x \le a$, the stationary eigenstate curves away from zero exponentially ($\phi'' = +\kappa^2\phi$) while energy eigenvalue $E$ remains globally well-defined. |
| *"Doubling barrier width halves tunneling current."* | Tunneling is NOT linear resistive drop—it falls **exponentially** as $e^{-2\kappa a}$! | Doubling thickness squares the attenuation factor (dropping $T$ from $7\%$ to $0.13\%$ at $V_0 = 2E$). |
| *"At absolute zero ($0\text{ K}$), quantum oscillators sit perfectly motionless at $x = 0, p = 0$."* | Stopping at $(0,0)$ violates $\Delta x\,\Delta p \ge \hbar/2$. | Zero-point motion leaves irreversible ground energy $E_0 = \frac{1}{2}\hbar\omega$ and Gaussian jitter $\psi_0(x)$. |
| *"Any quantized 2-level transition makes a linear harmonic oscillator a good qubit."* | Equal spacing ($E_2 - E_1 = E_1 - E_0 = \hbar\omega$) forces a resonant $0\to 1$ drive to keep climbing $1\to 2\to 3\dots$! | Nonlinear cosine potential $-E_J\cos\varphi$ shifts $\omega_{12} = \omega_{01} - E_C/\hbar$, creating a selective 2-level transmon subspace. |

---

## 7. Self-Check Practice Problems (Worked Step-by-Step)

### Problem 1 — Exact vs. Asymptotic Tunneling Comparison & MOSFET Oxide Leakage
Consider a $1.0\text{ eV}$ electron ($E = 1.0\text{ eV}$) approaching an aluminum-oxide tunnel barrier of height $V_0 = 4.0\text{ eV}$ and thickness $a = 0.80\text{ nm}$ (using $\frac{\hbar^2}{2 m_e} = 0.03810\text{ eV}\cdot\text{nm}^2$).
1. Compute the interior decay parameter $\kappa$ in $\text{nm}^{-1}$ and dimensionless thickness $\kappa a$.
2. Calculate **both** the exact rectangular transmission $T_{\text{exact}} = \left[1 + \frac{V_0^2\sinh^2(\kappa a)}{4E(V_0 - E)}\right]^{-1}$ and the thick-barrier exponential approximation $T_{\text{approx}} = \frac{16 E(V_0 - E)}{V_0^2}e^{-2\kappa a}$. How close is the approximation?
3. What is the reflected fraction $R = 1 - T_{\text{exact}}$?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Decay constant & optical depth:** With $V_0 - E = 4.0 - 1.0 = 3.0\text{ eV}$:
   $$\kappa = \sqrt{\frac{3.0\text{ eV}}{0.03810\text{ eV}\cdot\text{nm}^2}} = \sqrt{78.74} \approx \mathbf{8.874\text{ nm}^{-1}}$$
   $$\kappa a = (8.874\text{ nm}^{-1})(0.80\text{ nm}) \approx \mathbf{7.099}$$
2. **Exact vs. Asymptotic Transmission:**
   First compute geometric prefactor: $\frac{V_0^2}{4E(V_0 - E)} = \frac{16}{4(1)(3)} = \frac{4}{3}$ (so its inverse is $\frac{3}{4}$).
   Since $\kappa a = 7.099 \gg 1$, $\sinh(7.099) \approx \frac{1}{2}e^{7.099} \approx 605.9$, giving $\sinh^2(\kappa a) \approx 3.671 \times 10^5$:
   $$T_{\text{exact}} = \frac{1}{1 + \frac{4}{3}(3.671 \times 10^5)} = \frac{1}{4.895 \times 10^5} \approx \mathbf{2.043 \times 10^{-6}}$$
   Now compare thick-barrier approximation $T_{\text{approx}} = 16\frac{(1)(3)}{16}e^{-2(7.099)} = 3\,e^{-14.198}$:
   $$T_{\text{approx}} = 3(6.821 \times 10^{-7}) \approx \mathbf{2.046 \times 10^{-6}}$$
   Accuracy agrees within **$< 0.2\%$** whenever $\kappa a \gtrsim 3$! Notice $2 \times 10^{-6}$ of every incident conduction electron tunnels straight through $0.8\text{ nm}$ oxide—at $1\text{ A}$ drive density, microamps bleed steadily as static gate leakage!
3. **Reflected probability:** $R = 1 - 2.043 \times 10^{-6} \approx \mathbf{99.999796\%}$ ($R + T = 1$ identically!).

</details>

---

### Problem 2 — QHO Coherent Sloshing Superposition & Ladder Expectation Values
Consider a 1D Quantum Harmonic Oscillator prepared at $t = 0$ in a normalized superposition of its ground state and first excited state:
$$\lvert\psi(0)\rangle = \frac{1}{\sqrt{2}}\bigl(\lvert 0\rangle + \lvert 1\rangle\bigr)$$
1. Evaluate $\langle \hat{H}\rangle$ and state whether $\langle \hat{H}\rangle$ varies with time $t$.
2. Using $\hat{x} = \sqrt{\frac{\hbar}{2m\omega}}(\hat{a} + \hat{a}^\dagger)$ directly (zero spatial integrals needed!), compute the oscillating expectation centroid $\langle \hat{x}(t)\rangle$ on $\lvert\psi(t)\rangle = \frac{1}{\sqrt{2}}(e^{-i\omega t/2}\lvert 0\rangle + e^{-3i\omega t/2}\lvert 1\rangle)$! Notice the harmonic oscillation frequency!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Expectation energy (time-independent!):** With $E_0 = \frac{1}{2}\hbar\omega$ and $E_1 = \frac{3}{2}\hbar\omega$:
   $$\langle\hat{H}\rangle = \frac{1}{2}E_0 + \frac{1}{2}E_1 = \frac{1}{2}\left(\frac{1}{2}\hbar\omega + \frac{3}{2}\hbar\omega\right) = \mathbf{\hbar\omega}$$
   Because $[\hat{H}, \hat{H}] = 0$, $\langle\hat{H}\rangle$ remains constant forever!
2. **Algebraic ladder expectation $\langle\hat{x}(t)\rangle$:** Factor global ground-state phase $e^{-i\omega t/2}$ out: $\lvert\psi(t)\rangle = e^{-i\omega t/2}\frac{1}{\sqrt{2}}(\lvert 0\rangle + e^{-i\omega t}\lvert 1\rangle)$. Because $\hat{a}\lvert 0\rangle = 0$, $\hat{a}^\dagger\lvert 0\rangle = \lvert 1\rangle$, $\hat{a}\lvert 1\rangle = \lvert 0\rangle$, and $\hat{a}^\dagger\lvert 1\rangle = \sqrt{2}\lvert 2\rangle$:
   $$(\hat{a} + \hat{a}^\dagger)\bigl(\lvert 0\rangle + e^{-i\omega t}\lvert 1\rangle\bigr) = \lvert 1\rangle + e^{-i\omega t}\bigl(\lvert 0\rangle + \sqrt{2}\lvert 2\rangle\bigr)$$
   Take the inner product with $\langle\psi(t)\rvert$ (where $\langle 2\rvert$ drops out by orthogonality):
   $$\langle\psi(t)\rvert(\hat{a}+\hat{a}^\dagger)\lvert\psi(t)\rangle = \frac{1}{2}\bigl(e^{+i\omega t}\langle 1\vert 1\rangle + e^{-i\omega t}\langle 0\vert 0\rangle\bigr) = \cos(\omega t)$$
   Multiply by prefactor $x_{\text{scale}} = \sqrt{\frac{\hbar}{2m\omega}}$:
   $$\langle \hat{x}(t)\rangle = \mathbf{\sqrt{\frac{\hbar}{2m\omega}}\cos(\omega t)}$$
   Zero messy Hermite Gaussian integrals—AND the quantum centroid oscillates sinusoidally at the **exact classical spring frequency $\omega = \sqrt{k/m}$** (confirming Ehrenfest's Theorem from Lesson 2.3!).

</details>

---

### Problem 3 — Verifying Hermite Excited Modes ($\psi_1, \psi_2$) & Ground Heisenberg Saturation
Using $x_{\text{zpf}} = \sqrt{\frac{\hbar}{m\omega}}$ and normalized $\psi_0(x) = (\pi x_{\text{zpf}}^2)^{-1/4} e^{-x^2/(2 x_{\text{zpf}}^2)}$:
1. Show directly by setting $u = x/x_{\text{zpf}}$ that $\int_{-\infty}^{+\infty}\lvert\psi_0(x)\rvert^2 dx = 1$ (recall $\int_{-\infty}^{+\infty} e^{-u^2} du = \sqrt{\pi}$).
2. Verify $\langle \hat{x}^2\rangle_0 = \frac{1}{2}x_{\text{zpf}}^2$ and $\langle \hat{p}^2\rangle_0 = \frac{\hbar^2}{2 x_{\text{zpf}}^2}$ using our ladder result $\langle\hat{x}^2\rangle_n = \frac{\hbar}{2m\omega}(2n+1)$, confirming $\Delta x_0\,\Delta p_0 = \frac{\hbar}{2}$ identically!
3. Check the first-order node positions where $\psi_2(x) = \frac{1}{\sqrt{2}}(2\frac{x^2}{x_{\text{zpf}}^2} - 1)\psi_0(x)$ vanishes cleanly.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Normalization check:** Substitute $u = x/x_{\text{zpf}}$ ($dx = x_{\text{zpf}}\,du$):
   $$\int_{-\infty}^{+\infty}\lvert\psi_0(x)\rvert^2 dx = \frac{1}{\sqrt{\pi}\,x_{\text{zpf}}}\int_{-\infty}^{+\infty} e^{-u^2} x_{\text{zpf}}\,du = \frac{1}{\sqrt{\pi}}\cdot\sqrt{\pi} = \mathbf{1}\;\checkmark$$
2. **Ground-state spreads & uncertainty saturation ($n = 0$):** By symmetry of even integrand $|\psi_0|^2$, $\langle x\rangle = 0$ and $\langle p\rangle = 0$, so $(\Delta x_0)^2 = \langle \hat{x}^2\rangle_0 = \frac{\hbar}{2m\omega}$ and $(\Delta p_0)^2 = \langle \hat{p}^2\rangle_0 = \frac{m\omega\hbar}{2}$:
   $$\Delta x_0\,\Delta p_0 = \sqrt{\left(\frac{\hbar}{2m\omega}\right)\left(\frac{m\omega\hbar}{2}\right)} = \sqrt{\frac{\hbar^2}{4}} = \mathbf{\frac{\hbar}{2}}\;\checkmark$$
   Saturates the Heisenberg bound cleanly—making $\psi_0$ the sharpest simultaneous phase-space droplet physics permits!
3. **Second-excited ($n = 2$) nodes:** Set $2(x/x_{\text{zpf}})^2 - 1 = 0$:
   $$x = \mathbf{\pm\frac{x_{\text{zpf}}}{\sqrt{2}}} \approx \pm 0.707\,x_{\text{zpf}}$$
   As expected from Sturm–Liouville oscillation theory, mode $n=0$ has $0$ nodes, $n=1$ has $1$ node ($x=0$), and $n=2$ has $2$ symmetric nodes!

</details>

---

### Problem 4 — Transmon Dilution Fridge Detuning & Leakage Margin Check
A new cryogenic superconducting processor chip measures Josephson energy $E_J/h = 18.0\text{ GHz}$ and charging energy $E_C/h = 300\text{ MHz} = 0.300\text{ GHz}$ (cooled to $T = 15\text{ mK}$).
1. Calculate plasma frequency $f_p$, qubit transition frequency $f_{01}$, and leaky second transition $f_{12}$.
2. How strong is the thermal excitation risk $e^{-h f_{01} / (k_B T)}$ at $T = 15\text{ mK}$ vs. at $T = 4.2\text{ K}$ (liquid helium temperature)? Use $k_B/h \approx 20.84\text{ GHz/K}$ (explaining why quantum processors require $15\text{ mK}$ dilution refrigerators instead of $4.2\text{ K}$ baths!).
3. If an engineer attempts an ultra-short $1.5\text{ ns}$ microwave $X$-gate ($\Delta f_{\text{pulse}} \sim \frac{1}{\Delta t}$), will leakage into $\lvert 2\rangle$ become severe?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Frequencies & Anharmonicity:**
   $$f_p = \sqrt{8(18.0\text{ GHz})(0.300\text{ GHz})} = \sqrt{43.2}\text{ GHz} \approx \mathbf{6.573\text{ GHz}}$$
   $$f_{01} = 6.573 - 0.300 = \mathbf{6.273\text{ GHz}}, \qquad f_{12} = 6.573 - 2(0.300) = \mathbf{5.973\text{ GHz}} \qquad (\alpha_{\text{anh}}/h = \mathbf{-300\text{ MHz}})$$
2. **Thermal excited-state probability at $4.2\text{ K}$ vs. $15\text{ mK}$:** Compute thermal frequency scale $f_{\text{th}} = k_B T / h = (20.84\text{ GHz/K})\,T$:
   - **At $T = 4.2\text{ K}$ (liquid helium):** $f_{\text{th}} = 87.5\text{ GHz} \gg 6.273\text{ GHz}$, giving Boltzmann ratio $e^{-6.273 / 87.5} \approx \mathbf{0.931}$! Almost half of all qubits sit thermally scrambled into $\lvert 1\rangle, \lvert 2\rangle, \lvert 3\rangle$—useless for initialized computation!
   - **At $T = 15\text{ mK} = 0.015\text{ K}$ (dilution fridge):** $f_{\text{th}} = (20.84)(0.015) = 0.3126\text{ GHz}$, so $h f_{01}/(k_B T) = 6.273 / 0.3126 \approx 20.07$:
     $$e^{-20.07} \approx \mathbf{1.9 \times 10^{-9}}$$
     Practically **$100.000000\%$** initialized cleanly into the ground state $\lvert 0\rangle$!
3. **Ultra-short pulse leakage danger:** A $1.5\text{ ns}$ rectangular/fast pulse spans spectral width $\Delta f \sim \frac{1}{1.5\text{ ns}} \approx \mathbf{667\text{ MHz}} > \lvert\alpha_{\text{anh}}\rvert/h = 300\text{ MHz}$! That wide Fourier skirt hits $f_{12} = 5.973\text{ GHz}$ strongly and excites severe leakage into $\lvert 2\rangle$—requiring slower $\sim 15\text{ ns}$ shaped pulses (`DRAG` derivative compensation) to stay cleanly inside $\{\lvert 0\rangle, \lvert 1\rangle\}$!

</details>

---

## 8. Summary & Bridge Forward to Module 3 (Qubits, Gates, Entanglement & Noise)
- **Quantum Tunneling:** Particles cross barriers $E < V_0$ with probability $T \approx \frac{16E(V_0-E)}{V_0^2}e^{-2\kappa a}$ (exact $R + T = 1$), enabling atomic-scale STM microscopy, oxide leakage limits, and Cooper-pair Josephson junctions.
- **Harmonic Oscillator & Transmon Hardware:** Dirac's $\hat{a}, \hat{a}^\dagger$ solve $H = \hbar\omega(\hat{N} + \frac{1}{2})$ algebraically, revealing equal rung spacing and $\Delta x_0\,\Delta p_0 = \hbar/2$. Breaking equal rung spacing with a nonlinear Josephson cosine potential yields $\alpha_{\text{anh}} \approx -E_C < 0$, isolating $\{\lvert 0\rangle, \lvert 1\rangle\}$ as a real physical qubit!
- **Next Module & Live Simulation:** Launch `web/lesson_qm_04.html` to run the live Crank–Nicolson TDSE barrier tunneling animation, verify `lesson_qm_04_tunneling_qho_transmon.png` in `projects/project_01b_quantum_mechanics_waves_and_spin/`, and advance straight into **Module 3 (`lesson_05.html` — Bloch Sphere, Quantum Gates, Entanglement & NISQ Noise)**!
