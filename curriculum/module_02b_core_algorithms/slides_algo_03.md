---
marp: true
theme: default
paginate: true
math: katex
---

# Module 4, Lesson 4.3: BB84 Quantum Cryptography & Qubit Hardware Engineering
**MIT 8.370 · UC Berkeley CS 191 · Stanford EE 222 · TU Delft QuTech**
*No-Cloning security, 25% intercept-resend QBER, and 15 mK cryostat mechanics*

---

## Slide 1: Basic Algebra Warm-Up — Tamper-Evident Wax Seals
- Classical wire taps copy `0`/`1` voltages invisibly without disturbance
- BB84 encodes photons in incompatible $Z = \{|0\rangle, |1\rangle\}$ and $X = \{|+\rangle, |-\rangle\}$ bases
- No-Cloning forces Eve to guess a basis and measure—leaving detectable scars!

---

## Slide 2: Worked Example 1 — Exact $25\%$ Intercept-Resend QBER
- Keep only sifted shots where Alice & Bob share the same basis
- Eve matches Alice ($50\%$ odds) $\implies 0\%$ error
- Eve mismatches ($50\%$ odds) $\implies 50\%$ Bob error: **$\text{QBER} = \frac{1}{2}\cdot 0 + \frac{1}{2}\cdot\frac{1}{2} = 25.0\%$**!

---

## Slide 3: End-to-End BB84 Protocol & Shor–Preskill Threshold
- Transmit random $Z/X$ photons $\to$ Bob random $Z/X$ reads $\to$ public basis **sifting** (~50%)
- Sample subset QBER audit: **$> 11.0\%$ Shor–Preskill threshold triggers ABORT**
- Clean fiber (`1–3%` QBER) completes error correction + privacy amplification

---

## Slide 4: Worked Example 2 — Key Yield Under Fiber Loss
- Start with `20,000` pulses at `40%` detection $\to$ `8,000` clicks
- Basis sifting (`50%`) $\to$ `4,000` bits; `20%` QBER sample sacrifice $\to$ `3,200` bits
- Privacy amplification at `2%` QBER leaves **`2,295` provably secret bits**

---

## Slide 5: Honest Comparison — BB84 QKD vs. NIST Post-Quantum Crypto
- **QKD:** Physics-guaranteed secrecy, yet $0.2\,\text{dB/km}$ fiber attenuation caps spans at ~100–150 km
- **PQC (ML-KEM / lattices):** Pure software running globally on existing HTTPS servers at zero fiber cost
- Defense systems choose software PQC broadly and QKD only for dedicated ultra-sensitive optical links

---

## Slide 6: Physical Qubit Hardware Landscape Overview
- Five competing platforms: **Transmons, Trapped Ions, Neutral Atoms, Silicon Spins, Photonics**
- No single winner yet—every platform trades clock speed vs. $T_2$ coherence vs. connectivity

---

## Slide 7: Superconducting Transmons & `15 mK` Dilution Cryostats
- Josephson microwave pulses run fast (`20–100 ns`), $T_2 \sim 50\text{–}300\,\mu\text{s}$
- Thermal Boltzmann floor for $5\,\text{GHz}$: $h f_{01}/k_B = 240\,\text{mK}$
- `15 mK` mixing chamber achieves $P_1/P_0 = e^{-16} \approx \mathbf{1.1\times 10^{-7}}$ (`99.99999%` clean $|0\rangle$!) vs. $4.2\,\text{K}$ ratio $94.4\%$ ($P_1 \approx 48.6\%$ scrambled!)

---

## Slide 8: Cryogenic Heat Loads — An ME/Thermal Scaling Bottleneck
- `15 mK` dilution plate handles only **$\sim 20\text{–}400\,\mu\text{W}$** cooling power
- Every coaxial microwave cable conducts heat down `50K → 4K → 800mK → 15mK`
- Drives `4 K` cryo-CMOS multiplexing & optical-to-microwave interconnect engineering!

---

## Slide 9: Trapped Ions & Neutral Atom Tweezers
- **Ions (`10⁻¹¹ Torr` UHV Paul traps):** $T_2 \sim 0.1\text{–}10\,\text{s}$, $> 20{,}000$ ops/$T_2$, all-to-all phonons—slow `100 μs` gates
- **Neutral Atoms (optical tweezers):** Reconfigurable atom shuttling + Rydberg blockade (`~5,000` ops/$T_2$)
- Mechanical vibration isolation critical to keep optical tweezers/traps sub-nanometer steady!

---

## Slide 10: Silicon Spins, Photonics & Fault-Tolerant Overhead
- **Silicon Spins:** `30 nm` CMOS lithography scaling, nano-pitch coax wiring challenge
- **Photonics:** Room-temp waveguides + `1–2 K` SNSPD detectors, probabilistic 2Q fusion
- Surface code at `10^-3` physical error needs ~**`1,000×` physical-to-logical overhead**!

---

## Slide 11: Interactive BB84 QBER & Hardware Comparator Lab
- Drag Eve's intercept fraction $p_{\text{Eve}}$ across $0\% \to 100\%$
- Watch sifted QBER cross the **11% abort line** toward **25%** + compare qubit platforms in `web/lesson_algo_03.html`!

---

## Slide 12: Four Cryptography & Hardware Pitfalls
- BB84 detects tampering via QBER; it does NOT prevent physical wire cutting
- $4.2\,\text{K}$ liquid Helium leaves Boltzmann ratio $P_1/P_0 = 94.4\%$ ($P_1 \approx 48.6\%$, near 50/50 scrambled), way too warm for $5\,\text{GHz}$ transmons
- $T_2$ alone means nothing without normalizing by 2-qubit gate duration ($T_2 / t_{2Q}$)

---

## Slide 13: Module 4 Complete! Path to Module 5 (Scientific Computing)
- Core Algorithms (Grover, QFT/QPE, Shor, BB84 & Hardware) mastered!
- Next: Quiz 4.3, then **Module 5**: Trotter–Suzuki Simulation, HHL, QSVT, VQE, QAOA & CFD!
