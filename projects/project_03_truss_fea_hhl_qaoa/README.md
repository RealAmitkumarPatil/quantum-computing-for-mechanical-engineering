# Project 3: Toy 2-Bar Truss FEA via HHL/VQE/VQLS & Discrete Sizing via QAOA

Hands-on NumPy, SciPy, and Qiskit project for **Module 3** of *Quantum Physics & Computing for Mechanical Engineers*, benchmarking three quantum algorithms on a canonical 2-DOF static structural truss problem against exact classical linear algebra and exhaustive discrete optimization.

> **Physics Integrity Notice:** All outputs are exact numerical simulations (`NumPy`, `SciPy`, and Qiskit `Statevector` / `StatevectorSampler`), distinct from conceptual Google Flow animations. Practical finite-element linear solving via HHL is gated by QRAM input-loading overhead, $O(\kappa^2)$ post-selection probability suppression on ill-conditioned meshes, and the full-vector readout bottleneck. Likewise, VQE/QAOA face $O(1/\epsilon^2)$ shot-noise overhead and connectivity/barren-plateau constraints compared against classical sparse AMG-PCG and Branch-and-Bound MILP solvers.

---

## Files

- `simulation.py` — Clean-room modular solvers for the canonical 2-bar truss FEA baseline, 4-qubit Qiskit HHL circuit + `StatevectorSampler` shot convergence + $\kappa$ scaling helper, Pauli-decomposed VQE & VQLS potential energy minimization, QAOA ($p=1, 2$) discrete truss sizing vs. classical exact enumeration, strict input validation, and headless plot generation (`web/assets/`).
- `test_simulation.py` — Automated `pytest` suite verifying conservation laws, exact spectral/displacement/energy solutions, Qiskit `Statevector` & `StatevectorSampler` cross-checks, QUBO/Ising equivalence, boolean/type/value error handling, headless PNG generation, and executed notebook/README validity.
- `notebook.ipynb` — Fully executed interactive Jupyter notebook (`nbformat` v4) walking through Parts A, B, and C with Qiskit circuit outputs and both embedded comparison figures.

---

## Quickstart & Usage

Run from the repository root (`Quantum_For_Engineers/`):

```bash
# Run all solvers, verify Qiskit metrics, and regenerate both PNG figures in web/assets/
python projects/project_03_truss_fea_hhl_qaoa/simulation.py

# Run the automated pytest verification suite
pytest -v projects/project_03_truss_fea_hhl_qaoa

# Run lint checks (including E402 import-order hygiene)
ruff check --no-cache projects/project_03_truss_fea_hhl_qaoa
```

### Generated Figures
- `web/assets/project_03_hhl_vqe_truss.png` — Left: 4-qubit HHL post-selected probabilities ($P(0)=0.90, P(1)=0.10$, $P_{\text{succ}}=62.5\%$, fidelity $>0.9999$) vs. exact truss displacement and 20,000-shot `StatevectorSampler`; Right: VQE Rayleigh quotient $E(\theta) = 3 - \sin\theta$ reaching $\lambda_{\min}=2.0$ at $\theta^*=\pi/2$ with inset VQLS $\Pi(\theta, s)$ convergence to $-0.1875$.
- `web/assets/project_03_qaoa_truss_sizing.png` — Left: QUBO design costs `[4, 1, 2, 7]` vs. QAOA $p=1$ ($81.0\%$) and $p=2$ ($99.7\%$) boosting optimal design $\vert 10\rangle$ above the $25\%$ uniform baseline; Right: HHL post-selection suppression $P_{\text{succ}} \sim 1/\kappa^2$ across condition numbers $\kappa \in [2, 10^4]$.

---

## Exact Numerical Verification Summary

| Solver / Check | Target Criterion | Verified Value |
| :--- | :--- | :--- |
| Classical Truss FEA ($\mathbf{K}\mathbf{u} = \mathbf{f}$) | $\mathbf{u}^* = [3/8, 1/8]^T$, $\Pi(\mathbf{u}^*) = -3/16$ | `[0.375, 0.125]`, `-0.1875` |
| Normalized State $\vert u\rangle$ | $P(0) = 0.90$, $P(1) = 0.10$ | `[0.900000, 0.100000]` |
| Part A — 4-Qubit HHL Ancilla Success | $P_{\text{succ}} = 5/8 = 0.625$ ($C = 2$) | `0.625000` |
| Part A — 4-Qubit HHL Fidelity & Uncompute | $\mathcal{F}(\vert u_{\text{HHL}}\rangle, \vert u\rangle) > 0.9999$ | `1.000000` (`leakage < 1e-12`) |
| Part A — Condition Number $\kappa$ Scaling | Log-log slope of $P_{\text{succ}} \sim 1/\kappa^2$ | `-2.000000` |
| Part B — VQE Ground Mode ($\mathbf{K} = 3I - X$) | $E(\pi/2) = \lambda_{\min} = 2.0$ ($\vert +\rangle$) | `2.000000` at $\theta^* = 1.570796$ |
| Part B — VQLS Potential Energy Minimization | $\mathbf{u}_{\text{VQLS}} = [0.375, 0.125]^T$, $\Pi = -0.1875$ | `[0.375, 0.125]`, `-0.187500` |
| Part C — Ising Operator $H_C$ Diagonal | Eigenvalues match `[4, 2, 1, 7]` | `[4.0, 2.0, 1.0, 7.0]` |
| Part C — QAOA ($p = 1$) vs. $25\%$ Baseline | $P(\vert 10\rangle) \gg 0.25$ | `0.810427` ($E = 1.373407$) |
| Part C — QAOA ($p = 2$) vs. Exact Optimum | $P(\vert 10\rangle) > 0.99$, $E \approx 1.0$ | `0.996560` ($E = 1.011668$) |
