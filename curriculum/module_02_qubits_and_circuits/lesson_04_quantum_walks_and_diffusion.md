# Module 3, Lesson 4: Quantum Random Walks, Diffusive Transport & Search Amplification

**Course:** Quantum Physics & Computing for Mechanical Engineers  
**Module:** 3 — Qubits, Gates & Circuits (Bloch Geometry, Entanglement, Noise & Quantum Walks)  
**Estimated Reading & Problem Time:** 65–80 minutes  
**Paired Interactive Lab & Project:** `web/lesson_08.html` & `projects/project_02_quantum_walk_heat_diffusion/`

> **Pedagogy Anchor:** Connects classic 1D explicit finite-difference thermal diffusion ($r = \alpha\Delta t / \Delta x^2 \le 0.5$) side-by-side with **Discrete-Time Hadamard Quantum Walks** and **Continuous-Time Graph Quantum Walks ($e^{-iLt}$)**—proving algebraically and in Fourier space why coherent walks blast outward ballistically ($\sigma_{\text{QW}} \propto t$) instead of diffusively ($\sigma_{\text{heat}} \propto \sqrt{t}$), why $T_2$ decoherence collapses ballistic horns back to Gaussian bells, and why quantum walks speed up graph search and oracle tasks rather than solving parabolic cooling PDEs!

---

## Learning Objectives

By the end of this lesson, you will be able to:
1. Derive the 1D explicit finite-difference heat conduction stencil $T_j^{k+1} = T_j^k + r(T_{j+1}^k - 2T_j^k + T_{j-1}^k)$, verify the **CFL stability limit** ($r \le 0.5$), and explain diffusive scaling $\sigma_{\text{heat}} = \sqrt{2rt} \propto \sqrt{t}$.
2. Trace a 1D discrete-time **Hadamard quantum walk** step by step through $t = 1, 2, 3, 4$ steps using symmetric initial coin $\frac{1}{\sqrt{2}}(\lvert 0\rangle + i\lvert 1\rangle)$ and verify constructive vs. destructive interference amplitudes.
3. Derive Fourier-space dispersion $\sin\omega_\pm(k) = \frac{1}{\sqrt{2}}\sin k$ of the Hadamard walk, proving exact ballistic group-velocity caustics at $\pm \frac{1}{\sqrt{2}}$ ($0.707\,c$)!
4. Contrast **Continuous-Time Quantum Walks ($e^{-iLt}$)** vs. **Graph Heat Diffusion ($e^{-\alpha L t}$)** and prove why $T_2$ dephasing restores classical $\sqrt{t}$ Gaussian spreading.
5. State honestly why unitary quantum walks target **spatial search, element distinctness, triangle finding, and glued-trees oracle problems** rather than replacing classical parabolic heat-conduction solvers.

---

## 0. Warm-Up: Pascal's Fair Coin Walk vs. 1D Finite-Difference Heat Diffusion

Flip an ordinary fair coin $t$ times along a 1D track: Heads steps $+1$ grid cell right, Tails steps $-1$ grid cell left.
- $t = 1$: $50\%$ at $x = -1$, $50\%$ at $x = +1$ ($\sigma = 1.0$).
- $t = 2$: $25\%$ at $x = -2$, **$50\%$ back at center $x = 0$** (two paths $+1-1$ and $-1+1$ add positively: $0.25 + 0.25 = 0.50$!), $25\%$ at $x = +2$.
- $t = 4$: Binomial distribution $\binom{4}{k}/16 = \{6.25\%, 25.0\%, \mathbf{37.5\%}, 25.0\%, 6.25\%\}$—always peaking at the origin with variance $\sigma^2 = t \implies \sigma = \mathbf{\sqrt{t}}$!

### 0.1 Engineering Bridge: 1D Explicit Finite-Difference Heat Conduction ($\partial_t T = \alpha \partial_{xx} T$)

Mechanical engineers run into this exact same Pascal coin walk when discretizing transient 1D heat diffusion $\frac{\partial T}{\partial t} = \alpha \frac{\partial^2 T}{\partial x^2}$ (thermal diffusivity $\alpha = k/(\rho c_p)$) on uniform spacing $\Delta x$ and time step $\Delta t$, defining dimensionless **cell Fourier / CFL number** $r \equiv \frac{\alpha\Delta t}{\Delta x^2}$:

$$T_j^{k+1} = T_j^k + r\bigl(T_{j+1}^k - 2 T_j^k + T_{j-1}^k\bigr) = r T_{j-1}^k + (1 - 2r) T_j^k + r T_{j+1}^k$$

Check two classic numerical laws straight from the coefficients $(r,\; 1-2r,\; r)$:
1. **CFL Stability Constraint ($r \le 0.5$):** All three neighbor weights represent physical energy fractions moving left, staying put, or moving right ($r + (1-2r) + r = 1$). Once $r > 0.5$, center weight $(1 - 2r)$ turns **negative**, triggering unphysical checkerboard overshoot that explodes exponentially!
2. **Exact Fair-Coin Limit ($r = 0.5$):** Notice $(1 - 2r) = 0$, simplifying heat transfer directly to $T_j^{k+1} = \frac{1}{2}T_{j-1}^k + \frac{1}{2}T_{j+1}^k$ — **literally a classical fair random walk!** For any stable $r \in (0, 0.5]$, each step adds variance $2r$ to total heat spread:

$$\sigma_{\text{heat}}(t) = \sqrt{2 r t} \propto t^{0.5}$$

For $r = 0.25$ over $t = 100$ explicit timesteps, a localized thermal pulse widens only $\sigma_{\text{heat}} = \sqrt{2(0.25)(100)} = \sqrt{50} \approx \mathbf{7.07}$ grid cells!

---

## 1. Discrete-Time Hadamard Quantum Walk ($U_{\text{step}} = S_{\text{shift}}(I \otimes H)$)

Replace the noisy coin with a coherent 2-state quantum coin ($\lvert 0\rangle =$ right-mover, $\lvert 1\rangle =$ left-mover) riding along discrete integer lattice sites $\lvert x\rangle \in \mathbb{Z}$. Each unitary step executes **two sequential stages** without ever measuring the coin mid-flight:
1. **Unitary Coin Toss ($I_{\text{pos}} \otimes H$):** Applies Hadamard $H = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ locally to the coin qubit at every occupied site $x$.
2. **Conditional Spatial Shift ($S_{\text{shift}}$):** Slides right-mover amplitudes $+1$ and left-mover amplitudes $-1$:
   $$S_{\text{shift}}\lvert x, 0\rangle = \lvert x + 1, 0\rangle, \qquad S_{\text{shift}}\lvert x, 1\rangle = \lvert x - 1, 1\rangle$$

Notice total state norm stays strictly $\sum_{x} \bigl(\lvert\psi_0(x)\rvert^2 + \lvert\psi_1(x)\rvert^2\bigr) = 1$ at every step because both $H$ and $S_{\text{shift}}$ are unitary ($U_{\text{step}}^\dagger U_{\text{step}} = I$)!

### 1.1 Worked Example 1 — First 4 Steps with Symmetric Coin $\lvert\psi_0\rangle = \lvert 0\rangle \otimes \frac{1}{\sqrt{2}}(\lvert 0\rangle + i\lvert 1\rangle)$

Why start with complex phase $+i$ on $\lvert 1\rangle$? Because $H$ has real entries ($H\lvert 0\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$, $H\lvert 1\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle - \lvert 1\rangle)$): starting in pure real $\lvert 0\rangle$ creates asymmetric constructive boost on $+x$ vs. destructive cancellation on $-x$! Using $\frac{1}{\sqrt{2}}(\lvert 0\rangle + i\lvert 1\rangle)$ (the $+1$ eigenstate of $Y = \begin{bmatrix}0 & -i\\ i & 0\end{bmatrix}$) keeps left/right probabilities **$100\%$ mirror-symmetric** $P(-x) = P(+x)$ at every step $t$: with position reflection $R\lvert x\rangle = \lvert -x\rangle$, we have $(R\otimes Y)U_{\text{step}}(R\otimes Y) = -U_{\text{step}}$ (since $YHY = -H$ and $(R\otimes Y)S_{\text{shift}}(R\otimes Y) = S_{\text{shift}}$), so $(R\otimes Y)\lvert\psi_t\rangle = (-1)^t\lvert\psi_t\rangle$ (equivalently, because $U_{\text{step}}$ is real, the real $\lvert 0,0\rangle$ and imaginary $\lvert 0,1\rangle$ parts evolve independently into mirror-image distributions $P_{\lvert 1\rangle}(-x,t) = P_{\lvert 0\rangle}(x,t)$). Trace $t = 1 \to 4$:

1. **Step $t = 1$:** $H\frac{\lvert 0\rangle + i\lvert 1\rangle}{\sqrt{2}} = \frac{1+i}{2}\lvert 0\rangle + \frac{1-i}{2}\lvert 1\rangle \xrightarrow{S_{\text{shift}}} \frac{1+i}{2}\lvert +1, 0\rangle + \frac{1-i}{2}\lvert -1, 1\rangle$.
   - Probabilities: $P(+1) = \left\lvert\frac{1+i}{2}\right\rvert^2 = \mathbf{50\%}$, $P(-1) = \mathbf{50\%}$ ($\sigma_1 = 1.00$).
2. **Step $t = 2$:** Apply $H$ at $x=\pm 1$, then shift:
   - At $x = +2$: $\frac{1+i}{2\sqrt{2}}\lvert +2, 0\rangle \implies P(+2) = \mathbf{25\%}$.
   - At $x = -2$: $-\frac{1-i}{2\sqrt{2}}\lvert -2, 1\rangle \implies P(-2) = \mathbf{25\%}$.
   - At center $x = 0$: right-comer $\frac{1-i}{2\sqrt{2}}\lvert 0, 0\rangle$ + left-comer $\frac{1+i}{2\sqrt{2}}\lvert 0, 1\rangle$ sit on **orthogonal** coin indices $\lvert 0\rangle, \lvert 1\rangle$, so probabilities add: $P(0) = \frac{1}{4} + \frac{1}{4} = \mathbf{50\%}$ (still matching classical binomial at $t=2$!).
3. **Step $t = 3$ (First Quantum Interference Divergence!):** Now $x = +1$ receives contributions from BOTH $x = +2$ moving left ($\frac{1+i}{4}\lvert +1, 1\rangle$) AND $x = 0$ moving right ($\frac{(1-i)+(1+i)}{4}\lvert +1, 0\rangle = \frac{2}{4}\lvert +1, 0\rangle$)!
   Look carefully at $\lvert +1\rangle$'s total coin state before squaring:
   - Wait—compute $H\bigl(\frac{1-i}{2\sqrt{2}}\lvert 0\rangle + \frac{1+i}{2\sqrt{2}}\lvert 1\rangle\bigr)$ at $x = 0$:
     - Top component ($\to +1, \lvert 0\rangle$): $\frac{1}{\sqrt{2}}\frac{(1-i)+(1+i)}{2\sqrt{2}} = \frac{2}{4} = \mathbf{\frac{1}{2}}$!
     - Bottom component ($\to -1, \lvert 1\rangle$): $\frac{1}{\sqrt{2}}\frac{(1-i)-(1+i)}{2\sqrt{2}} = \frac{-2i}{4} = \mathbf{-\frac{i}{2}}$!
   - Thus probabilities at $t = 3$: $P(+3) = \mathbf{12.5\%}$, $P(+1) = \left\lvert\frac{1}{2}\right\rvert^2 + \left\lvert\frac{1+i}{4}\right\rvert^2 = \frac{1}{4} + \frac{2}{16} = \mathbf{37.5\%}$!
4. **Step $t = 4$ (Center Peak Craters Below Classical $37.5\%$!):** Multiply $H$ on $t = 3$ states at $+1$ ($\frac{1}{2}\lvert 0\rangle + \frac{1+i}{4}\lvert 1\rangle$) and $-1$ ($\frac{-1+i}{4}\lvert 0\rangle - \frac{i}{2}\lvert 1\rangle$), then shift:
   - At $x = 0$: $+1$ sends left-step ($\lvert 1\rangle$) amplitude $\frac{1}{\sqrt{2}}\bigl(\frac{1}{2} - \frac{1+i}{4}\bigr) = \frac{1-i}{4\sqrt{2}}$, while $-1$ sends right-step ($\lvert 0\rangle$) amplitude $\frac{1}{\sqrt{2}}\bigl(\frac{-1+i}{4} - \frac{i}{2}\bigr) = \frac{-1-i}{4\sqrt{2}}$, dropping center probability to $P(0) = \frac{2}{32} + \frac{2}{32} = \mathbf{12.5\%}$ (just **$\frac{1}{3}$** of classical $37.5\%$!).
   - At $x = \pm 2$: constructive path alignment spikes peaks to **$P(\pm 2) = \mathbf{37.5\%}$** ($\frac{3+i}{4\sqrt{2}}$ and $\frac{1+i}{4\sqrt{2}} \implies \frac{10+2}{32} = \frac{3}{8}$), with outer tails $P(\pm 4) = \mathbf{6.25\%}$! Over $t = 6\text{--}50$, destructive center interference punches $P(0)$ toward zero while shooting **twin outer ballistic horns outward**!

### 1.2 Fourier Dispersion & Why Peaks Shoot Out at Exact Group Speed $\pm \frac{1}{\sqrt{2}}$!

*(Optional Wave-Mechanics / Calculus Bridge)* Why do the outer horns travel cleanly at $\approx \pm 0.707$ lattice sites per step ($\sigma_{\text{QW}}(t) \approx 0.54\,t \propto \mathbf{t^{1.0}}$)? Transform the lattice step operator $U_{\text{step}}$ into Fourier wavenumber space $k \in [-\pi, \pi]$ (diagonalizing translation $x \pm 1 \leftrightarrow e^{\mp i k}$):

$$U(k) = \frac{1}{\sqrt{2}}\begin{bmatrix} e^{-ik} & e^{-ik} \\ e^{+ik} & -e^{+ik} \end{bmatrix}$$

Find its unit-circle eigenvalues $\lambda = e^{-i\omega_\pm(k)}$ from the characteristic polynomial $\lambda^2 - (\text{Tr}\,U)\lambda + \det U = 0$ with $\text{Tr}\,U(k) = -\sqrt{2} i \sin k$ and $\det U(k) = -1$:
$$\lambda^2 + \sqrt{2}\,i\sin(k)\,\lambda - 1 = 0 \implies \lambda - \lambda^{-1} = -2i\sin\omega_\pm(k) = -\sqrt{2}\,i\sin k$$
Therefore, dividing by $-2i$ produces the exact Hadamard lattice dispersion and implicit derivative (group velocity $v_g = d\omega/dk$):

$$\sin\omega_\pm(k) = \frac{1}{\sqrt{2}}\sin k \implies \text{Group Velocity } v_g(k) = \frac{d\omega}{dk} = \pm\frac{\cos k}{\sqrt{2 - \sin^2 k}}$$

Maximize $\lvert v_g(k)\rvert$ cleanly with calculus ($k = 0$ and $k = \pm\pi$, where $\cos k = \pm 1, \sin k = 0$, while $v_g(\pm\pi/2) = 0$):

$$\boxed{\lvert v_g\rvert_{\max} = \frac{1}{\sqrt{2}} \approx \mathbf{0.7071\text{ sites/step}}}$$

Look at that inflection point ($\frac{d^2\omega}{dk^2} = \frac{d v_g}{dk} = 0$ at $k = 0$ and $\pm\pi$): long-wavelength / alternating-$k$ bands heap up together traveling steadily at $\pm c/\sqrt{2}$—forming the exact **twin ballistic Airy caustics** observed in **Project 2** (`sigma_QW ~ t^1.0` reaching $\sigma \approx 54$ cells at $t = 100$ steps, nearly **$8\times$ wider** than classical thermal diffusion $\sigma_{\text{heat}} \approx 7.07$)!

<!-- FLOW_VISUAL: Classical Heat Diffusion vs Quantum Galton Walk | Duration: 8s | Conceptual visualization contrasting a classical bell-shaped thermal pulse spreading slowly as sqrt(t) against a coherent quantum Galton wave shooting twin ballistic interference peaks outward as t -->

---

## 2. Continuous-Time Quantum Walks ($e^{-iLt}$) & How Decoherence Collapses Caustics

On an arbitrary engineering network graph $G$ (e.g., thermal node conductance matrix / **graph Laplacian** $L = D - A$, where diagonal matrix $D_{ii}$ counts each node's degree/total connected edges and off-diagonal $A_{ij} \in \{0, 1\}$ marks edges between nodes $i$ and $j$), contrast the **two** continuous-time matrix exponential PDEs side by side:
- **Classical Graph Heat Conduction (Parabolic / Dissipative):** $\frac{d\mathbf{T}}{dt} = -\alpha L \mathbf{T} \implies \mathbf{T}(t) = e^{-\alpha L t}\mathbf{T}(0)$. Real negative eigenvalues collapse high-$k$ spikes exponentially into flat uniform equilibrium ($\sum_j T_j$ conserved, entropy climbs!).
- **Continuous-Time Quantum Walk (Unitary / Reversible):** $i\frac{d\boldsymbol{\psi}}{dt} = L\boldsymbol{\psi} \implies \boldsymbol{\psi}(t) = e^{-i L t}\boldsymbol{\psi}(0)$! Exactly like Lesson 2.3's Schrödinger equation on discrete nodes, probability flows back and forth perpetually without ever equilibrating!

### What Happens When $T_2$ Dephasing Noise Hits a Quantum Walk?

Now turn on phase-scrambling environment noise ($T_2$ dephasing with per-step coin flip/measurement probability $p_{\text{dec}} \in [0, 1]$):
- **Coherent limit ($p_{\text{dec}} = 0$):** Relative phases survive across 50+ steps, sustaining constructive outer horns ($\sigma \propto t^{1.0}$).
- **Noisy limit ($p_{\text{dec}} \to 1$):** Measuring or randomizing coin phase after every step turns off wave interference completely—collapsing each step back into an ordinary $50/50$ classical random coin! The twin outer ballistic spikes **sink smoothly down into a central Gaussian bell curve**, and spreading exponent drops cleanly from $t^{1.0}$ straight back to diffusive **$t^{0.5}$**!

> **Worked Example 2 — Ballistic vs. Diffusive Spread Comparison at $t = 40$ and $t = 400$ Steps:**
> 1. **After $t = 40$ steps:**
>    - Classical heat solver ($r = 0.25$): $\sigma_{\text{heat}} = \sqrt{2(0.25)(40)} = \sqrt{20} \approx \mathbf{4.47}$ cells.
>    - Coherent Hadamard walk ($\sigma_{\text{QW}} \approx 0.54\,t$): $\sigma_{\text{QW}} \approx 0.54(40) = \mathbf{21.6}$ cells ($\sim 4.8\times$ wider!).
> 2. **After $t = 400$ steps ($10\times$ more time):**
>    - Classical diffusion grows only $\sqrt{10}\times$ to $\sqrt{200} \approx \mathbf{14.14}$ cells.
>    - Coherent walk grows full $10\times$ to $0.54(400) = \mathbf{216}$ cells ($> \mathbf{15\times}$ wider)—unless $T_2$ coherence runs out before 400 gates!

<!-- FLOW_VISUAL: Decoherence Collapsing Ballistic Walk to Diffusive Spreading | Duration: 9s | Conceptual visualization showing phase-scrambling noise erasing twin ballistic quantum walk horns and collapsing the spatial profile directly back into a smooth central Gaussian bell curve -->

---

## 3. Physics Integrity Check: Quantum Walks Target Specific Graph Problems, NOT Heat PDEs!

- **Never Confuse Parabolic Dissipation with Unitary Waves:** Classical heat conduction ($\partial_t T = \alpha\nabla^2 T$) is irreversible, non-unitary ($e^{-\alpha L t}$ shrinks high-frequency modes to zero!), and approaches steady state. Any unitary circuit ($U^\dagger U = I$) preserves $\sum \lvert\psi_j\rvert^2 = 1$ forever and **cannot** naturally dissipate toward thermal equilibrium without coupling ancilla bath sinks!
- **Real Algorithmic Roles (Distinct Query-Complexity Bounds):** Quantum walks yield different speedups depending on the problem rather than a single universal $O(\sqrt{N})$ law:
  - **Spatial Search on $d$-Dimensional Lattices:** $O(\sqrt{N})$ for $d > 4$ and $O(\sqrt{N}\,\text{polylog}\,N)$ at $d = 4$ in continuous-time walks (Childs–Goldstone, `quant-ph/0306054`), and $O(\sqrt{N})$ for $d > 2$ and $O(\sqrt{N}\log N)$ at $d = 2$ for Dirac/discrete-time walks (Childs–Goldstone, `quant-ph/0405120`; improved to $O(\sqrt{N\log N})$ with an ancilla by Tulsi 2008).
  - **Element Distinctness:** $\Theta(N^{2/3})$ quantum queries vs. $\Theta(N)$ classical (Ambainis, `quant-ph/0311001`).
  - **Triangle Finding ($n$-vertex adjacency matrix):** $\tilde{O}(n^{5/4})$ quantum queries (Le Gall 2014, improving $\tilde{O}(n^{1.3})$ of Magniez–Santha–Szegedy) vs. $\Theta(n^2)$ classical.
  - **Glued Trees:** Exponential oracle separation—$\text{poly}(n)$ quantum queries vs. $\Omega(2^{n/6})$ classical (Childs–Cleve–Deotto–Farhi–Gutmann–Spielman, `quant-ph/0209131`).
  Meanwhile, standard industrial heat-conduction finite-difference/FEM meshes remain overwhelmingly faster and simpler on classical CPUs/GPUs!

> **Worked Example 3 — Spatial Search Step Count ($N = 1{,}000{,}000$ Marked Node Query vs. Heat Solver):**
> Finding one faulty finite-element node inside an unstructured $N = 10^6$-node graph (e.g., all-to-all / well-connected limit) classically averages $N/2 = 500{,}000$ queries. A unitary marked-node quantum walk (or Grover diffusion operator $\approx \frac{\pi}{4}\sqrt{N}$) isolates the marked node in $\frac{\pi}{4}\sqrt{10^6} \approx \mathbf{785}$ coherent oracle queries—provided every step preserves coherence across $1000\times$ gate layers ($T_2$ + low $\epsilon_2$!), whereas solving steady-state conduction across all $10^6$ temperatures still requires outputting $10^6$ floats (blocked by Module 1's $O(1/\epsilon^2)$ No-Cloning sampling ceiling!).

---

## 4. Formula & Concept Quick-Reference Cheat Sheet

| Concept / Law | Mathematical Formula | Scaling / Limit | Engineering Comparison |
| :--- | :--- | :--- | :--- |
| 1D Explicit Heat Stencil | $T_j^{k+1} = r T_{j-1}^k + (1-2r) T_j^k + r T_{j+1}^k$ | Stable iff $r = \frac{\alpha\Delta t}{\Delta x^2} \le 0.5$ | Reduces to fair coin walk at $r = 0.5$ |
| Classical Diffusive Spread | $\sigma_{\text{heat}}(t) = \sqrt{2 r t}$ | $\propto \mathbf{t^{0.5}}$ (central Gaussian bell) | Random Brownian / thermal ink spread |
| Discrete Hadamard Walk | $U_{\text{step}} = S_{\text{shift}}(I\otimes H)$, symmetric coin $\frac{\lvert 0\rangle + i\lvert 1\rangle}{\sqrt{2}}$ | $\sigma_{\text{QW}}(t) \approx 0.54\,t \propto \mathbf{t^{1.0}}$ | Unitary interference clears center, builds horns |
| Walk Fourier Caustic Speed | $\sin\omega_\pm(k) = \frac{1}{\sqrt{2}}\sin k$, $v_{\max} = \left\lvert\frac{d\omega}{dk}\right\rvert_{\max} = \frac{1}{\sqrt{2}}$ | Outer peaks travel at $\pm 0.707\text{ cells/step}$ | Coherent wave-group caustic (stationary inflection) |
| Continuous-Time Walk vs. Heat | $e^{-i L t}\boldsymbol{\psi}_0$ vs. $e^{-\alpha L t}\mathbf{T}_0$ | Reversibly oscillates vs. equilibrates | Schrödinger graph wave vs. thermal RC network |
| Decoherence Crossover | Phase randomization probability $p_{\text{dec}} \in (0, 1]$ | Horns vanish $\to \sigma \propto \sqrt{t}$ | Random scattering turns laser into glow |

---

## 5. Common Misconceptions & Engineering Pitfalls

| Misconception | Why It Fails | Correct Quantum Principle |
| :--- | :--- | :--- |
| *"Because quantum walks spread linearly ($\sigma \propto t$), they solve heat conduction exponentially faster than FEA."* | Heat diffusion is dissipative ($e^{-\alpha Lt}$), whereas quantum walks are strictly unitary ($e^{-iLt}$) and spread linearly in $t$ rather than as $\sqrt{t}$ (width ratio grows as $\sqrt{t}$, giving quadratic scaling in variance $\sigma^2$ and time to reach distance $L$: $L$ vs $L^2$), not exponentially! | Quantum walks provide $O(\sqrt{N})$ speedups for **marked-node spatial search on well-connected graphs or lattices with $d > 2$ (discrete/Dirac) or $d > 4$ (continuous-time)** (plus $\Theta(N^{2/3})$ element distinctness and exponential glued-trees oracle speedups), not replacing dissipative Fourier cooling PDEs. |
| *"Starting a Hadamard walk in $\lvert 0\rangle$ always spreads symmetrically Left and Right."* | $H\lvert 0\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle)$, $H\lvert 1\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle - \lvert 1\rangle)$ assigns $+1$ right vs $-1$ left signs, skewing constructive interference rightward! | Mirror symmetry $P(-x) = P(+x)$ requires complex symmetric coin $\frac{1}{\sqrt{2}}(\lvert 0\rangle + i\lvert 1\rangle)$ (or balanced $Y$-coin). |
| *"You can inspect which direction the quantum walker moved at step 10 and still get ballistic $\sigma \propto t$."* | Measuring coin position collapses path interference, destroying $\psi_{\text{left}} \leftrightarrow \psi_{\text{right}}$ cancellation! | Repeated coin measurement reduces the quantum walk literally to a classical diffusive $\sqrt{t}$ walk. |
| *"Explicit heat FD works identically cleanly at CFL $r = 0.75$."* | Negative center weight $1 - 2(0.75) = -0.5$ explodes alternating positive/negative spikes! | Explicit 1D FD stability strictly requires $r = \frac{\alpha\Delta t}{\Delta x^2} \le 0.5$. |

---

## 6. Self-Check Practice Problems (Worked Step-by-Step)

### Problem 1 — Explicit Heat Conduction CFL Check & Thermal Flash Diffusion
An aluminum rod ($\alpha_{\text{Al}} = 9.7 \times 10^{-5}\text{ m}^2/\text{s}$) is meshed on $\Delta x = 2.0\text{ mm} = 2.0 \times 10^{-3}\text{ m}$ for an explicit 1D transient heat simulation.
1. Compute the maximum stable time step $\Delta t_{\max}$ allowed by the CFL stability bound $r = \frac{\alpha\Delta t}{\Delta x^2} \le 0.5$.
2. Choose $\Delta t = 10\text{ ms} = 0.010\text{ s}$. Compute exact $r$, verify stability, and calculate the thermal RMS pulse half-width $\sigma_{\text{heat}}$ in **millimeters** after $t_{\text{steps}} = 200$ timesteps ($2.0\text{ s}$ total real time)!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Maximum stable CFL timestep ($\Delta x^2 = 4.0 \times 10^{-6}\text{ m}^2$):**
   $$\Delta t_{\max} = \frac{0.5\,\Delta x^2}{\alpha_{\text{Al}}} = \frac{0.5(4.0 \times 10^{-6}\text{ m}^2)}{9.7 \times 10^{-5}\text{ m}^2/\text{s}} \approx \mathbf{0.0206\text{ s} = 20.6\text{ ms}}$$
2. **At $\Delta t = 10\text{ ms}$ ($200$ steps):**
   $$r = \frac{(9.7 \times 10^{-5})(0.010)}{4.0 \times 10^{-6}} = \mathbf{0.2425 \le 0.5}\quad (\text{strictly stable!})$$
   Dimensionless RMS spread in grid cells:
   $$\sigma_{\text{cells}} = \sqrt{2 r N_{\text{steps}}} = \sqrt{2(0.2425)(200)} = \sqrt{97.0} \approx 9.849\text{ cells}$$
   Multiply by $\Delta x = 2.0\text{ mm}$ (matching continuous continuum formula $\sqrt{2\alpha t_{\text{phys}}} = \sqrt{2(9.7\times 10^{-5})(2.0)} = \mathbf{19.70\text{ mm}}$ cleanly!):
   $$\sigma_{\text{phys}} = 9.849 \times 2.0\text{ mm} \approx \mathbf{19.70\text{ mm}}\;\checkmark$$

</details>

---

### Problem 2 — Detecting Asymmetric Drift When Starting a Hadamard Walk in Real $\lvert 0\rangle$
Instead of the complex coin $\frac{1}{\sqrt{2}}(\lvert 0\rangle + i\lvert 1\rangle)$, initialize a walker at $x = 0$ purely in real coin state $\lvert\psi_0\rangle = \lvert 0\rangle \otimes \lvert 0\rangle$.
1. Compute the exact position probabilities $P(x)$ at step $t = 1$, $t = 2$, and $t = 3$.
2. Verify $P(-3)$ vs. $P(+3)$ and $P(-1)$ vs. $P(+1)$ at $t = 3$: why does probability bias heavily toward the **right** ($x > 0$)? *(Track signs carefully on $H\lvert 1\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle - \lvert 1\rangle)$!)*

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Trace real-coin walk $t = 1 \to 3$:**
   - **$t = 1$:** $H\lvert 0\rangle = \frac{1}{\sqrt{2}}(\lvert 0\rangle + \lvert 1\rangle) \xrightarrow{\text{shift}} \frac{1}{\sqrt{2}}\lvert +1, 0\rangle + \frac{1}{\sqrt{2}}\lvert -1, 1\rangle$. (Probabilities $50\%, 50\%$ still look balanced!)
   - **$t = 2$:**
     - From $+1$ ($H\lvert 0\rangle = \frac{\lvert 0\rangle + \lvert 1\rangle}{\sqrt{2}}$): sends $+\frac{1}{2}\lvert +2, 0\rangle + \frac{1}{2}\lvert 0, 1\rangle$.
     - From $-1$ ($H\lvert 1\rangle = \frac{\lvert 0\rangle - \lvert 1\rangle}{\sqrt{2}}$): sends $+\frac{1}{2}\lvert 0, 0\rangle - \frac{1}{2}\lvert -2, 1\rangle$.
     - Total at $t = 2$: $\frac{1}{2}\lvert +2, 0\rangle + \frac{1}{2}\lvert 0, 0\rangle + \frac{1}{2}\lvert 0, 1\rangle - \frac{1}{2}\lvert -2, 1\rangle \implies P(\pm 2)=25\%, P(0)=50\%$.
   - **$t = 3$ (Signs interfere asymmetrically!):**
     - From $+2$: $+\frac{1}{2\sqrt{2}}\lvert +3, 0\rangle + \frac{1}{2\sqrt{2}}\lvert +1, 1\rangle$.
     - From $0$ ($H(\frac{1}{2}\lvert 0\rangle + \frac{1}{2}\lvert 1\rangle) = \frac{1}{\sqrt{2}}\lvert 0\rangle + 0\lvert 1\rangle$ — **Notice $\lvert 1\rangle$ CANCELED TO ZERO at center!**): sends $+\frac{1}{\sqrt{2}}\lvert +1, 0\rangle + \mathbf{0}\lvert -1, 1\rangle$!
     - From $-2$: $-\frac{1}{2\sqrt{2}}\lvert -1, 0\rangle + \frac{1}{2\sqrt{2}}\lvert -3, 1\rangle$.
2. **Collect final probabilities at $t = 3$:**
   - $P(+3) = \frac{1}{8} = \mathbf{12.5\%}$
   - $P(+1) = \lvert\frac{1}{\sqrt{2}}\rvert^2 + \lvert\frac{1}{2\sqrt{2}}\rvert^2 = \frac{1}{2} + \frac{1}{8} = \mathbf{62.5\%}$!
   - $P(-1) = \lvert -\frac{1}{2\sqrt{2}}\rvert^2 + 0 = \mathbf{12.5\%}$!
   - $P(-3) = \frac{1}{8} = \mathbf{12.5\%}$
   Check normalization: $12.5\% + 62.5\% + 12.5\% + 12.5\% = \mathbf{100.0\%}\;\checkmark$! Notice real $\lvert 0\rangle$ cancelled the $-1$ left-moving path at $x=0$, throwing **$\mathbf{75\%}$ of the entire wavepacket onto positive $x > 0$**!

</details>

---

### Problem 3 — Deriving Peak Quantum Walk Horn Speed From $U(k)$ Eigenvalues
Using the exact Hadamard walk dispersion $\sin\omega(k) = \frac{1}{\sqrt{2}}\sin k$:
1. Differentiate implicitly with respect to $k$ to derive $v_g(k) = \frac{d\omega}{dk} = \pm \frac{\cos k}{\sqrt{2 - \sin^2 k}}$.
2. Evaluate $\lvert v_g\rvert$ at $k = 0$, $k = \pi/4$, and $k = \pi/2$, explaining physically why wave packets pile up at $k = 0$ and $k = \pm\pi$!

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Implicit differentiation:** Start from $\sin\omega(k) = \frac{1}{\sqrt{2}}\sin k$:
   $$\cos\omega\,\frac{d\omega}{dk} = \frac{1}{\sqrt{2}}\cos k \implies \frac{d\omega}{dk} = \frac{\cos k}{\sqrt{2}\cos\omega}$$
   Use Pythagorean identity $\cos\omega = \pm\sqrt{1 - \sin^2\omega} = \pm\sqrt{1 - \frac{1}{2}\sin^2 k} = \pm\frac{1}{\sqrt{2}}\sqrt{2 - \sin^2 k}$:
   $$v_g(k) = \pm\frac{\cos k}{\sqrt{2}\left(\frac{1}{\sqrt{2}}\sqrt{2 - \sin^2 k}\right)} = \mathbf{\pm\frac{\cos k}{\sqrt{2 - \sin^2 k}}}\;\checkmark$$
2. **Check numerical velocities:**
   - At $k = 0$ ($\cos 0 = 1, \sin 0 = 0$): $\lvert v_g(0)\rvert = \frac{1}{\sqrt{2}} \approx \mathbf{0.7071}$! Because $\frac{d v_g}{dk} = 0$ (dispersion inflection!) right at $k = 0$ (and $\pm\pi$), a broad band of adjacent wavenumbers travels at the **identical extreme speed $\pm c/\sqrt{2}$**, piling up into Project 2's sharp twin outer ballistic horns!
   - At $k = \pi/4$ ($\sin = \cos = \frac{\sqrt{2}}{2}$): $\lvert v_g\rvert = \frac{1/\sqrt{2}}{\sqrt{2 - 0.5}} = \frac{1}{\sqrt{3}} \approx \mathbf{0.577}$.
   - At $k = \pi/2$ ($\cos = 0, \sin = 1$): $v_g(\pi/2) = \mathbf{0}$ (standing mode!).

</details>

---

### Problem 4 — Continuous-Time Graph Heat vs. Continuous-Time Quantum Walk on 2 Nodes
Take the simplest 2-node connected thermal bar ($L = \begin{bmatrix} +1 & -1 \\ -1 & +1 \end{bmatrix}$, eigenvalues $\lambda_0 = 0$ symmetric $[1, 1]^T/\sqrt{2}$ and $\lambda_1 = 2$ antisymmetric $[1, -1]^T/\sqrt{2}$). Start with all heat/probability at Node 1 ($\mathbf{v}(0) = [1, 0]^T = \frac{1}{\sqrt{2}}\mathbf{e}_0 + \frac{1}{\sqrt{2}}\mathbf{e}_1$).
1. Compute the classical heat temperatures $\mathbf{T}(t) = e^{-\alpha L t}\mathbf{v}(0)$ ($\alpha = 1$) at $t \to \infty$.
2. Compute the continuous-time quantum walk probabilities $P_1(t), P_2(t)$ under $\boldsymbol{\psi}(t) = e^{-i L t}\mathbf{v}(0)$: does it ever reach steady state?

<details>
<summary>Show Step-by-Step Solution</summary>

1. **Classical dissipative heat ($e^{-L t}$):**
   $$\mathbf{T}(t) = \frac{1}{2}\begin{bmatrix} 1 \\ 1 \end{bmatrix} e^{0} + \frac{1}{2}\begin{bmatrix} 1 \\ -1 \end{bmatrix} e^{-2 t} = \begin{bmatrix} \frac{1}{2}(1 + e^{-2t}) \\ \frac{1}{2}(1 - e^{-2t}) \end{bmatrix}$$
   As $t \to \infty$, $e^{-2t} \to 0$, settling irreversibly into flat thermal equilibrium **$[0.50,\; 0.50]^T$**!
2. **Continuous-time unitary quantum walk ($e^{-i L t}$):** Swap $e^{-2t} \to e^{-2it}$:
   $$\boldsymbol{\psi}(t) = \frac{1}{2}\begin{bmatrix} 1 + e^{-2it} \\ 1 - e^{-2it} \end{bmatrix} \implies P_1(t) = \cos^2(t), \quad P_2(t) = \sin^2(t)$$
   Instead of settling at $[0.5, 0.5]^T$, the quantum probability **sloshes forever** between Node 1 ($P_1=1$ at $t=0, \pi$) and Node 2 ($P_2=1$ at $t=\pi/2, 3\pi/2$)—illustrating unmistakably why unitary walks cannot mimic entropy-increasing heat dissipation!

</details>

---

## 7. Summary & Bridge Forward to Modules 4–5 (Core & ME Quantum Algorithms)
- **Diffusive vs. Ballistic Spreading:** Classical random walks & explicit heat FD ($r \le 0.5$) grow diffusively ($\sigma \propto \sqrt{t}$); unitary Hadamard walks interfere constructively along $\pm 0.707$ Fourier caustics ($\sigma \propto t$) until $T_2$ dephasing restores diffusion.
- **Physics Guardrail:** Coherent quantum walks drive distinct graph-algorithm speedups ($O(\sqrt{N})$ spatial search for $d > 2$ discrete/Dirac, $d > 4$ continuous-time, or well-connected graphs; $\Theta(N^{2/3})$ element distinctness; exponential glued trees), not free parabolic heat PDE acceleration.
- **Verify Live & Modules 4–5 Ahead:** Explore the live Hadamard vs. Heat Diffusion `<canvas>` in `web/lesson_08.html` and run `projects/project_02_quantum_walk_heat_diffusion/`, then advance to **Module 4 (`lesson_algo_01.html`)** for Grover, QFT/QPE, Shor, and BB84, followed by **Module 5 (`lesson_sci_01.html`, `lesson_09.html`, `lesson_sci_02.html`, `lesson_10.html`–`lesson_12.html`) — Mechanical Engineering Quantum Algorithms: Trotter–Suzuki, HHL ($Ku = f$), QSVT, VQE, QAOA Truss Optimization & Quantum LBM CFD**!
