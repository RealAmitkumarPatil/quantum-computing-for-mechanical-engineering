# Module 2, Lesson 1: Wave–Particle Duality, Compton Scattering, Double-Slit Interference & Wavepacket Dispersion

> **Pedagogy Anchor:** Follows **Ramamurti Shankar's** *Yale PHYS 201 (Lectures 19–20)* experimental-first progression, translating every optical, X-ray, crystal-diffraction, and single-electron experiment into continuum mechanics wave intuition (acoustic superposition, FFT time–frequency bandwidth, and Euler–Bernoulli wave dispersion) before introducing the Schrödinger partial differential equation.

---

## 0. Warm-Up: Frequency, Complex Phasors & Why Classical Intuition Breaks

Before opening any quantum lab apparatus, notice that **three mechanical engineering wave identities** you already use in acoustics, structural dynamics, and signal processing hold the entire key to quantum interference:

1. **Dispersion & Traveling Wave Speed:** For any periodic harmonic wave with temporal frequency $f$ ($\text{Hz}$), angular frequency $\omega = 2\pi f$ ($\text{rad/s}$), wavelength $\lambda$ ($\text{m}$), and spatial angular wavenumber $k = 2\pi/\lambda$ ($\text{rad/m}$), the phase speed $v_p$ satisfies:
   $$v_p = f\lambda = \frac{\omega}{k}$$
2. **Coherent Superposition Adds Amplitudes *Before* Squaring:** When two acoustic pressure waves $p_1(t) = A_1 \cos(\omega t)$ and $p_2(t) = A_2 \cos(\omega t + \Delta\phi)$ arrive simultaneously at a microphone diaphragm, acoustic intensity scales as total pressure squared, NEVER intensity plus intensity:
   $$\langle (p_1 + p_2)^2 \rangle = \langle p_1^2 \rangle + \langle p_2^2 \rangle + 2 \langle p_1 p_2 \rangle = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos(\Delta\phi)$$
   When $\Delta\phi = 0$ (in-phase pressure crests align), total intensity hits $(\sqrt{I_1} + \sqrt{I_2})^2$; when $\Delta\phi = \pi$ ($180^\circ$ out of phase) and $I_1 = I_2$, **two nonzero acoustic signals cancel to zero total power**—the operating principle behind active noise-canceling headphones!
3. **Complex Phasor Shorthand ($\psi = A e^{i\phi}$):** Instead of tracking $\cos(\omega t + \Delta\phi)$ trigonometric identities across dozens of reflections, vibration engineers pack amplitude $A$ and phase $\phi$ into one complex phasor $\psi = A e^{i\phi}$, recovering real magnitude squared via $|\psi|^2 = \psi^*\psi$. Quantum mechanics promotes this complex phasor from a convenience trick to **fundamental physics**: every unobserved path carries a complex probability amplitude $\psi_j$, and observed intensity is $|\sum_j \psi_j|^2$.

Classical 19th-century physics drew a razor-sharp partition across engineering:
- **Electromagnetic radiation** (light, X-rays, radio) consisted solely of continuous Maxwell waves spreading smoothly across space, delivering energy proportional to wave amplitude squared ($|\mathbf{E}|^2$).
- **Matter** (electrons, atoms, steel ball bearings) consisted solely of localized Newtonian mass points tracing deterministic trajectories $\mathbf{r}(t)$ with sharp position and momentum at every instant.

Between 1900 and 1927, four airtight laboratory experiments smashed that classical wall in both directions: **electromagnetic waves strike targets as localized energy–momentum lumps**, while **individual electrons diffract and interfere identically to waves**.

---

## 1. Planck Quanta, Einstein's Photoelectric Effect & Stopping Potential ($K_{\max} = hf - \phi$)

In classical continuum electrodynamics, an oscillating electric field $\mathbf{E}(t) = E_0 \cos(\omega t)\,\hat{\mathbf{x}}$ drives bound conduction electrons near a metal surface like tiny damped mass–spring oscillators. Therefore, classical theory makes **three crisp, testable predictions**:
1. Brightening a beam (raising electric field amplitude $E_0$) dumps more electromagnetic power $\propto E_0^2$ per square meter, so bright light of *any* color—even deep infrared or red—should boil electrons out with larger kinetic energy.
2. Under dim light, an electron should require a noticeable **warm-up lag** ($\sim \text{minutes}$ for ultra-faint ultraviolet beams over atomic cross-sections $\sim 10^{-20}\text{ m}^2$) to soak up enough joules to escape the metal lattice.
3. No sharp frequency cutoff $f_0$ should exist—only a threshold in beam intensity.

**Experimental Reality (Philipp Lenard 1902; Albert Einstein 1905; Robert Millikan 1916):**
Every single classical prediction failed completely:
- Below a sharp, metal-specific **cutoff frequency** $f_0$, blinding red floodlights eject **zero** electrons—even after hours of continuous irradiation!
- Above $f_0$, ultra-faint violet or ultraviolet pulses eject photoelectrons **instantaneously** (experimental upper limit $< 10^{-9}\text{ s}$ delay!).
- Raising optical brightness above $f_0$ increases the **number of ejected electrons per second** (photocurrent), while their maximum kinetic energy $K_{\max}$ remains locked strictly to frequency!

**Mechanical Engineering Analogy — Spring-Loaded Pressure Relief Valve / Snap-Through Latch:**
Think of an electron bound inside a crystal surface as resting behind a calibrated **mechanical pressure-relief valve** or **bistable snap-through latch** whose cracking energy is fixed at work function $\phi$. Tapping a relief valve with a million gentle $1.8\text{ eV}$ rubber-mallet taps per second never exceeds the $2.0\text{ eV}$ latch threshold: the beam reflects harmlessly as heat, releasing zero electrons. One single violet hammer strike carrying $3.1\text{ eV}$ cracks the latch cleanly on impact, imparting exact leftover kinetic energy $3.1 - 2.0 = 1.1\text{ eV}$! Increasing violet brightness merely fires *more* $3.1\text{ eV}$ hammers per second—increasing event rate without raising per-electron ceiling energy.

Einstein quantized light's energy exchange into indivisible packets (**photons**) governed by Planck's constant $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s} = 4.136 \times 10^{-15}\text{ eV}\cdot\text{s}$ (with reduced constant $\hbar = h/(2\pi) = 1.055 \times 10^{-34}\text{ J}\cdot\text{s}$):

$$E_\gamma = h f = \frac{hc}{\lambda} = \hbar \omega$$

Conservation of energy for one photon striking one bound surface electron gives **Einstein's Photoelectric Equation**:

$$K_{\max} = h f - \phi = e V_s \qquad (f \ge f_0 = \phi / h)$$

Here:
- $E_\gamma$ is the single-photon energy packet;
- $\phi$ is the surface **work function** (minimum energy needed to pull an electron across the metal's surface dipole barrier, typically $2\text{--}5\text{ eV}$ where $1\text{ eV} = 1.602 \times 10^{-19}\text{ J}$);
- $V_s$ is the reverse electrostatic **stopping potential** needed on a collector plate to turn the fastest ejected electrons ($K_{\max} = e V_s$) right back before hitting the ammeter;
- Note **why $K_{\max}$ is a maximum**: electrons knocked out from slightly deeper atomic layers suffer inelastic lattice collisions on the way out and exit with $0 \le K \le K_{\max}$, whereas surface electrons exit with full $K_{\max} = hf - \phi$.

> **Worked Example 1 — Red Floodlight vs. Dim Violet Beam on Potassium ($\phi = 2.0\text{ eV}$):**
> A potassium photocathode ($\phi = 2.0\text{ eV}$) sits inside a vacuum phototube illuminated separately by two beams.
> 1. **High-power red laser ($\lambda = 689\text{ nm}$, power $= 10\text{ W}$):**
>    $$E_{\gamma,\text{red}} = \frac{hc}{\lambda} = \frac{1240\text{ eV}\cdot\text{nm}}{689\text{ nm}} = \mathbf{1.80\text{ eV}}$$
>    Check threshold balance: $hf - \phi = 1.80 - 2.0 = -0.20\text{ eV} < 0$. Because a free electron outside the metal cannot carry negative kinetic energy, **$K_{\max} = 0\text{ eV}$** and photocurrent $= \mathbf{0\text{ A}}$—even at $10\text{ W}$ delivering $\sim 3.5 \times 10^{19}\text{ photons/s}$!
> 2. **Ultra-dim violet LED ($\lambda = 400\text{ nm}$, power $= 10^{-9}\text{ W}$):**
>    $$E_{\gamma,\text{violet}} = \frac{1240\text{ eV}\cdot\text{nm}}{400\text{ nm}} = \mathbf{3.10\text{ eV}}$$
>    Now $K_{\max} = 3.10 - 2.00 = \mathbf{1.10\text{ eV}}$, stopping voltage $V_s = \mathbf{1.10\text{ V}}$, and maximum electron speed is:
>    $$v_{\max} = \sqrt{\frac{2 K_{\max}}{m_e}} = \sqrt{\frac{2(1.10 \times 1.602 \times 10^{-19}\text{ J})}{9.109 \times 10^{-31}\text{ kg}}} \approx \mathbf{6.22 \times 10^5\text{ m/s}}$$
>    Notice also the cutoff wavelength for potassium: $\lambda_0 = \frac{hc}{\phi} = \frac{1240}{2.0} = \mathbf{620\text{ nm}}$ (orange). Anything redward of $620\text{ nm}$ cannot release a single electron!

### Compton Scattering: Proof That Photons Carry Real Linear Momentum ($p_\gamma = h/\lambda$)

Did light just *quantize its energy* when absorbed by metal, or does an electromagnetic wavepacket actually recoil like a billiard ball in free space? **Arthur Holly Compton (1923)** settled that question definitively by firing hard monochromatic X-rays (molybdenum $K_\alpha$ line, $\lambda_0 = 0.0709\text{ nm} \approx 17.5\text{ keV}$) at a graphite block containing nearly free valence electrons.

Classical Thomson scattering says an electron shakes strictly at the incident electromagnetic frequency $f$, re-radiating X-rays at the **exact same wavelength $\lambda' = \lambda_0$** at every scatter angle $\theta$. Experimentally, however, Compton measured **two peaks** at each angle (for example, $\Delta\lambda \approx 0.00243\text{ nm} = 0.0243\text{ \AA}$ at $\theta = 90^\circ$): a **modified (longer) shifted wavelength $\lambda'(\theta) > \lambda_0$** whose shift depended *exclusively* on scattering angle $\theta$—not on target material or beam intensity—plus an **unmodified peak at $\lambda_0$** caused by X-rays scattering coherently off tightly bound inner-shell electrons, where the entire carbon atom ($m_{\text{C}} \gg m_e$) recoils with negligible wavelength shift.

Treating the collision as **relativistic elastic two-body billiards** (conservation of energy $E_\gamma + m_e c^2 = E'_\gamma + \sqrt{(p_e c)^2 + (m_e c^2)^2}$ and conservation of 2D momentum $\mathbf{p}_\gamma = \mathbf{p}'_\gamma + \mathbf{p}_e$ with $p_\gamma = h/\lambda = E_\gamma/c$):

$$\Delta\lambda = \lambda' - \lambda = \frac{h}{m_e c}\bigl(1 - \cos\theta\bigr) = \lambda_C \bigl(1 - \cos\theta\bigr)$$

where the **electron Compton wavelength** $\lambda_C \equiv \frac{h}{m_e c} \approx 2.426 \times 10^{-12}\text{ m} = 0.00243\text{ nm}$ sets the characteristic quantum-electrodynamic length scale!

> **Worked Example 2 — X-Ray Compton Backscatter Energy Loss ($\theta = 180^\circ$):**
> Suppose an aerospace nondestructive X-ray scanner emits $E_\gamma = 100\text{ keV}$ ($\lambda = \frac{hc}{E_\gamma} = 0.01240\text{ nm}$) photons that Compton-backscatter at $\theta = 180^\circ$ off a light valence electron.
> 1. **Wavelength shift:** With $\cos(180^\circ) = -1$, $1 - \cos\theta = 2$, so:
>    $$\Delta\lambda = 2 \lambda_C = 2(0.002426\text{ nm}) = \mathbf{0.004852\text{ nm}}$$
> 2. **New wavelength & scattered photon energy:**
>    $$\lambda' = 0.01240 + 0.004852 = \mathbf{0.01725\text{ nm}} \implies E'_\gamma = \frac{1240\text{ eV}\cdot\text{nm}}{0.01725\text{ nm}} \approx \mathbf{71.9\text{ keV}}$$
> 3. **Electron recoil kinetic energy (Compton edge):** $K_e = E_\gamma - E'_\gamma = 100 - 71.9 = \mathbf{28.1\text{ keV}}$! Only photons carrying genuine linear momentum $p_\gamma = h/\lambda$ transfer this exact kinetic recoil!

<!-- FLOW_VISUAL: Photoelectric Threshold vs Single-Electron Double-Slit | Duration: 8s | Conceptual visualization contrasting sub-threshold red wave rejection vs violet photon electron ejection alongside single-electron interference build-up through a double slit -->

---

## 2. de Broglie Matter Waves ($\lambda_{\text{dB}} = h/p$) & Davisson–Germer Crystal Diffraction

In 1924, Louis de Broglie asked a breathtaking symmetry question in his doctoral thesis: *if massless electromagnetic waves carry particle momentum $p = h/\lambda$, might massive matter particles with momentum $p = mv$ equally possess an internal wave oscillation of wavelength $\lambda_{\text{dB}}$?*

$$\lambda_{\text{dB}} = \frac{h}{p} = \frac{h}{m v}$$

(Using non-relativistic kinetic energy $K = \frac{p^2}{2m} \implies p = \sqrt{2mK}$ whenever $v \ll c$, or relativistic $p = \sqrt{(K + mc^2)^2 - (mc^2)^2}/c$ at high beam voltages.)

Just three years later, **Clinton Davisson & Lester Germer (1927)** at Bell Labs accidentally annealed a crystalline nickel target after a vacuum flask cracked, turning fine-grained metal into macroscopic single-crystal grains with periodic atomic plane spacing $D_{\text{lat}}$. When they directed a $54\text{ V}$ electron beam at normal incidence onto the crystal face, they observed a sharp diffracted intensity peak at scattering angle $\phi = 50^\circ$—matching **Bragg diffraction** ($D_{\text{lat}}\sin\phi = m\lambda_{\text{dB}}$, where nickel surface atomic spacing $D_{\text{lat}} = 0.215\text{ nm}$ gives $0.215\sin 50^\circ \approx \mathbf{0.165\text{ nm}}$) identically to X-rays of the same wavelength!

> **Worked Example 3 — Three Orders of Magnitude Across Engineering: Baseball vs. $54\text{ V}$ Electron vs. $100\text{ keV}$ TEM Electron:**
> 1. **Macroscopic baseball ($m = 0.145\text{ kg}$, $v = 40\text{ m/s}$):**
>    $$p = (0.145)(40) = 5.80\text{ kg}\cdot\text{m/s} \implies \lambda_{\text{dB}} = \frac{6.626 \times 10^{-34}}{5.80} \approx \mathbf{1.14 \times 10^{-34}\text{ m}}$$
>    A proton nucleus is $\sim 10^{-15}\text{ m}$ across—nineteen orders of magnitude *larger* than this baseball's wavelength! In continuum structural mechanics, $\lambda_{\text{dB}}/L_{\text{beam}} \approx 0$ identically, so Newton's laws hold with zero measurable wave diffraction.
> 2. **Davisson–Germer $54\text{ V}$ electron ($m_e = 9.109 \times 10^{-31}\text{ kg}$, $e = 1.602 \times 10^{-19}\text{ C}$):**
>    $$K = eV = 54\text{ eV} = 8.651 \times 10^{-18}\text{ J}$$
>    $$p = \sqrt{2 m_e K} = \sqrt{2(9.109\times 10^{-31})(8.651\times 10^{-18})} = 3.970 \times 10^{-24}\text{ kg}\cdot\text{m/s}$$
>    $$\lambda_{\text{dB}} = \frac{6.626 \times 10^{-34}}{3.970 \times 10^{-24}} = \mathbf{0.167\text{ nm}}$$
>    Notice how $\lambda_{\text{dB}} \approx 0.167\text{ nm}$ matches the $0.165\text{ nm}$ nickel Bragg measurement within $\sim 1\%$!
> 3. **Why materials engineers use Transmission Electron Microscopes (TEM) instead of optical microscopes ($V = 100\text{ kV}$):**
>    Visible violet light stops resolving features smaller than $\sim 200\text{ nm}$ because diffraction blurs apertures smaller than $\lambda/2$. Accelerating an electron across $100\text{ kV}$ yields (even non-relativistically) $\lambda_{\text{dB}} \approx \frac{1.226\text{ nm}}{\sqrt{100{,}000}} \approx 0.0039\text{ nm}$ ($3.7\text{ pm}$ relativistically)—over $50{,}000\times$ shorter than optical light, letting materials scientists image single dislocation cores in alloys!

---

## 3. Single-Electron Double-Slit Interference, Fringe Geometry & Which-Way Collapse

Richard Feynman famously called the **double-slit experiment with single electrons** *"the central mystery of quantum mechanics."* Imagine firing electrons **one at a time** (slowly enough that only *one* electron sits inside the vacuum chamber between gun and detector at any microsecond!) toward a barrier pierced by two narrow parallel slits separated by center-to-center spacing $d$, facing a fluorescent/pixel detector screen a distance $D \gg d$ behind the barrier.

**Look closely at BOTH aspects of the experimental movie:**
1. **Individual arrival is 100% particle-like:** Each electron lights up **exactly one microscopic dot** on the phosphor screen—never half a smear across the detector! (Even if you turn intensity down to one electron per minute, each hit stays quantized as a single dot.)
2. **Accumulated pattern after $N = 10{,}000$ single electrons is 100% wave-like:** As individual dots pile up, they do NOT form two rounded classical mounds behind Slit 1 and Slit 2. Instead, they trace bright constructive **interference fringes** separated by **completely dark dead bands where hitting probability drops to ZERO**!
3. **Wait—shut Slit 2!** Electrons arrive cleanly at those previously dark dead zones! **Opening a second path somehow prevented electrons from reaching points on the screen they previously hit freely.** Clearly no electron traveled classically like a billiard ball through "either Slit 1 alone or Slit 2 alone": each individual electron propagated simultaneously as a complex probability wave through **both slits** and interfered *with itself*!

Mathematically (Shankar Lecture 19): denote by $\psi_1(y)$ the complex probability amplitude arriving at screen height $y$ if only Slit 1 is open, and $\psi_2(y)$ the amplitude if only Slit 2 is open. When **both slits are open and NO detector records which slit the electron took**, quantum mechanics instructs us to **add complex amplitudes BEFORE squaring**:

$$P_{12}(y) = \lvert \psi_1(y) + \psi_2(y) \rvert^2 = \lvert\psi_1(y)\rvert^2 + \lvert\psi_2(y)\rvert^2 + 2\,\text{Re}\bigl(\psi_1^*(y)\psi_2(y)\bigr)$$

For narrow identical slits in the far-field Fraunhofer regime ($D \gg d, y$) with path-length difference $\Delta r \approx d \sin\theta \approx d\,y/D$, the relative wave phase shift is $\Delta\phi(y) = \frac{2\pi}{\lambda_{\text{dB}}}\Delta r \approx \frac{2\pi d\,y}{\lambda_{\text{dB}} D}$. Setting single-slit intensities equal ($I_0 = |\psi_1|^2 = |\psi_2|^2$) simplifies $P_{12}(y)$ to:

$$P_{12}(y) = 2 I_0 \bigl(1 + \cos\Delta\phi(y)\bigr) = 4 I_0 \cos^2\!\left(\frac{\pi d\,y}{\lambda_{\text{dB}} D}\right)$$

Notice immediately:
- **Bright maxima ($\Delta\phi = 2\pi m$, integer $m = 0, \pm 1, \pm 2, \dots$):** $y_m = m \frac{\lambda_{\text{dB}} D}{d}$, so adjacent fringe separation is $\Delta y = \frac{\lambda_{\text{dB}} D}{d}$, and peak probability density reaches **$4 I_0$**—double the classical sum $2 I_0$!
- **Destructive dark nulls ($\Delta\phi = (2m + 1)\pi$):** Halfway between bright peaks at $y = \left(m + \frac{1}{2}\right)\frac{\lambda_{\text{dB}} D}{d}$, $\cos\Delta\phi = -1$, so **$P_{12}(y) = 0$ identically**!

> **Worked Example 4 — Quantitative Numbers: Peaks, Dead Zones & Cryo-Electron Slit Spacing:**
> 1. **Amplitude Check ($|\psi_1| = |\psi_2| = 0.5$ at center screen):**
>    - Single slit alone: $P_1 = |\psi_1|^2 = 0.25$, $P_2 = |\psi_2|^2 = 0.25$.
>    - Classical billiard balls: $P_{\text{class}} = P_1 + P_2 = \mathbf{0.50}$ everywhere.
>    - Quantum bright peak ($\Delta\phi = 0$, $\psi_1 = \psi_2 = +0.5$): $P_{12} = |0.5 + 0.5|^2 = 1.0^2 = \mathbf{1.00}$ ($2\times$ classical sum!).
>    - Quantum dark null ($\Delta\phi = \pi$, $\psi_1 = +0.5, \psi_2 = -0.5$): $P_{12} = |0.5 - 0.5|^2 = \mathbf{0.00}$ (**strictly zero**!).
> 2. **Detector Fringe Spacing for $54\text{ eV}$ Electrons ($\lambda_{\text{dB}} = 0.167\text{ nm}$):**
>    Suppose an electron biprism / nanofabricated silicon-nitride slit pair has center spacing $d = 200\text{ nm}$ and downstream camera distance $D = 1.0\text{ m}$. What is the fringe pitch on the camera?
>    $$\Delta y = \frac{\lambda_{\text{dB}} D}{d} = \frac{(0.167 \times 10^{-9}\text{ m})(1.0\text{ m})}{200 \times 10^{-9}\text{ m}} = 0.835 \times 10^{-3}\text{ m} = \mathbf{0.835\text{ mm}}$$
>    Nearly a **full millimeter** between adjacent bright electron bands—easily visible on a standard MCP phosphor camera!

### Now Switch ON a "Which-Way" Laser Sensor at Slit 1: Entanglement & Bohr Complementarity

What happens if an inquisitive engineer parks a sensitive laser beam right behind Slit 1 to log a timestamp (`Slit 1` vs. `Slit 2`) before each electron hits the screen?

In our full Hilbert space (previewing Module 3!), the electron's path state couples orthogonally with orthogonal detector states $\lvert \text{det}_1\rangle$ (slit 1 triggered) and $\lvert \text{det}_2\rangle$ (slit 2 triggered):

$$\lvert \Psi_{\text{total}}(y)\rangle = \psi_1(y)\lvert \text{det}_1\rangle + \psi_2(y)\lvert \text{det}_2\rangle \qquad (\langle \text{det}_1 \vert \text{det}_2\rangle = 0)$$

Compute total probability $\langle \Psi_{\text{total}}\vert \Psi_{\text{total}}\rangle$: because $\langle \text{det}_1 \vert \text{det}_2\rangle = 0$, the interference cross-term **vanishes cleanly by orthogonality**:

$$P_{\text{which-way}}(y) = \lvert\psi_1(y)\rvert^2 \langle\text{det}_1\vert\text{det}_1\rangle + \lvert\psi_2(y)\rvert^2 \langle\text{det}_2\vert\text{det}_2\rangle + 2\,\text{Re}\!\Bigl(\psi_1^*\psi_2 \underbrace{\langle\text{det}_1\vert\text{det}_2\rangle}_{=\,0}\Bigr) = P_1(y) + P_2(y)$$

Even more generally, if the detector only partially distinguishes the paths ($\lvert\langle\text{det}_1\vert\text{det}_2\rangle\rvert \equiv \sqrt{1 - D_{\text{which}}^2} \in [0, 1]$), fringe contrast **visibility** $V = \frac{P_{\max} - P_{\min}}{P_{\max} + P_{\min}}$ and which-way distinguishability $D_{\text{which}}$ obey **Englert–Greenberger–Yasin Wave–Particle Duality**:

$$D_{\text{which}}^2 + V^2 \le 1$$

- Full path knowledge ($D_{\text{which}} = 1$) forces $V = 0$ (zero interference fringes!).
- Perfect fringes ($V = 1$) force $D_{\text{which}} = 0$ (zero which-path knowledge!).
- Crucially, this holds **even if you build an ultra-gentle sensor or choose never to read its memory file**: once the physical interaction stamps orthogonal environmental records (photons scattered, phonon kicked, spin flipped), the off-diagonal cross-term disappears identically—this is **quantum decoherence**, the central engineering adversary in Module 3!

<!-- FLOW_VISUAL: Which-Way Detector Destroying Electron Interference | Duration: 8s | Conceptual visualization showing crisp bright and dark electron interference fringes dissolving into two classical single-slit mounds the instant a glowing laser sensor tags Slit 1 -->

---

## 4. Exact Fourier Wavepacket Proof of Heisenberg Uncertainty ($\Delta x\,\Delta p \ge \hbar/2$) & Wave Dispersion

Many engineering textbooks mistakenly summarize Heisenberg's Uncertainty Principle as *"measurement recoil from a heavy optical microscope photon knocks a tiny electron off course."* While microscope recoil happens in sloppy experiments, **that is NOT why $\Delta x\,\Delta p \ge \hbar/2$ holds**!

As Shankar stresses (Lecture 20), even **before any instrument touches the particle**, a particle prepared in a spatial wave state $\psi(x)$ is *simultaneously* its wavenumber spectrum $\tilde{\psi}(k)$ via the exact **Fourier Transform Pair**:

$$\psi(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{+\infty} \tilde{\psi}(k)\, e^{ikx}\, dk, \qquad \tilde{\psi}(k) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{+\infty} \psi(x)\, e^{-ikx}\, dx$$

Check what happens mathematically to a **Gaussian wavepacket** of standard deviation $\Delta x$ centered around $x=0$ with carrier momentum $p_0 = \hbar k_0$:

$$\psi(x) = \frac{1}{(2\pi\,\Delta x^2)^{1/4}} \exp\!\left(-\frac{x^2}{4\,\Delta x^2} + i k_0 x\right)$$

Check normalization first: $|\psi(x)|^2 = \frac{1}{\sqrt{2\pi}\,\Delta x} e^{-x^2/(2\,\Delta x^2)}$, a textbook Gaussian probability density with mean $\langle x\rangle = 0$ and exact standard deviation $\sigma_x = \Delta x$!

Now compute its exact Fourier transform $\tilde{\psi}(k)$ by completing the square inside the exponent $\int_{-\infty}^{+\infty} e^{-a x^2 + b x}\,dx = \sqrt{\frac{\pi}{a}} e^{b^2/(4a)}$ with $a = \frac{1}{4\,\Delta x^2}$ and $b = -i(k - k_0)$:

$$\tilde{\psi}(k) = \left(\frac{2\,\Delta x^2}{\pi}\right)^{1/4} \exp\!\Bigl(-(k - k_0)^2\,\Delta x^2\Bigr)$$

Square $\lvert\tilde{\psi}(k)\rvert^2$ and compare against standard Gaussian variance formula $\exp\bigl(-(k-k_0)^2/(2\,\Delta k^2)\bigr)$:

$$2\,\Delta x^2 = \frac{1}{2\,\Delta k^2} \implies \Delta k = \frac{1}{2\,\Delta x} \implies \Delta x \cdot \Delta k = \frac{1}{2}$$

Multiply both sides by Planck's reduced constant $\hbar$ using de Broglie momentum $p = \hbar k$ ($\Delta p = \hbar\,\Delta k$):

$$\boxed{\Delta x \cdot \Delta p = \frac{\hbar}{2}} \qquad \text{and for ANY non-Gaussian waveform, } \qquad \boxed{\Delta x \cdot \Delta p \ge \frac{\hbar}{2}}$$

Every vibration and signal-processing engineer knows this exact theorem under a different name: **Gabor Time–Frequency Bandwidth Uncertainty ($\Delta t\,\Delta\omega \ge 1/2$)**! Try striking an aluminum truss with a modal impact hammer: a broad rubber-tip hit (long $\Delta t$) excites only the lowest bending mode (narrow frequency peak $\Delta\omega$), whereas an ultra-short hardened steel-tip impulse ($\Delta t \to 0$) blasts uniform energy across high harmonics (huge $\Delta\omega$). A function simply **cannot** be arbitrarily localized in *both* $x$-space and Fourier $k$-space simultaneously!

| Mechanical / Signal Engineering Domain | Dual Transform Pair | Exact Fundamental Trade-Off | Physical Meaning |
| :--- | :--- | :--- | :--- |
| Impact hammer modal FFT test | Time $\Delta t$ & Frequency $\Delta\omega$ | $\Delta t \cdot \Delta\omega \ge \frac{1}{2}$ | Short shock pulse forces wide modal bandwidth |
| Radar / RF chirp pulse shaping | Pulse duration $\Delta t$ & Bandwidth $\Delta f$ | $\Delta t \cdot \Delta f \ge \frac{1}{4\pi}$ | Narrow range gate requires GHz frequency sweep |
| **Quantum matter wavepacket** | **Position $\Delta x$ & Momentum $\Delta p = \hbar k$** | **$\Delta x \cdot \Delta p \ge \frac{\hbar}{2}$** | Tight spatial confinement forces broad momentum spread |

### Group Velocity vs. Wavepacket Dispersion in Free Space

What happens as a localized Gaussian electron wavepacket of initial width $\sigma_0$ propagates freely in vacuum ($V(x) = 0$)?
In quantum mechanics, energy–momentum obeys non-relativistic quadratic dispersion:

$$E = \hbar\omega(k) = \frac{p^2}{2m} = \frac{\hbar^2 k^2}{2m} \implies \omega(k) = \frac{\hbar k^2}{2m}$$

Look carefully at the **two distinct wave speeds**:
- **Phase velocity** of an individual plane-wave ripple: $v_p = \frac{\omega}{k} = \frac{\hbar k}{2m} = \frac{v_{\text{classical}}}{2}$ (half particle speed!).
- **Group velocity** of the localized probability hump (packet envelope!):
  $$v_g = \frac{d\omega}{dk} = \frac{\hbar k}{m} = \frac{p}{m} = v_{\text{classical}}$$
  The probability packet **always travels at classical velocity** $p/m$!
- **Free Wavepacket Spreading (Dispersion):** Because higher-$k$ Fourier components travel slightly faster ($v_g(k) = \hbar k/m$ increases linearly with $k$, just like flexural waves in an Euler–Bernoulli structural beam where $\omega \propto k^2$!), the Gaussian wavepacket **widens inexorably over time $t$**:
  $$\Delta x(t) = \sigma_0 \sqrt{1 + \left(\frac{\hbar t}{2 m \sigma_0^2}\right)^2}$$
  A tightly localized electron ($\sigma_0 = 0.1\text{ nm}$) explodes outward at ballistic speed $\Delta v = \Delta p/m \approx \frac{\hbar}{2 m_e \sigma_0} \approx 5.8 \times 10^5\text{ m/s}$—doubling its width in less than **one femtosecond** ($10^{-15}\text{ s}$)—whereas a macroscopic $1\text{ g}$ ball bearing localized to $1\,\mu\text{m}$ takes $\approx 6\times 10^{11}\text{ years}$ (still $\approx 44\times$ the $13.8\text{ Gyr}$ age of the universe!) to spread by $\sqrt{2}$!

> **Worked Example 5 — Minimum Velocity Uncertainty of an Electron vs. a Dust Speck:**
> 1. **Conduction electron confined to a $1.0\text{ nm}$ quantum dot ($\Delta x = 1.0 \times 10^{-9}\text{ m}$):**
>    $$\Delta p_{\min} = \frac{\hbar}{2\,\Delta x} = \frac{1.055 \times 10^{-34}}{2(1.0 \times 10^{-9})} = 5.275 \times 10^{-26}\text{ kg}\cdot\text{m/s}$$
>    $$\Delta v_{\min} = \frac{\Delta p_{\min}}{m_e} = \frac{5.275 \times 10^{-26}}{9.109 \times 10^{-31}} \approx \mathbf{5.79 \times 10^4\text{ m/s}} \quad (\sim 58\text{ km/s}!)$$
>    Even cooled to microkelvin temperature, an electron inside a $1\text{ nm}$ silicon transistor channel carries irrepressible quantum zero-point kinetic agitation!
> 2. **Micrometer silica dust grain ($m = 10^{-15}\text{ kg}$) confined within $\Delta x = 1.0\text{ \mu m} = 10^{-6}\text{ m}$:**
>    $$\Delta v_{\min} = \frac{1.055 \times 10^{-34}}{2(10^{-15})(10^{-6})} \approx \mathbf{5.28 \times 10^{-14}\text{ m/s}}$$
>    Sub-picometer per second—totally negligible compared to room-temperature Brownian thermal jitter ($\sim\text{mm/s}$)!

<!-- FLOW_VISUAL: Fourier Wave-Packet Position Momentum Trade-Off | Duration: 8s | Conceptual visualization pairing a crisp narrow localized wave pulse with a broad spread of constituent Fourier wavelength ripples alongside a sharp pure sine wave spread across all space -->

---

## 5. Physics Integrity & Simulation Boundaries

Keep our engineering boundary crystal clear across every tool in this course:
- **Conceptual Visualizations (`media/flow_videos/` & Google Flow tags):** Stylized animations illustrating single-electron accumulation, which-way laser decoherence, and Fourier bandwidth help build geometric mental models—they do **not** run a time-dependent PDE integrator or generate quantitative fringe intensities.
- **Exact Numerical Simulations (`projects/project_01b_quantum_mechanics_waves_and_spin/` & `web/lesson_qm_01.html`):** All reported numbers ($K_{\max}$, $\lambda_{\text{dB}}$, Bragg angles, complex double-slit $P_{12}(y) = |\psi_1+\psi_2|^2$ visibility sweeps, and Gaussian Fourier packet integrals $\Delta x\,\Delta p = \hbar/2$) are computed directly from exact analytical and discrete FFT NumPy solvers verifying $\int |\psi|^2 dx = 1$ to $10^{-12}$ floating-point precision.

---

## 6. Formula & Concept Quick-Reference Cheat Sheet

| Quantity / Law | Exact Equation | Units / Scale | Mechanical Engineering Twin |
| :--- | :--- | :--- | :--- |
| Photon energy | $E_\gamma = hf = hc/\lambda = \hbar\omega$ | $\text{J}$ or $\text{eV}$ ($hc \approx 1240\text{ eV}\cdot\text{nm}$) | Discrete high-frequency impact hammer packet |
| Photoelectric threshold | $K_{\max} = hf - \phi = eV_s$ ($f \ge \phi/h$) | $\text{eV}$, Volts ($V_s$) | Calibrated pressure-relief cracking threshold |
| Compton shift | $\Delta\lambda = \frac{h}{m_e c}(1 - \cos\theta)$ | $\lambda_C \approx 2.426\text{ pm}$ | Relativistic 2-body elastic billiard recoil |
| de Broglie matter wave | $\lambda_{\text{dB}} = h/p = h/(mv)$ | $\text{m}$ or $\text{nm}$ | Ultrasonic/acoustic wave when $\lambda \sim L_{\text{feature}}$ |
| Double-slit probability | $P_{12} = \lvert\psi_1+\psi_2\rvert^2 = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\Delta\phi$ | Dimensionless density | Coherent acoustic pressure summation $(p_1+p_2)^2$ |
| Fringe separation ($D \gg d$) | $\Delta y = \lambda_{\text{dB}} D / d$ | $\text{m}$ or $\text{mm}$ | Spatial interference nodal pitch on test screen |
| Which-way visibility bound | $D_{\text{which}}^2 + V^2 \le 1$ | Dimensionless $[0,1]$ | Tagged incoherent power sum $I_1 + I_2$ ($V=0$) |
| Heisenberg / Fourier bound | $\Delta x\,\Delta p \ge \hbar/2$ (exact $\hbar/2$ for Gaussian) | $\text{J}\cdot\text{s}$ | Impact FFT Gabor limit $\Delta t\,\Delta\omega \ge 1/2$ |
| Free packet group speed & spread | $v_g = d\omega/dk = p/m$, $\Delta x(t) = \sigma_0\sqrt{1+(\hbar t/(2m\sigma_0^2))^2}$ | $\text{m/s}$, $\text{m}$ | Flexural beam Euler–Bernoulli dispersion ($\omega \propto k^2$) |

---

## 7. Common Misconceptions & Engineering Pitfalls

| Misconception | Why It Fails | Correct Quantum Principle |
| :--- | :--- | :--- |
| *"Dim light takes longer to warm an electron before ejecting it."* | Assumes optical energy arrives continuously over atomic areas, contradicting instant $<1\text{ ns}$ ejection and strict cutoff $f_0$. | Energy arrives in discrete quanta $hf$; either a single photon crosses $\phi$ instantaneously or $0$ electrons leave. |
| *"Increasing red light wattage raises electron speed $K_{\max}$."* | Intensity only boosts photon count per second, NOT single-photon energy $hf$. | $K_{\max} = hf - \phi$ depends linearly on frequency; higher power only scales photocurrent above cutoff $f_0$. |
| *"Double-slit interference only works when a bright beam of many electrons bounces off each other."* | Interference fringes persist when firing **one electron per minute**! | Single particles propagate as superposed complex amplitudes $\psi_1 + \psi_2$ and interfere with themselves. |
| *"Which-way collapse happens because humans look at the screen."* | Human consciousness plays zero role; irreversible physical coupling destroys phase coherence. | Whenever an external sensor records path info ($\langle \text{det}_1 \vert \text{det}_2\rangle = 0$), the cross-term $2\,\text{Re}(\psi_1^*\psi_2)$ drops to $0$—even untouched by humans. |
| *"Heisenberg uncertainty is just sensor measurement clumsiness."* | Holds already for a pure, undisturbed Gaussian Fourier state before any probe arrives. | $p = \hbar k$ links momentum to spatial frequency, locking $\Delta x\,\Delta k \ge 1/2$ as an exact wave theorem. |

---

## 8. Self-Check Practice Problems (Worked Step-by-Step)

### Problem 1 — Photoelectric Stopping Voltage & Cutoff Wavelength Design
An aerospace UV flame sensor uses a cesium-coated cathode with work function $\phi = 2.14\text{ eV}$. Ultraviolet light of wavelength $\lambda = 254\text{ nm}$ (mercury UV line) illuminates the plate.
1. Compute single-photon energy $E_\gamma$ in $\text{eV}$.
2. Find the stopping potential $V_s$ needed to arrest all photoelectrons, and the maximum speed $v_{\max}$ of escaping electrons.
3. Determine the longest wavelength $\lambda_{\max}$ above which the bare Cs cathode stops responding, and state whether bare Cs is truly solar-blind.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Photon energy:** Using $hc = 1240\text{ eV}\cdot\text{nm}$:
   $$E_\gamma = \frac{1240\text{ eV}\cdot\text{nm}}{254\text{ nm}} \approx \mathbf{4.88\text{ eV}}$$
2. **Stopping potential & velocity:** Subtract the surface barrier $\phi = 2.14\text{ eV}$:
   $$K_{\max} = E_\gamma - \phi = 4.88 - 2.14 = \mathbf{2.74\text{ eV}} \implies V_s = \mathbf{2.74\text{ V}}$$
   Convert to joules: $K_{\max} = 2.74 \times 1.602 \times 10^{-19} = 4.39 \times 10^{-19}\text{ J}$:
   $$v_{\max} = \sqrt{\frac{2 K_{\max}}{m_e}} = \sqrt{\frac{2(4.39 \times 10^{-19})}{9.109 \times 10^{-31}}} \approx \mathbf{9.82 \times 10^5\text{ m/s}}$$
3. **Cutoff wavelength (not solar-blind):** At threshold $K_{\max} = 0$, $hf_0 = hc/\lambda_{\max} = \phi$:
   $$\lambda_{\max} = \frac{hc}{\phi} = \frac{1240\text{ eV}\cdot\text{nm}}{2.14\text{ eV}} \approx \mathbf{579\text{ nm}}$$
   Because $579\text{ nm}$ is **yellow visible light**, a bare Cs cathode blocks only orange, red, and infrared radiation longer than $579\text{ nm}$ and is **NOT solar-blind**—it still responds to UV, violet, blue, green, and yellow sunlight. A true solar-blind UV flame sensor requires $\phi \gtrsim 4.3\text{--}4.4\text{ eV}$ (cutoff $\lambda_{\max} \lesssim 280\text{--}290\text{ nm}$, e.g., $\text{Cs}_2\text{Te}$ or wide-bandgap semiconductors) or a deep-UV bandpass filter.

</details>

---

### Problem 2 — Davisson–Germer Crystal Diffraction & Thermal-Neutron Wavelength Matching
You want to probe residual stresses inside a steel turbine blade alloy whose crystal lattice plane spacing is $d_{\text{steel}} = 0.203\text{ nm}$ using neutrons ($m_n = 1.675 \times 10^{-27}\text{ kg}$) whose de Broglie wavelength matches $\lambda_{\text{dB}} = 0.150\text{ nm}$ (thermal-neutron diffractometer).
1. Calculate the required neutron momentum $p$ and speed $v$.
2. Find the kinetic energy $K$ of these neutrons in $\text{meV}$ ($1\text{ meV} = 10^{-3}\text{ eV}$) and equivalent effective beam temperature $T \approx K / k_B$ ($k_B = 8.617 \times 10^{-5}\text{ eV/K}$), classifying the neutron regime (and explaining why liquid-hydrogen cold moderators are not used for this steel Bragg line).
3. Compute the first-order Bragg diffraction angle $\theta_{\text{Bragg}}$ using $2 d_{\text{steel}}\sin\theta_{\text{Bragg}} = \lambda_{\text{dB}}$.

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Momentum & velocity:**
   $$p = \frac{h}{\lambda_{\text{dB}}} = \frac{6.626 \times 10^{-34}\text{ J}\cdot\text{s}}{0.150 \times 10^{-9}\text{ m}} = \mathbf{4.417 \times 10^{-24}\text{ kg}\cdot\text{m/s}}$$
   $$v = \frac{p}{m_n} = \frac{4.417 \times 10^{-24}}{1.675 \times 10^{-27}} \approx \mathbf{2637\text{ m/s}}$$
2. **Kinetic energy & thermal equivalent:**
   $$K = \frac{p^2}{2 m_n} = \frac{(4.417 \times 10^{-24})^2}{2(1.675 \times 10^{-27})} = 5.825 \times 10^{-21}\text{ J} = \frac{5.825 \times 10^{-21}}{1.602 \times 10^{-19}}\text{ eV} \approx \mathbf{36.4\text{ meV}}$$
   Effective temperature scale: $T \approx \frac{0.0364\text{ eV}}{8.617 \times 10^{-5}\text{ eV/K}} \approx \mathbf{422\text{ K}}$ (thermal neutron regime—room-temperature moderation naturally produces $\sim 25\text{--}40\text{ meV}$ neutrons that match crystal lattices and penetrate deeply into steel. By contrast, cold neutrons from liquid-hydrogen moderators have $K < 5\text{ meV}$ and $\lambda > 0.4\text{ nm}$, which cannot satisfy first-order Bragg diffraction $2 d_{\text{steel}}\sin\theta = \lambda$ for $d_{\text{steel}} = 0.203\text{ nm}$ since $2d_{\text{steel}} = 0.406\text{ nm}$. A $0.150\text{ nm}$ electron requires only $\approx 67\text{ eV}$ and penetrates only surface layers; multi-keV applies to X-ray photons of $\lambda = 0.150\text{ nm}$, where $E_\gamma \approx 8.3\text{ keV}$).
3. **First-order Bragg angle:**
   $$\sin\theta_{\text{Bragg}} = \frac{\lambda_{\text{dB}}}{2 d_{\text{steel}}} = \frac{0.150\text{ nm}}{2(0.203\text{ nm})} = 0.3695 \implies \theta_{\text{Bragg}} \approx \mathbf{21.68^\circ}$$

</details>

---

### Problem 3 — Unbalanced Double-Slit Interference & Fringe Visibility ($I_1 \neq I_2$)
Suppose partial oxide contamination dims Slit 2 so that at the screen, Slit 1 alone gives single-slit probability $P_1 = 0.36$ while Slit 2 alone gives $P_2 = 0.04$ ($\psi_1 = 0.60$, $\psi_2 = 0.20 e^{i\Delta\phi}$).
1. Compute the bright constructive peak $P_{\max}$ ($\Delta\phi = 0$) and dark destructive trough $P_{\min}$ ($\Delta\phi = \pi$). Does $P_{\min}$ still hit zero?
2. Compute the **fringe visibility** $V = \frac{P_{\max} - P_{\min}}{P_{\max} + P_{\min}}$ and verify $V < 1$.
3. What would the incoherent (which-way laser ON) probability be everywhere across this central zone?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Bright peak & non-zero dark trough:**
   - At $\Delta\phi = 0$: $P_{\max} = \lvert 0.60 + 0.20\rvert^2 = (0.80)^2 = \mathbf{0.64}$.
   - At $\Delta\phi = \pi$: $P_{\min} = \lvert 0.60 - 0.20\rvert^2 = (0.40)^2 = \mathbf{0.16}$.
   Notice $P_{\min} = 0.16 \neq 0$! Just like two unbalanced acoustic speakers, unequal slit amplitudes leave residual wave intensity in the destructive troughs.
2. **Fringe visibility:**
   $$V = \frac{0.64 - 0.16}{0.64 + 0.16} = \frac{0.48}{0.80} = \mathbf{0.60} = 60\% < 1$$
   Note the exact formula $V = \frac{2\sqrt{P_1 P_2}}{P_1 + P_2} = \frac{2\sqrt{0.36 \times 0.04}}{0.40} = \frac{0.24}{0.40} = 0.60$—showing partial distinguishability of amplitudes automatically caps fringe contrast even before turning on any laser sensor!
3. **Incoherent (which-way) limit:** With the cross-term eliminated, probability flattens to $P_1 + P_2 = 0.36 + 0.04 = \mathbf{0.40}$ everywhere (notice the midpoint between $P_{\max} = 0.64$ and $P_{\min} = 0.16$ is exact average $0.40$, proving interference redistributes detection probability without creating or destroying total particle flux!).

</details>

---

### Problem 4 — Gaussian Wavepacket Spread Inside an Electron-Beam Lithography Tool
An electron-beam lithography gun focuses an electron into a transverse Gaussian spot of initial RMS half-width $\sigma_0 = 5.0\text{ nm}$ ($5.0 \times 10^{-9}\text{ m}$).
1. Calculate its exact initial transverse momentum spread $\Delta p$ and transverse velocity spread $\Delta v_x = \Delta p / m_e$.
2. Using free-space dispersion $\Delta x(t) = \sigma_0 \sqrt{1 + \left(\frac{\hbar t}{2 m_e \sigma_0^2}\right)^2}$, find the spot width after flight time $t = 1.0 \times 10^{-11}\text{ s}$ ($10\text{ ps}$).
3. Does a heavier gallium ion ($\text{Ga}^+$, $m_{\text{Ga}} \approx 1.158 \times 10^{-25}\text{ kg}$) focused to the exact same $\sigma_0 = 5.0\text{ nm}$ spread noticeably over $10\text{ ps}$? Explain why!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Exact Gaussian Heisenberg limit:** Because a Gaussian wavepacket saturates the inequality identically:
   $$\Delta p = \frac{\hbar}{2\sigma_0} = \frac{1.055 \times 10^{-34}}{2(5.0 \times 10^{-9})} = \mathbf{1.055 \times 10^{-26}\text{ kg}\cdot\text{m/s}}$$
   $$\Delta v_x = \frac{1.055 \times 10^{-26}}{9.109 \times 10^{-31}} \approx \mathbf{11{,}582\text{ m/s}}$$
2. **Electron beam spread after $t = 10\text{ ps}$:** Compute the dimensionless spreading parameter $\tau = \frac{\hbar t}{2 m_e \sigma_0^2}$:
   $$\tau = \frac{(1.055 \times 10^{-34})(1.0 \times 10^{-11})}{2(9.109 \times 10^{-31})(5.0 \times 10^{-9})^2} = \frac{1.055 \times 10^{-45}}{4.555 \times 10^{-47}} \approx 23.16$$
   $$\Delta x(10\text{ ps}) = 5.0\text{ nm}\times\sqrt{1 + 23.16^2} \approx 5.0\text{ nm}\times 23.18 \approx \mathbf{115.9\text{ nm}}$$
   Wait—look at the physical intuition check: $\Delta v_x \cdot t = (11{,}582\text{ m/s})(10^{-11}\text{ s}) = \mathbf{115.8\text{ nm}}$! That asymptotic linear cone $\Delta v_x \cdot t$ matches the exact Schrödinger dispersion root cleanly!
3. **Heavy Gallium FIB comparison:** Replace $m_e$ with $m_{\text{Ga}} = 1.158 \times 10^{-25}\text{ kg}$ ($\approx 127{,}100\, m_e$):
   $$\tau_{\text{Ga}} = \frac{23.16}{127{,}100} \approx 1.82 \times 10^{-4} \implies \Delta x_{\text{Ga}}(10\text{ ps}) \approx 5.0\text{ nm}\times\sqrt{1 + 3.3\times 10^{-8}} \approx \mathbf{5.0000001\text{ nm}}$$
   Virtually zero quantum diffraction spreading! That huge mass suppresses transverse de Broglie spreading by five orders of magnitude, explaining why Focused Ion Beams (FIB) hold nanometer spatial precision!

</details>

---

## 9. Summary & Bridge Forward to Lesson 2.2 (Stern–Gerlach & Spin-1/2)
- **Light & Matter Dualism:** Electromagnetic waves exchange discrete quanta ($E_\gamma = hf$, $p_\gamma = h/\lambda$, proven by photoelectric threshold and Compton recoil), while electrons and neutrons diffract and interfere with wavelength $\lambda_{\text{dB}} = h/p$.
- **Interference & Decoherence:** Unobserved paths sum complex amplitudes before squaring ($|\psi_1+\psi_2|^2$); any physical which-way record erases interference ($D_{\text{which}}^2 + V^2 \le 1$).
- **Fourier Uncertainty:** $\Delta x\,\Delta p \ge \hbar/2$ is an intrinsic Fourier property of localized wavepackets ($p = \hbar k$), accompanied by free-space ballistic wave dispersion at speed $\Delta p/m$.
- **Verify Numerically:** Inspect `projects/project_01b_quantum_mechanics_waves_and_spin/` (`lesson_qm_01_wave_particle_duality.png`) and experiment with the live double-slit `<canvas>` simulator in `web/lesson_qm_01.html`.
- **Next Up (Lesson 2.2 — Stern–Gerlach & Spin-1/2):** Now we leave continuous space for a moment and step into Leonard Susskind and Allan Adams's crisp **2-level spin-1/2 laboratory**—discovering how firing neutral silver atoms through an inhomogeneous magnetic field exposes discrete quantum eigenstates ($\pm \hbar/2$) and gives hardware engineers their very first physical qubit!
