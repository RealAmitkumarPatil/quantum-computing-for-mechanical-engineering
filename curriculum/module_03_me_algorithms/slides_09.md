---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
---

# Module 5, Lesson 5.2: HHL Algorithm for Linear Systems ($\mathbf{K}\mathbf{u} = \mathbf{f}$)
### Paired with Project 3 Part A — Toy 2-Bar Truss FEA

- **Big Idea:** Static equilibrium $\mathbf{K}\mathbf{u} = \mathbf{f}$ inverts each stiffness eigenmode $\mathbf{v}_j$ independently by dividing force projection $\beta_j$ by stiffness eigenvalue $\lambda_j$.
- **Quantum Bridge:** **HHL** prepares normalized displacement ket $\vert u\rangle = \mathbf{K}^{-1}\vert f\rangle / \lVert\mathbf{K}^{-1}\vert f\rangle\rVert$ coherently inside $\lceil\log_2 N\rceil$ qubits.
- **Engineering Discipline:** Honest runtime $O(\log(N)\, s^2 \kappa^2 / \epsilon)$ carries Aaronson's four fine-print caveats (*Nature Physics* 11, 291–293, 2015), plus separate fault-tolerant QEC requirements!

---

## Slide 2: Spectral Modal Decomposition of Symmetric $\mathbf{K} = \mathbf{K}^T \succ 0$

Any symmetric positive-definite FEA stiffness matrix diagonalizes in real orthonormal structural eigenmodes $\{\mathbf{v}_1, \dots, \mathbf{v}_N\}$:

$$\mathbf{K} = \sum_{j=1}^N \lambda_j \mathbf{v}_j \mathbf{v}_j^T \implies \mathbf{K}^{-1} = \sum_{j=1}^N \frac{1}{\lambda_j} \mathbf{v}_j \mathbf{v}_j^T$$

- Expand $\vert f\rangle = \sum_j \beta_j \vert v_j\rangle$:
  - **Soft modes** (small $\lambda_j$) deflect strongly ($\beta_j/\lambda_j$ large).
  - **Stiff modes** (large $\lambda_j$) compress minimally ($\beta_j/\lambda_j$ small).

---

## Slide 3: Exact Hand Solve on Project 3's 2-Bar Truss

$$\mathbf{K} = \begin{bmatrix} 3 & -1 \\ -1 & 3 \end{bmatrix}, \qquad \mathbf{f} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad \lambda_1 = 2,\; \lambda_2 = 4 \implies \kappa = \frac{4}{2} = 2$$

1. Modes: $\mathbf{v}_1 = \frac{1}{\sqrt{2}}[1, 1]^T = \vert +\rangle$, $\mathbf{v}_2 = \frac{1}{\sqrt{2}}[1, -1]^T = \vert -\rangle$; $\mathbf{f} = \frac{1}{\sqrt{2}}(\mathbf{v}_1 + \mathbf{v}_2)$.
2. Divide by $\lambda_1 = 2$ and $\lambda_2 = 4$:
   $$\mathbf{u}^* = \frac{1}{4}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + \frac{1}{8}\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 3/8 \\ 1/8 \end{bmatrix} = \begin{bmatrix} 0.375 \\ 0.125 \end{bmatrix}$$
3. Normalize by $\lVert\mathbf{u}^*\rVert = \frac{\sqrt{10}}{8}$: **$\vert u\rangle = \frac{1}{\sqrt{10}}(3\vert 0\rangle + \vert 1\rangle)$** $\implies P(0)=\mathbf{90\%},\; P(1)=\mathbf{10\%}$!

---

## Slide 4: Inside HHL — Stage 1 (QPE Clock Tagging)

<!-- FLOW_VISUAL: HHL Three-Stage Eigenvalue Inversion | Duration: 8s | Conceptual visualization illustrating QPE frequency tagging, controlled ancilla rotation scaling amplitudes by C/lambda_j, and post-selection isolating the inverted state |u> -->

Project 3 uses **4 qubits**: 1 system ($\vert f\rangle$), 2 clock ($\vert 00\rangle$), 1 ancilla ($\vert 0\rangle_{\text{anc}}$):
- Choose $t_0 = \pi/4$ so $U(t_0) = e^{i\mathbf{K}t_0}$ maps eigenvalues onto exact 2-bit phases $\phi_j = \frac{\lambda_j t_0}{2\pi}$:
  - $\lambda_1 = 2 \to 4 \cdot \frac{1}{4} = \vert 01\rangle_{\text{clock}}$
  - $\lambda_2 = 4 \to 4 \cdot \frac{1}{2} = \vert 10\rangle_{\text{clock}}$
- **QPE** turns $\vert f\rangle\vert 00\rangle\vert 0\rangle$ into entangled $\bigl(\beta_1\vert v_1\rangle\vert 01\rangle + \beta_2\vert v_2\rangle\vert 10\rangle\bigr)\vert 0\rangle_{\text{anc}}$!

---

## Slide 5: Stage 2 & Stage 3 — Controlled $C/\lambda_j$ Rotation + Uncompute QPE

2. **Controlled Ancilla Rotation $R_Y(2\arcsin(C/\lambda_j))$ ($0 < C \le \lambda_{\min}$):**
   - Attaches amplitude $\frac{C}{\lambda_j}$ onto $\vert 1\rangle_{\text{anc}}$ without breaking global unitarity:
     $$\sum_j \beta_j\vert v_j\rangle\vert\tilde{\lambda}_j\rangle\left(\sqrt{1 - \frac{C^2}{\lambda_j^2}}\vert 0\rangle_{\text{anc}} + \frac{C}{\lambda_j}\vert 1\rangle_{\text{anc}}\right)$$
3. **Uncompute QPE ($\text{QPE}^\dagger$) & Post-Select $\vert 1\rangle_{\text{anc}}$:**
   - Resets clock register back to $\vert 00\rangle$ (preserving eigenmode interference!) and keeps shots with `anc = 1` $\implies$ exact **$\vert u\rangle$**!

---

## Slide 6: Worked Example — Exact $P_{\text{succ}} = 62.5\%$ & Scale Recovery

Choose maximal valid constant $C = \lambda_{\min} = 2$ on our 2-bar truss ($\beta_1 = \beta_2 = 1/\sqrt{2}$):
- Soft mode ($\lambda_1 = 2$): $C/\lambda_1 = 2/2 = 1.0 \implies 100\%$ passes into $\vert 1\rangle_{\text{anc}}$.
- Stiff mode ($\lambda_2 = 4$): $C/\lambda_2 = 2/4 = 0.5 \implies 25\%$ passes into $\vert 1\rangle_{\text{anc}}$.
- **Total ancilla success:** $P_{\text{succ}} = \frac{1}{2}(1)^2 + \frac{1}{2}(0.5)^2 = \frac{5}{8} = \mathbf{62.5\%}$!
- **Recovering Physical Scale ($\text{m}$):**
  $$\lVert\mathbf{u}^*\rVert = \frac{\lVert\mathbf{f}\rVert}{C}\sqrt{P_{\text{succ}}} = \frac{1}{2}\sqrt{\frac{5}{8}} = \frac{\sqrt{10}}{8} \approx \mathbf{0.3953}\;\checkmark$$

---

## Slide 7: Deeper Worked Example — Unequal Stiffness ($\lambda_1=3, \lambda_2=8$)

Solve $\mathbf{K}_2 = \begin{bmatrix} 4 & -2 \\ -2 & 7 \end{bmatrix}$ ($\text{Tr}=11, \det=24 \implies \lambda_1=3, \lambda_2=8, \kappa=2.667$), $\mathbf{f}_2 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$ ($\lVert\mathbf{f}_2\rVert = \sqrt{5}$):
- Modes $\mathbf{v}_1 = \frac{1}{\sqrt{5}}[2, 1]^T$, $\mathbf{v}_2 = \frac{1}{\sqrt{5}}[-1, 2]^T$ carry Pythagorean weights **$\beta_1 = 0.80, \beta_2 = 0.60$**.
- Exact solution: $\mathbf{u}_2^* = [11/24,\; 5/12]^T$; HHL success ($C=3$): $P_{\text{succ}} = 0.64 + (0.6 \cdot 3/8)^2 = \mathbf{69.0625\%}$!
- Legal scalar deliverable **total compliance** $\mathbf{f}_2^T\mathbf{u}_2^* = 31/24 \approx 1.292$ can be estimated via a single SWAP test ($\lvert\langle f_2\vert u_2\rangle\rvert^2$)!

---

## Slide 8: Aaronson Caveat 4 — The "Microscopic Straw" Output Bottleneck

<!-- FLOW_VISUAL: HHL Microscopic Straw Readout and Condition Number Caveats | Duration: 9s | Conceptual visualization depicting an entire volumetric displacement field compressed inside quantum amplitudes while a narrow single-scalar straw extracts only one global expectation readout, bounded by high condition number kappa -->

- HHL creates an $n_s = \log_2 N$ qubit wave $\vert u\rangle$, **NOT** a $10^6$-float nodal deflection array!
- Trying to measure all $N$ components via projective tomography demands $\Omega(N)$ runs, **completely wiping out $\log(N)$ speedup**!
- Valid target: a single global scalar functional $\langle u\vert \hat{M}\vert u\rangle$ (compliance, global stress indicator, overlap).

---

## Slide 9: Aaronson Caveat 3 — Finite-Element Mesh Refinement Crushes $\kappa^2$

- Any worst-case stiff mode scales amplitude by $\frac{C}{\lambda_{\max}} \le \frac{1}{\kappa}$, dropping post-selection rate to $O(1/\kappa^2)$.
- For 2nd-order PDE grids ($\nabla^2 u = f$, $M$ elements per edge, mesh size $h = L/M$):
  $$\kappa(h) \approx \frac{4 L^2}{\pi^2 h^2} = O(h^{-2})$$
  At $M = 100$ 1D elements ($\kappa \approx 4{,}053$), raw $1/\kappa^2 \approx \mathbf{6.1 \times 10^{-8}}$ ($>16\text{M}$ runs/hit!).
- For 4th-order bending plates/shells ($\nabla^4 w$), $\kappa \propto h^{-4} \implies \kappa^2 \propto h^{-8}$!

---

## Slide 10: Aaronson Caveats 1 & 2 — Input Loading (QRAM) & Sparsity $s$ (+ Separate QEC Depth)

1. **Input Loading / State Prep:** Arbitrary nodal force vectors $\mathbf{f}$ assume fast state loading such as unbuilt Quantum RAM (`QRAM`).
2. **Efficient $e^{-i\mathbf{K}t}$ (Sparsity $s$):** Dense BEM matrices ($s \sim N$) violate $O(s^2)$ sparse/row-computable Hamiltonian simulation assumptions.
- **Separate Practical Caveat — Fault-Tolerant QEC:** Controlled $e^{i\mathbf{K}t_0}$ plus inverse QPE creates huge two-qubit depth and precision overhead—impossible on noisy un-corrected NISQ hardware.

---

## Slide 11: Uncomputation Audit — Why Skipping Stage 3 Breaks Solutions

- What happens if you trace out/discard the QPE clock register *before* running $\text{QPE}^\dagger$?
- For the canonical 2-bar truss ($C = 2$), orthogonal clock tags $\langle 01\vert 10\rangle_{\text{clock}} = 0$ destroy off-diagonal modal interference, turning $\vert u\rangle$ into a classical mixture $\frac{4}{5}\vert v_1\rangle\langle v_1\vert + \frac{1}{5}\vert v_2\rangle\langle v_2\vert$ and flattening $90.0\%/10.0\%$ into a useless $50\%/50\%$ coin! (In Problem 3's $\mathbf{K}_a$ with 3-qubit tags $\langle 001\vert 100\rangle_{\text{clock}} = 0$, the mixture is $\frac{16}{17}\vert v_1\rangle\langle v_1\vert + \frac{1}{17}\vert v_2\rangle\langle v_2\vert$, flattening $73.53\%/26.47\%$ to $50\%/50\%$.)
- **Every coherent quantum subroutine must cleanly uncompute temporary scratch registers!**

---

## Slide 12: Physics Integrity Check — HHL vs. Classical `AMG-PCG` / `CHOLMOD`

- **Classical Algebraic Multigrid Preconditioned CG (`AMG-PCG`):** Collapses $\kappa_{\text{eff}} \to O(1)$ on sparse $10^7$-DOF FEA meshes and outputs every nodal stress contour cleanly in seconds.
- **Fault-Tolerant HHL:** Strictly a research primitive for scalar readouts of dense/compactly structured well-conditioned linear systems with fast state prep.

---

## Slide 13: Project 3 Part A Verification, Quiz 9 & Interactive $\kappa$ Lab

- **Project 3 Part A (`simulation.py`):** 4-qubit Qiskit Statevector & 20,000-shot Sampler reproduce exact `90.0% / 10.0%` truss probabilities, $P_{\text{succ}} = 62.5\%$, and Statevector fidelity `1.000000`.
- Open the **Lab & Quiz 9** tab to test Quiz 9 and sweep condition number $\kappa$ interactively!
