# Project 2: Discrete-Time Quantum Walk vs. 1D Heat Diffusion

Hands-on NumPy + Qiskit project for **Module 2** of *Quantum Physics & Computing for Mechanical Engineers*, comparing a 1D explicit finite-difference heat conduction solver (diffusive spreading $\sigma \propto \sqrt{t}$) against a 1D discrete-time Hadamard quantum walk (ballistic spreading $\sigma \propto t$) and cross-checking the unitary walk against an explicit 4-qubit Qiskit `Statevector` circuit.

> **Physics Integrity Notice:** All outputs are exact numerical simulations (NumPy and Qiskit `Statevector`), distinct from conceptual Google Flow animations. Ballistic spreading requires phase coherence across every step; on noisy intermediate-scale quantum (NISQ) hardware, $T_2$ dephasing and multi-controlled gate errors destroy interference and collapse the walk back into classical diffusive spreading ($\sigma \propto \sqrt{t}$). Simulating a 1D quantum walk classically costs only $O(t)$ memory and $O(t^2)$ time, so this project teaches interference physics rather than a standalone 1D quantum speedup.

---

## Files

- `simulation.py` — Core solvers, input validation, 4-qubit Qiskit circuit builder & verifier, log-log scaling fitter, and headless high-DPI plot generator (`web/assets/`).
- `test_simulation.py` — Automated `pytest` verification suite covering conservation laws, CFL stability, mirror symmetry, exact discrete heat variance, 4-qubit Qiskit agreement, scaling slopes, boolean/type rejection, and headless plotting.
- `notebook.ipynb` — Executed interactive Jupyter walkthrough (`nbformat` v4) displaying the physics setup, conservation checks, 4-qubit Qiskit circuit diagram, and both comparison figures.

---

## Quickstart & Usage

Run from the repository root (`Quantum_For_Engineers/`):

```bash
# Run full simulation, Qiskit 4-qubit verification, and regenerate both PNG plots in web/assets/
python projects/project_02_quantum_walk_heat_diffusion/simulation.py

# Run the automated pytest verification suite
pytest -v projects/project_02_quantum_walk_heat_diffusion

# Run lint checks (including E402 import-order hygiene)
ruff check --no-cache projects/project_02_quantum_walk_heat_diffusion
```

### Generated Figures
- `web/assets/project_02_heat_vs_qwalk_profiles.png` — Spatial distribution at $t = 40$ steps comparing the smooth classical Gaussian bell curve ($r = 0.25$) against twin-peaked quantum walk interference fringes near $\pm t / \sqrt{2}$.
- `web/assets/project_02_spreading_scaling.png` — Log-log RMS spread $\sigma(t)$ over $t \in [4, 60]$ comparing diffusive ($\sigma \propto t^{0.50}$) vs. ballistic ($\sigma \propto t^{1.00}$) transport.

---

## Verification Summary

| Verification Check | Metric / Criterion | Verified Value |
| :--- | :--- | :--- |
| 1D Heat Thermal Mass Conservation (`0..60` steps, `r = 0.25`) | $\max \lvert \sum_x T(x, t) - 1 \rvert < 10^{-13}$ | `2.220e-16` |
| 1D Heat Analytical Variance Match ($\sigma^2 = 2 r t$) | $\max \lvert \sigma_{\text{heat}}^2(t) - 2 r t \rvert < 10^{-12}$ | `7.105e-15` |
| 1D Heat Mirror Symmetry | $\max \lvert \langle x \rangle_{\text{heat}} \rvert < 10^{-13}$ | `4.658e-16` |
| Explicit FTCS CFL Guardrail ($r = \alpha \Delta t / \Delta x^2 > 0.5$) | Raises `ValueError` | Enforced |
| Quantum Walk Probability Conservation (`0..60` steps) | $\max \lvert \sum_x P(x, t) - 1 \rvert < 10^{-14}$ | `6.661e-16` |
| Quantum Walk Symmetry (coin $\frac{1}{\sqrt{2}}(\vert 0\rangle + i\vert 1\rangle)$) | $\max \lvert \langle x \rangle_{\text{QW}} \rvert < 10^{-13}$ | `1.665e-15` |
| Qiskit 4-Qubit Cross-Check (`n_sites = 8`, `n_steps = 3`) | $\max \lvert P_{\text{Qiskit}} - P_{\text{NumPy}} \rvert < 10^{-12}$ | `1.332e-15` |
| Qiskit 4-Qubit Complex Statevector Agreement | $\max \lvert \psi_{\text{Qiskit}} - \psi_{\text{NumPy}} \rvert < 10^{-12}$ | `1.058e-15` |
| Diffusive Log-Log Scaling Slope ($t \in [4, 60]$) | $\gamma_{\text{heat}} \in [0.47, 0.53]$ | `0.500000` |
| Ballistic Log-Log Scaling Slope ($t \in [4, 60]$) | $\gamma_{\text{QW}} \in [0.95, 1.03]$ | `0.990358` |
| RMS Width at $t = 40$ Steps | $\sigma_{\text{heat}}$ vs. $\sigma_{\text{QW}}$ | `4.472136` vs. `21.658608` (`4.84x`) |
