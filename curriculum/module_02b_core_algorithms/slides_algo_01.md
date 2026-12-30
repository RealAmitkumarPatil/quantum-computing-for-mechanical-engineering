---
marp: true
theme: default
paginate: true
math: katex
---

# Module 4, Lesson 4.1: Reversible Logic, Phase Kickback & Grover Search
**MIT 8.370 · UC Berkeley CS 191 · Stanford CS 269Q · Caltech Ph 219**
*Uncomputation, lock-in phase tagging, and O(√N) geometric mirror reflection*

---

## Slide 1: Basic Algebra Warm-Up — Reversible Gears & Landauer Heat
- Classical `AND(a,b)=0` erases information, radiating at least $k_B T \ln 2$ heat
- Quantum gates are strictly unitary ($U^\dagger U = I$) like frictionless gears
- Reversible oracle embeds Boolean output via XOR: $U_f|x\rangle|y\rangle = |x\rangle|y \oplus f(x)\rangle$

---

## Slide 2: Phase Kickback Engine
- Load target wire with $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$
- Output wire stays unchanged while sign kicks onto control:
  $$U_f(|x\rangle \otimes |-\rangle) = (-1)^{f(x)}|x\rangle \otimes |-\rangle$$
- Powers Deutsch–Jozsa, Bernstein–Vazirani, Grover, QPE, and HHL!

---

## Slide 3: Worked Example 1 — 4-Item Grover in 1 Step (100%!)
- Start $|s\rangle = [\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, \frac{1}{2}]$, mark $w=11$
- Oracle flips sign: $[\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, -\frac{1}{2}]$ (mean $\bar{a} = \frac{1}{4}$)
- Diffuser $2\bar{a} - a_x \implies [0, 0, 0, \mathbf{1}]$: **100.0% in strictly 1 query!**

---

## Slide 4: Reversible Logic & Bennett Uncomputation
- Dirty ancilla qubits $|g(x)\rangle_{\text{anc}}$ act like which-way detectors, killing interference
- Always run: **Compute (Toffoli) $\to$ Copy / Phase Kick $\to$ Uncompute in Reverse**
- Project 2B's oracle uncomputes `X` bit-masks cleanly back to $|x\rangle$

---

## Slide 5: Deutsch–Jozsa Single-Query Cancellation
- $H^{\otimes n} U_f H^{\otimes n}$ measures all-zeros amplitude $\alpha_{0\dots 0} = \frac{1}{2^n}\sum_x (-1)^{f(x)}$
- Constant $f \implies P(0\dots 0) = 100\%$; Balanced $f \implies P(0\dots 0) = 0\%$
- 1 quantum query vs. $2^{n-1} + 1$ worst-case classical deterministic checks

---

## Slide 6: Worked Example 2 — Bernstein–Vazirani ($s = 1011_2$)
- Hidden linear parity $f(x) = s\cdot x \pmod 2$ via `CNOT`s onto $|-\rangle$
- Second $H^{\otimes n}$ maps $(-1)^{s\cdot x} \mapsto |s\rangle$ identically
- Reads out $s = 1011_2$ on Shot 1 (vs. $n=4$ classical queries)

---

## Slide 7: Grover's 2D Geometric Plane
- Only two unit vectors matter: marked $|w\rangle$ and non-marked uniform $|s_\perp\rangle$
- Initial superposition sits at small angle $\theta$ ($\sin\theta = 1/\sqrt{N}$):
  $$|s\rangle = \cos\theta\,|s_\perp\rangle + \sin\theta\,|w\rangle$$

---

## Slide 8: Double Mirror Reflection = Rotation by $2\theta$
- Oracle $O_w = I - 2|w\rangle\langle w|$ reflects across horizontal $|s_\perp\rangle$
- Diffuser $D = 2|s\rangle\langle s| - I$ reflects across tilted $|s\rangle$
- Combined Grover step $G = D O_w$ rotates toward $|w\rangle$ by **$2\theta$**:
  $$P_w(k) = \sin^2((2k+1)\theta), \qquad k^* = \lfloor \tfrac{\pi}{4}\sqrt{N}\rfloor$$

---

## Slide 9: Worked Example 3 — $N=8$ Amplification (Project 2B Check)
- $k=0 \to 12.5\%$, $k=1 \to 25/32 = \mathbf{78.125\%}$, $k^*=2 \to 121/128 = \mathbf{94.531\%}$
- Matches Qiskit `Statevector` (`0.945312`) to $4.11\times 10^{-15}$!

---

## Slide 10: Worked Example 4 — $N=16$ Over-Rotation Trap
- At $N=16$: $k^* = 3$ peaks at $\mathbf{96.13\%}$ ($101.3^\circ$)
- Running 1 extra iteration ($k=4$) sweeps to $130.3^\circ$ and **drops to $58.17\%$**!
- Always stop right at $k^* = \lfloor \frac{\pi}{4}\sqrt{N}\rfloor$

---

## Slide 11: Interactive 2D Grover Rotation Lab
- Choose $n \in \{2, 3, 4, 5\}$ qubits and step $k$ manually
- Watch the 2D state arrow rotate toward $|w\rangle$, peak at $k^*$, and over-rotate in `web/lesson_algo_01.html`

---

## Slide 12: Honest Guardrails — BBBV Bound & ME Reality
- BBBV theorem proves $\Omega(\sqrt{N})$ is unbeatable for unstructured search
- Sorted binary search ($O(\log N)$), sparse FEA, and MILP beat blind search cleanly
- Sequential depth $O(\sqrt{N})$ needs fault-tolerant QEC + avoids QRAM bottlenecks

---

## Slide 13: Summary, Quiz 4.1 & Path to QFT/QPE
- Reversible uncomputation, phase kickback, and Grover $O(\sqrt{N})$ reflections mastered
- Take Quiz 4.1 below, then move to **Lesson 4.2**: QFT vs. FFT, QPE & Shor's Algorithm!
