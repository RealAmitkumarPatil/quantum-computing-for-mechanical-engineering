# Module 4, Lesson 3: BB84 Quantum Cryptography & Physical Qubit Hardware Engineering

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 4 — Core Quantum Algorithms, Cryptography & Physical Hardware  
**Estimated Reading & Problem Time:** 75–90 minutes  
**University Alignment:** MIT 8.370 / 18.435, UC Berkeley CS 191, Stanford EE 222, DelftX / TU Delft QIST4310  
**Paired Interactive Lab:** `web/lesson_algo_03.html` (`BB84 Eavesdropper QBER & Physical Hardware Comparator`)

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Trace the **BB84 Quantum Key Distribution (QKD)** protocol end-to-end: Alice's random $Z/X$ basis preparation ($\lvert 0\rangle, \lvert 1\rangle, \lvert +\rangle, \lvert -\rangle$), Bob's independent $Z/X$ basis measurement, public basis **sifting** ($50\%$ raw key retention), and classical privacy amplification.
2. Derive **exact Eve intercept-resend security detection**: proving that an attacker who intercepts and re-transmits qubits introduces an exact **$25\%$ Quantum Bit Error Rate (QBER)** on sifted bits ($P_{\text{QBER}} = \frac{1}{4}p_{\text{Eve}}$), triggering the **11% Shor–Preskill abort threshold** cleanly from **No-Cloning** and non-orthogonal basis disturbance ($Z \to X \to Z$).
3. Contrast **Quantum Key Distribution (QKD)** against classical **Post-Quantum Cryptography (PQC)** (lattice-based NIST standards such as ML-KEM), explaining physical fiber attenuation vs. trusted-repeater operational limits.
4. Evaluate the **five leading physical qubit hardware platforms** (**Superconducting Transmons**, **Trapped Ions**, **Neutral Atoms in Optical Tweezers**, **Silicon Spin Qubits**, and **Photonic Qubits**) through a **mechanical, thermal, and systems engineering** lens: cryostat heat loads (`15 mK` dilution refrigerators), UHV vacuum mechanics, gate speeds, $T_1/T_2$ ratios, native connectivity, and scaling bottlenecks.

---

## 0. Basic Algebra Warm-Up: The Tamper-Evident Wax Seal

When you ship an aerospace flight recorder or cryptographic hardware module, you guard it against silent snooping—not just brute-force cracking. On classical Ethernet cables, an eavesdropper can inductively tap or copy every `0`/`1` voltage pulse without altering the receiver's waveform by even a millivolt!

Look at what changes when Alice transmits single photons encoded randomly in one of **two incompatible bases** from Module 1 & Module 2:
- **Rectilinear ($Z$) Basis ($+$):** Bit $0 \mapsto \lvert 0\rangle$, Bit $1 \mapsto \lvert 1\rangle$.
- **Diagonal ($X$) Basis ($\times$):** Bit $0 \mapsto \lvert +\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$, Bit $1 \mapsto \lvert -\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle - \lvert 1\rangle)$.

Because $\lvert 0\rangle$ and $\lvert +\rangle$ are **non-orthogonal** ($\lvert\langle 0\vert +\rangle\rvert^2 = \frac{1}{2}$) and **No-Cloning (Lesson 1.4)** forbids Eve from copying an unknown qubit before forwarding it, **Eve MUST guess a basis ($Z$ or $X$) to measure!** Guess wrong just $50\%$ of the time, and she collapses the photon into the wrong basis, scrambling Bob's downstream reading!

### 0.1 Worked Example 1: Exact $25\%$ Intercept-Resend QBER Proof

Verify the exact BB84 error probability step by step when Eve intercepts **every photon** ($p_{\text{Eve}} = 1.0$) with a $50/50$ random guess of basis $Z$ or $X$, then resends her post-measurement state to Bob:

Suppose Alice and Bob later reveal bases over an ordinary public phone line and keep **only the sifted photons** where Bob happened to match Alice's original basis (say both picked $Z$, sending bit $0 \mapsto \lvert 0\rangle$):
1. **Case A (Eve guessed $Z$, matching Alice — probability $1/2$):**
   Eve reads exact $\lvert 0\rangle$ cleanly without disturbing it, resends $\lvert 0\rangle$, and Bob ($Z$) reads $0$ with **$\mathbf{0\%}$ error**.
2. **Case B (Eve guessed $X$, mismatching Alice — probability $1/2$):**
   Alice sent $\lvert 0\rangle = \frac{1}{\sqrt{2}}(\lvert +\rangle + \lvert -\rangle)$, so Eve collapses it randomly to $\lvert +\rangle$ or $\lvert -\rangle$ and forwards that $X$-eigenstate to Bob!
   When Bob measures along $Z$, **both** $\lvert +\rangle$ and $\lvert -\rangle$ return $0$ or $1$ with **$50/50$ random odds**! Thus Case B introduces a bit error half the time!

Multiply and sum both mutually exclusive branches:

$$\text{QBER}_{\text{intercept}} = \underbrace{\frac{1}{2}}_{\text{Eve matches}}\cdot (0) \;+\; \underbrace{\frac{1}{2}}_{\text{Eve mismatches}}\cdot \left(\frac{1}{2}\right) = \mathbf{\frac{1}{4} = 25.0\%}$$

More generally, if Eve taps fraction $p_{\text{Eve}} \in [0, 1]$ of all sent qubits, expected sifted error rate scales linearly as:

$$\text{QBER}(p_{\text{Eve}}) = \mathbf{0.25\, p_{\text{Eve}}}$$

Checking Project 2B's simulation (`simulate_bb84_channel` over `4,000` pulses) gives $\mathbf{0.0000}$ QBER cleanly with $p_{\text{Eve}} = 0$, and $\mathbf{26.66\%}$ (converging cleanly onto $25.0\%$ within statistical $\pm 1.5\%$ sampling fluctuations) at $p_{\text{Eve}} = 1.0$!

---

## 1. End-to-End BB84 Protocol & Shor–Preskill Security Threshold

Let us trace all five operational stages of Bennett & Brassard's **1984 (BB84)** protocol step by step (**MIT 8.370**, **DelftX (*The Quantum Internet and Quantum Computers*) / TU Delft QIST4310**):

1. **Quantum Transmission:** Alice draws $N_{\text{raw}}$ random bits $b_i \in \{0,1\}$ and random basis choices $\theta_i \in \{Z, X\}$, firing weak attenuated laser pulses (ideally single photons) through optical fiber or free-space telescopes to Bob.
2. **Independent Random Measurement:** Bob independently chooses random measurement bases $\theta'_i \in \{Z, X\}$ and records detector clicks $b'_i \in \{0,1\}$.
3. **Public Basis Sifting (Classical Channel):** Over an **authenticated** (tamper-evident, NOT encrypted!) classical channel, Alice and Bob broadcast *only* their basis lists $\{\theta_i\}$ and $\{\theta'_i\}$—never the bit values!
   - When $\theta_i \neq \theta'_i$ (happens $50\%$ of the time), outcomes are uncorrelated and discarded.
   - When $\theta_i = \theta'_i$ (**sifted key**, average size $N_{\text{sift}} \approx 0.50\, N_{\text{raw}}$), bits should match identically absent eavesdropping or channel noise!
4. **Parameter Estimation (QBER Audit):** Alice and Bob sacrifice a random subset of sifted bits (say $20\%$), compare values publicly, and compute the sample Quantum Bit Error Rate $\text{QBER}_{\text{est}}$.
   - **Shor–Preskill Unconditional Threshold ($\mathbf{11.0\%}$):** Beyond $\text{QBER} \ge 11\%$, Eve could theoretically hold as much mutual information as Bob—protocol **ABORTS**! Notice $25\%$ full intercept-resend sits **more than $2\times$ above** this abort limit!
   - Even partial eavesdropping at $p_{\text{Eve}} = 44\%$ hits $\text{QBER} = 0.25(0.44) = 11.0\%$ and triggers immediate shutdown!
5. **Information Reconciliation & Privacy Amplification:** If $\text{QBER}_{\text{est}} < 11\%$ (realistic lab fibers run $1\%\text{–}3\%$), classical error-correcting parity codes align mismatches and universal hashing shrinks any partial Eve correlation exponentially toward zero!

### 1.1 Worked Example 2: BB84 Key Budget Under Real Fiber Attenuation & Sifting

Suppose Alice fires $N_{\text{raw}} = 20{,}000$ single-photon pulses over a metropolitan optical link where channel fiber loss + detector inefficiency causes only $40\%$ of photons to trigger clicks at Bob:
- **Detected photons at Bob:** $20{,}000 \times 0.40 = \mathbf{8{,}000}$.
- **After $50\%$ basis sifting ($\theta_i = \theta'_i$):** $8{,}000 \times 0.50 = \mathbf{4{,}000\text{ sifted bits}}$.
- **After sacrificing $20\%$ for QBER audit:** $4{,}000 \times 0.80 = \mathbf{3{,}200\text{ verification-ready bits}}$.
- If $\text{QBER}_{\text{est}} = 2.0\%$, Shannon binary entropy $h_2(q) = -q\log_2 q - (1-q)\log_2(1-q)$ gives $h_2(0.02) \approx 0.1414$, dictating privacy-amplification / error-correction shrinkage leaving $3{,}200(1 - 2 h_2(0.02)) \approx \mathbf{2{,}295\text{ information-theoretically secret key bits}}$!

### 1.2 Honest Comparison: QKD vs. Post-Quantum Cryptography (PQC)

Should organizations deploy BB84 fiber hardware everywhere to defend against Shor's algorithm? Examine the **systems engineering trade-offs**:
- **BB84 QKD Advantages:** Security proven mathematically by laws of physics (No-Cloning + Heisenberg disturbance), immune even to future unanticipated mathematical breakthroughs!
- **BB84 QKD Limits:** Exponential optical fiber attenuation ($0.2\,\text{dB/km}$) limits unrepeatered point-to-point fiber links to roughly **$100\text{–}150\,\text{km}$** (forcing untrusted-risk intermediate *"trusted repeater"* nodes or expensive satellite relays until fault-tolerant quantum repeaters mature), plus high hardware cost per endpoint and vulnerability to classical side-channel laser-blinding attacks if imperfectly engineered.
- **NIST Post-Quantum Cryptography (ML-KEM / ML-DSA):** Pure **software mathematics** (structured Module-LWE lattices) running today on existing laptops, routers, and TLS servers worldwide at negligible cost!

---

## 2. Physical Qubit Hardware Engineering: A Mechanical & Thermal Perspective

Every quantum algorithm we have built—Grover, QFT, QPE, HHL, VQE, QAOA—assumes physical qubits exist on real laboratory hardware. Ask a mechanical, cryogenic, or systems engineer *how you actually build and cool a qubit chip*, and five competing architectures dominate research worldwide (**UC Berkeley CS 191**, **DelftX (*The Hardware of a Quantum Computer*)**):

| Hardware Platform | Physical Qubit Carrier | Operating Temperature & Enclosure | 2-Qubit Gate Time | Typical $T_2$ Coherence | Core Engineering Bottleneck |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Superconducting Transmon** | Cooper-pair anharmonic LC oscillator ($\sim 5\,\text{GHz}$) | **`10–20 mK`** in multistage **${}^3\text{He}/{}^4\text{He}$ dilution cryostat** | **`20–100 ns`** (ultra-fast microwave pulses) | `50–300 μs` ($T_2/t_{2Q}$: `500–15,000`) | Cryogenic coax heat load, planar nearest-neighbor 2D grid, two-level-system (TLS) oxide defects |
| **Trapped Ion (${}^{171}\text{Yb}^+, {}^{40}\text{Ca}^+$)** | Hyperfine atomic clock states suspended in RF Paul trap | **Ultra-high vacuum (`10⁻¹¹ Torr`)**, cryogenic or room-temp RF electrodes | **`10–200 μs`** (phonon bus via laser Mølmer–Sørensen) | **`0.1–10 s`** ($T_2/t_{2Q}$: `500–10⁶`) | Slow millisecond shuttling/gate speed, laser beam crosstalk at $> 50$ ions/chain |
| **Neutral Atom Arrays** | Hyperfine states of ${}^{87}\text{Rb}$ / ${}^{171}\text{Yb}$ in optical tweezers | **UHV glass cell** + laser Doppler/Rydberg excitation | **`0.2–1 μs`** (Rydberg blockade) | `0.1–2 s` idling/echo hyperfine $T_2$ ($T_2/t_{2Q}$: `10⁵–10⁷`; not $T_2^*$ or gate fidelity) | Dynamic optical tweezer acoustic-optic shuttling latency, atom loss reload; **2Q gate fidelity (~99.5%)** usually limits depth |
| **Silicon Spin Qubits** | Single electron spin in isotopically purified ${}^{28}\text{Si}$ CMOS quantum dot | **`20–100 mK`** (up to `1 K` *"hot qubits"*) | **`50–200 ns`** (exchange / Electric-Dipole Spin Resonance, EDSR) | `100 μs – 10 ms` ($T_2/t_{2Q}$: `500–2×10⁵`) | Nanometer `30 nm` pitch gate wiring fan-out, charge/valley disorder |
| **Photonic Qubits** | Dual-rail optical photons in integrated Silicon Nitride ($\text{SiN}$) waveguides | **Room temp** waveguides + **`0.8–2 K` Superconducting Nanowire Single-Photon Detectors (SNSPDs)** | Probabilistic linear-optics measurement-induced / fusion gates (KLM/FBQC) | Photon loss dominates (not $T_2$): `~0.01–0.1 dB/cm` SiN waveguide, `~0.1–0.5 dB` coupler/splitter, `~0.5–1.5 dB` edge coupler (`2–4 dB` grating), `~0.1–1 dB` filter/switch, `~90–98%` on-chip SNSPD efficiency | Probabilistic linear-optics measurement-induced / fusion gates (photons do not interact natively in linear media; KLM/FBQC) and optical loss overhead |

*Note on $T_2/t_{2Q}$ vs. gate fidelity:* Each ratio range above divides that row's own $T_2$ interval by its $t_{2Q}$ interval (worst-case $T_{2,\min}/t_{2Q,\max}$ to best-case $T_{2,\max}/t_{2Q,\min}$). For neutral atoms, the `0.1–2 s` figure is idling/echo hyperfine coherence rather than dephasing $T_2^*$, so $T_2/t_{2Q} = 10^5\text{–}10^7$ is an upper bound; **two-qubit gate fidelity** (~99.5%, Evered et al., *Nature* 622, 268, 2023) rather than $T_2/t_{2Q}$ is typically the binding depth limit before error correction.

### 2.1 Mechanical & Cryogenic Engineering Deep Dive (Why `15 mK` Matters!)

Why must superconducting transmon chips sit inside a **golden multi-tier dilution refrigerator** cooled below **$15\,\text{millikelvin}$** (`0.015 K`, colder than outer space at `2.7 K`!)?

Check **Worked Example 3 (Thermal Boltzmann Noise Floor $k_B T$ vs. $h f_{01}$):**
Recall Lesson 2.4's superconducting transmon qubit transition frequency $f_{01} = 5.0\,\text{GHz}$:
1. Convert $h f_{01}$ into an equivalent **Kelvin temperature** using Boltzmann's constant ($h / k_B \approx 4.799 \times 10^{-11}\,\text{K/Hz}$):
   $$T_{\text{qubit}} = \frac{h f_{01}}{k_B} = (4.799 \times 10^{-11}\,\text{K/Hz})(5.0 \times 10^9\,\text{Hz}) \approx \mathbf{0.240\,\text{K} = 240\,\text{mK}}$$
2. Compute the Boltzmann **excited-to-ground ratio** $P_1/P_0 = e^{-h f_{01} / (k_B T)}$ (giving normalized excited-state occupancy $P_1 = \frac{P_1/P_0}{1 + P_1/P_0}$) at three hardware temperatures:
   - **Room temperature ($T = 300\,\text{K}$):** $0.240 / 300 = 8\times 10^{-4} \implies P_1/P_0 = e^{-0.0008} \approx \mathbf{99.92\%}$ ($P_1 \approx 49.98\%$—equal thermal scrambling destroys $\lvert 0\rangle$ instantly!).
   - **Liquid Helium ($T = 4.2\,\text{K}$):** $0.240 / 4.2 = 0.057 \implies P_1/P_0 = e^{-0.057} \approx \mathbf{94.4\%}$ ($P_1 \approx 48.6\%$—near-50/50 thermal scrambling, still unusable!).
   - **Dilution Refrigerator Mixing Chamber ($T = 15\,\text{mK} = 0.015\,\text{K}$):**
     $$\frac{h f_{01}}{k_B T} = \frac{240\,\text{mK}}{15\,\text{mK}} = \mathbf{16.0} \implies P_1/P_0 = e^{-16.0} \approx \mathbf{1.125 \times 10^{-7}} \quad (\mathbf{99.99999\%}\text{ clean }\lvert 0\rangle\text{!})$$

Look directly at the **cryogenic mechanical engineering challenge** when scaling from `100` qubits to `1,000,000` qubits:
- Mixing-chamber cooling power falls **quadratically with temperature**, scaling roughly as $\dot{Q} \approx 84\,\dot{n}_3\,T_m^2$ (watts, for ${}^3\text{He}$ circulation rate $\dot{n}_3$ in $\text{mol/s}$ and mixing temperature $T_m$ in $\text{K}$). The often-quoted `~400–450 µW` specification applies to the **`100 mK` cold plate**, *not* `15 mK`! Dropping from `100 mK` to `15 mK` reduces available cooling power by roughly $(100/15)^2 \approx 44\times$. Representative **per-stage heat-load budgets** for large dilution refrigerators (single-unit Bluefors XLD450sl/XLD400 to XLD1000sl; modular 3-unit platforms such as Bluefors Kide reach `>90 µW` combined at `20 mK` and `>3,000 µW` at `100 mK`):

| Cryostat Stage | Available Cooling Power (Single-Unit Large Fridge) | Typical Heat-Load Assignment |
| :--- | :--- | :--- |
| **`4 K` plate** (pulse-tube 2nd stage) | `~1–2 W` (up to `~2 W` at `4.5 K` with enhanced cooling) | Primary RF line attenuation, HEMT amplifiers, `4 K` cryo-CMOS logic |
| **`~0.7–0.8 K` still plate** | `~tens of mW` (e.g., `~15 mW` at `0.7 K` on dedicated `1 K`/still setups) | Intermediate attenuators, stainless/CuNi coax heat-sinking, ${}^3\text{He}$ circulation |
| **`100 mK` cold plate** | `>450–1,000 µW` (XLD450sl: `>450 µW`; XLD1000sl: `>1,000 µW`) | Sub-kelvin attenuators, superconducting NbTi line intercepts |
| **`20 mK` mixing chamber** | `>14–30 µW` (XLD450sl: `>14 µW`; XLD1000sl: `>30 µW`; 3-unit Kide: `>90 µW`) | Rated spec flange; final thermalization & residual radiation |
| **`15 mK` mixing chamber** ($T^2$-scaled) | **`~8–17 µW`** (`14×(15/20)² ≈ 7.9 µW` to `30×(15/20)² ≈ 16.9 µW`) | Sample package, qubit thermalization, stray RF/readout dissipation |

- Every microwave coaxial line carries static thermal conduction ($\dot{Q} = k A\,\Delta T / L$) plus active RF dissipation down through `50 K`, `4 K`, `~0.7–0.8 K` still, `100 mK` cold plate, and `15 mK` mixing chamber stages!
- Packing $10^6$ coax lines directly into one cryostat violates thermal and geometric flange limits—driving active ME/EE research into **4 K cryo-CMOS control electronics**, **optical-to-microwave transducers**, **mechanical vibration isolation** (keeping pulse-tube cryocooler acoustic harmonics from shaking optical traps or coaxial connectors), and **modular optical interconnects** linking multiple smaller cryostats!

### 2.2 Worked Example 4: Comparing Coherent Circuit Budgets ($T_2 / t_{\text{gate}}$) vs. Error Correction Thresholds

Compare representative points and full table intervals from Project 2B's plot (`project_02b_bb84_qber_hardware.png`):
- **Transmon:** Table range $T_2/t_{2Q} = \mathbf{500\text{–}15{,}000}$ (worked example: $T_2 = 150\,\mu\text{s}$, $t_{2Q} = 100\,\text{ns} \implies \mathbf{1{,}500}$ coherent gate windows), and each circuit runs in **microseconds** (high repetition/shot throughput!).
- **Trapped Ion:** Table range $T_2/t_{2Q} = \mathbf{500\text{–}10^6}$ (worked example: $T_2 = 2.0\,\text{s}$, $t_{2Q} = 100\,\mu\text{s} \implies \mathbf{20{,}000}$ gate windows with native all-to-all chain connectivity—yet `100–10,000×` slower clock speed per shot!).
- **Neutral Atom & Silicon Spin:** From the §2 table intervals, neutral atoms span $T_2/t_{2Q} = \mathbf{10^5\text{–}10^7}$ (`0.1–2 s` idling/echo hyperfine $T_2$ divided by `0.2–1 µs` Rydberg gates—*not* dephasing $T_2^*$), and silicon spins span $\mathbf{500\text{–}2\times 10^5}$. Crucially, **two-qubit gate fidelity** (~99.5% for neutral atoms, Evered et al., *Nature* 622, 268, 2023, giving ~200 2Q gates before an average error) rather than $T_2/t_{2Q}$ is usually the binding depth limit!

Even with $20{,}000$ coherent windows or $99.9\%$ two-qubit gate fidelity ($p = 10^{-3}$), running a million-gate Shor or HHL FEA circuit requires **$1{,}000\times$ physical-to-logical surface-code overhead** ($\sim 10^3$ physical qubits per clean logical qubit!), explaining why **hardware systems engineering**—thermal management, UHV mechanics, vibration damping, and modular cryo-packaging—is just as decisive as quantum algorithm theory!

### 2.3 Mechanical Systems Checklist for Cryogenic & Vacuum Qubit Facilities

When mechanical engineers join national laboratories or quantum hardware companies, five structural, thermal, and fluid design tasks dominate day-to-day physical hardware reliability:
1. **Conductive + Radiative Heat-Load Budgeting:** Computing integrated thermal conductivity $\int_{T_1}^{T_2} k(T)\,dT$ across stainless steel, CuNi, and superconducting NbTi coaxial harnesses (`50 K → 4 K → 800 mK → 15 mK`) alongside blackbody radiation shields ($\propto \epsilon \sigma_{\text{SB}} (T_2^4 - T_1^4)$) to stay under strict `15 mK` microwatt cooling envelopes.
2. **Cryo-Vibration & Pulse-Tube Damping:** Isolating `1.4 Hz` Gifford–McMahon / pulse-tube cryocooler helium piston impulses using flexible copper-braid thermal straps, bellows decouplers, and pneumatic optical tables—preventing sub-nanometer mirror jitter in trapped-ion/neutral-atom lasers and microphonic triboelectric voltage noise on coax lines.
3. **Differential Thermal Contraction & Bolt Preload:** Modeling room-temperature (`300 K`) to `15 mK` strain contraction across dissimilar metals (OFHC copper vs. aluminum 6061 vs. Nb/Si dies) using Belleville disc springs so chip packages neither crack silicon dies nor lose thermal contact pressure upon cooldown.
4. **Ultra-High Vacuum (`10⁻¹¹ Torr`) Outgassing Control:** Selecting low-vapor-pressure titanium/ceramic feedthroughs, RF vacuum-brazed joints, and high-temperature bakeouts so stray $\text{H}_2$ gas molecules do not collide with laser-cooled ${}^{171}\text{Yb}^+$ ion chains or ${}^{87}\text{Rb}$ tweezers.
5. **High-Throughput Liquid/Cold-Stage Exhaust & He-3 Containment:** Designing closed-loop ${}^3\text{He}/{}^4\text{He}$ gas-handling manifolds and pressure-relief burst disks to guarantee zero loss of rare ${}^3\text{He}$ isotope during power failures or magnet quenches.

---

## 3. Chapter Cheat Sheet & Common Pitfalls

| Concept | Core Formula / Value | Mechanical / Systems Engineering Meaning |
| :--- | :--- | :--- |
| **BB84 Bases** | $Z = \{\lvert 0\rangle,\lvert 1\rangle\}$, $X = \{\lvert +\rangle,\lvert -\rangle\}$ | Incompatible channels ($\lvert\langle 0\vert +\rangle\rvert^2 = 1/2$) |
| **BB84 Sifting** | Keep only $\theta_{\text{Alice}} = \theta_{\text{Bob}}$ ($\approx 50\%$) | Discard mismatched basis shots over public channel |
| **Intercept-Resend QBER** | $\text{QBER} = 0.25\, p_{\text{Eve}}$ ($25\%$ full tap) | Triggers **$11\%$ Shor–Preskill abort** cleanly |
| **Boltzmann Thermal Floor** | $h f_{01}/(k_B T) = 240\,\text{mK} / 15\,\text{mK} = 16$ | Why superconducting qubits need $15\,\text{mK}$ cryostats |
| **Coherent Gate Budget** | $N_{\text{ops}} \sim T_2 / t_{2Q}$ (`500–10⁷` across platforms; e.g., `1,500` transmon, `20,000` ion examples) | Echo $T_2/t_{2Q}$ upper bound; 2Q gate fidelity (`~99.5%–99.9%`) usually binds depth |

| Common Misconception | Reality Check |
| :--- | :--- |
| *"BB84 stops Eve from reading or tampering with photons along the fiber."* | No! Eve can always cut or measure photons—BB84 **guarantees detection** via the $25\%$ QBER signature before Alice and Bob use the key! |
| *"BB84 replaces all classical encryption across the global internet immediately."* | Untrue: fiber attenuation limits single spans to ~$100\text{–}150\,\text{km}$, making classical NIST PQC (lattice cryptography) vastly cheaper for internet TLS today. |
| *"Whichever qubit platform has the longest $T_2$ wins automatically."* | False! Coherent operations per decoherence time ($T_2 / t_{\text{gate}}$), two-qubit gate fidelity, clock shot rate, connectivity, and cryo thermal load all compete simultaneously. |
| *"Liquid Helium ($4.2\,\text{K}$) is cold enough for $5\,\text{GHz}$ superconducting qubits."* | Never! At $4.2\,\text{K}$, $k_B T \gg h f_{01}$, leaving Boltzmann ratio $P_1/P_0 \approx 94.4\%$ ($P_1 \approx 48.6\%$, near-50/50 scrambled)—requiring $15\,\text{mK}$ ${}^3\text{He}/{}^4\text{He}$ dilution refrigerators! |

---

## 4. Self-Check Practice Problems

**Problem 1 (Partial Eavesdropping QBER):** Eve intercepts and re-transmits $p_{\text{Eve}} = 60\%$ of photons on a noiseless BB84 link (leaving $40\%$ untouched). Compute the expected sifted QBER and determine whether Alice and Bob abort under the $11\%$ Shor–Preskill bound.
<details>
<summary>Show Step-by-Step Solution</summary>

1. Using $\text{QBER} = 0.25\, p_{\text{Eve}} = 0.25 \times 0.60 = \mathbf{0.150 = 15.0\%}$.
2. Since $15.0\% > 11.0\%$, the link triggers the **abort threshold immediately**!

</details>

**Problem 2 (BB84 Sifted Key Yield):** Alice sends $100{,}000$ photons across a $40\,\text{km}$ fiber link with $0.2\,\text{dB/km}$ loss (so $8\,\text{dB}$ total attenuation gives transmission factor $10^{-8/10} = 10^{-0.8} \approx 15.85\%$ arrival) into $50\%$ efficient single-photon detectors. Assuming $50\%$ basis sifting and saving $80\%$ of sifted bits after QBER check, approximately how many usable sifted bits remain?
<details>
<summary>Show Step-by-Step Solution</summary>

1. Clicks at Bob: $100{,}000 \times 0.1585 \times 0.50 \approx 7{,}925$ detections.
2. After $50\%$ basis sifting: $3{,}962$ sifted bits. Keeping $80\%$ past QBER test yields $\approx \mathbf{3{,}170\text{ bits}}$ before error-correction shrinkage.

</details>

**Problem 3 (Cryogenic Frequency Design):** A superconducting resonator qubit is designed with higher transition frequency $f_{01} = 8.0\,\text{GHz}$ instead of $5.0\,\text{GHz}$. Using $h / k_B = 4.799 \times 10^{-11}\,\text{K/Hz}$, calculate $T_{\text{qubit}} = h f_{01}/k_B$ and the thermal excitation ratio $e^{-h f_{01}/(k_B T)}$ at $T = 20\,\text{mK}$.
<details>
<summary>Show Step-by-Step Solution</summary>

1. $T_{\text{qubit}} = (4.799 \times 10^{-11})(8.0 \times 10^9) \approx \mathbf{0.3839\,\text{K} = 383.9\,\text{mK}}$.
2. Ratio $383.9 / 20 = 19.20 \implies e^{-19.20} \approx \mathbf{4.60 \times 10^{-9}}$ ($99.9999995\%$ clean $\lvert 0\rangle$!).

</details>

**Problem 4 (Hardware Shot-Rate vs. Depth Trade-Off):** A VQE chemistry/FEA ansatz requires $200$ sequential two-qubit gates and $10{,}000$ circuit shots per optimizer step. Compare total raw circuit execution time (excluding readout/reset) between a fast superconducting transmon ($t_{2Q} = 80\,\text{ns}$) and a trapped-ion chip ($t_{2Q} = 150\,\mu\text{s}$).
<details>
<summary>Show Step-by-Step Solution</summary>

1. **Transmon:** $200 \times 80\,\text{ns} = 16\,\mu\text{s}$ per shot $\times 10{,}000 = \mathbf{0.16\,\text{s}}$ per optimizer step.
2. **Trapped Ion:** $200 \times 150\,\mu\text{s} = 30\,\text{ms}$ per shot $\times 10{,}000 = \mathbf{300\,\text{s} = 5.0\text{ minutes}}$ per single optimizer step! Speed vs. coherence fidelity explains why variational algorithms favor fast clocks while deep QEC experiments leverage long ion/atom coherence.

</details>
