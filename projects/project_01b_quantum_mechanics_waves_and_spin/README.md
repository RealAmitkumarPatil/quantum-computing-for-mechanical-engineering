# Project 1B: Quantum Mechanics — Wavefunctions, Spin-1/2 & Tunneling

Hands-on NumPy, SciPy, and Qiskit project for **Quantum Physics & Computing for Mechanical Engineers**, bridging classical continuum mechanics, modal vibration analysis, and wave optics to foundational quantum physics and superconducting transmon qubits.

> **Physics Integrity Notice:** All outputs are exact analytical evaluations or numerical simulations (NumPy, SciPy `eigh_tridiagonal` / Crank-Nicolson LU, and Qiskit `Statevector`), distinct from conceptual Google Flow animations. 1D quantum simulations require only $O(N)$ classical memory and serve to build physical intuition rather than claiming standalone 1D quantum computational speedups.

---

## Files

- `simulation.py` — Analytical solvers, 1D finite-difference TISE solver (`eigh_tridiagonal`), unitary Crank-Nicolson 1D TDSE wavepacket tunneling solver, charge-basis transmon solver, Qiskit `Statevector` spin-1/2 cross-checks, strict input validation, and headless plot generator (`--plots` -> `web/assets/`).
- `test_simulation.py` — Automated `pytest` verification suite covering photoelectric thresholds, double-slit coherence vs. which-way collapse, sequential Stern-Gerlach & Larmor precession (with Qiskit cross-checks), infinite/finite well & QHO eigenmodes ($\Delta x \Delta p \ge \hbar / 2$), rectangular barrier transmission, Crank-Nicolson norm conservation ($< 10^{-10}$), transmon negative anharmonicity, input validation, headless PNGs, and executed notebook checks.
- `notebook.ipynb` — Executed interactive Jupyter walkthrough (`nbformat` v4) progressing from Waves/Photoelectric $\to$ Stern-Gerlach & Larmor $\to$ TISE Wells $\to$ Tunneling & QHO $\to$ Transmon Qubit.

---

## Quickstart & Usage

Run from the repository root (`Quantum_For_Engineers/`):

```bash
# Run all physics benchmarks and generate all 6 PNG plots in web/assets/
python projects/project_01b_quantum_mechanics_waves_and_spin/simulation.py --plots

# Run the Project 1B pytest suite
pytest -v projects/project_01b_quantum_mechanics_waves_and_spin

# Run lint checks (including E402 import-order hygiene)
ruff check --no-cache .
ruff check --no-cache --select E402 .
```

### Generated Figures (`web/assets/`)

1. `web/assets/lesson_qm_01_double_slit_photoelectric.png` — Photoelectric cutoff $K_{\max} = \max(0, h\nu - \phi)$ ($\phi = 2.0\text{ eV}$) and double-slit coherent $\cos^2$ fringes vs. `which_way=True` flat sum.
2. `web/assets/lesson_qm_02_stern_gerlach_larmor.png` — Sequential $+Z \to +X \to -Z$ beam fractions ($100\% \to 50\% \to 25\%$), tilted $\cos^2(\theta/2)$ curve ($60^\circ \to 75\% / 25\%$), and Larmor precession $\langle X(t)\rangle, \langle Y(t)\rangle$ verified with Qiskit `Statevector`.
3. `web/assets/lesson_qm_03_wells_and_modes.png` — Infinite well $1:4:9$ ladder and $81.83\%$ center-half probability vs. finite well bound states with evanescent wall tails ($P(|x| > a) > 0$).
4. `web/assets/lesson_qm_04_tunneling_qho_transmon.png` — Exact rectangular barrier transmission $T$ vs. $\kappa a$ ($\kappa a = 2 \to 7.07\%$, $\kappa a = 4 \to 0.134\%$) and linear QHO spacing vs. transmon cosine-well negative anharmonicity ($\omega_{12} < \omega_{01}$).
5. `web/assets/project_01b_tdse_tunneling_wavepacket.png` — Unitary Crank-Nicolson 1D TDSE wavepacket snapshots before, during, and after barrier interaction ($R + I + T = 1.000000$).
6. `web/assets/project_01b_qho_and_sg_verification.png` — FD QHO eigenstates ($n=0,1,2$) with ground-state $\Delta x \Delta p = 0.5000\,\hbar$ alongside Qiskit `Statevector` residuals ($< 10^{-15}$).

---

## Verification Summary

| Verification Check | Metric / Criterion | Verified Value |
| :--- | :--- | :--- |
| Sequential Stern-Gerlach (`+Z -> +X -> -Z`) | Stage fractions `[1.0, 0.5, 0.5]`, cumulative `0.25` | `0.250000` (Qiskit diff `0.00e+00`) |
| Tilted Stern-Gerlach (`theta = 60 deg`) | `cos^2(30 deg) = 0.75`, `sin^2(30 deg) = 0.25` | `0.750000` / `0.250000` |
| Larmor Precession (`U(t) = exp(-i w0 t Z / 2)`) | Max Qiskit `Statevector` diff & norm drift | `4.44e-16` / `< 1e-14` |
| Infinite Well `[0, L]` (`n_points=401`) | `E_1:E_2:E_3` ladder & center `P(0.25L..0.75L)` | `1.0000 : 3.9999 : 8.9996`, `0.818303` |
| Finite Well (`V0 = 40`, width `2a = 1.0`) | `E_1 < E_1_inf` & wall penetration `P(|x| > a) > 0` | `3.225173 < 4.934777`, `13.53%` |
| QHO Ground State (`V = 0.5 x^2`) | Energy `0.5` & Heisenberg product `dx * dp` | `0.499968`, `0.50000000 * hbar` |
| Analytical Rectangular Barrier (`V0 = 2E`) | `kappa*a = 2.0` & `4.0` transmission | `0.070651` (`7.07%`) & `0.001341` (`0.134%`) |
| Crank-Nicolson 1D TDSE Tunneling | Max norm drift `< 1e-10`, `R + I + T == 1.0` | `4.685e-14`, `0.8608 + 0.0000 + 0.1392 = 1.0` |
| Transmon Cosine Well (`E_J=15`, `E_C=0.3`) | Negative anharmonicity `omega_12 - omega_01 < 0` | `5.3378 - 5.6826 = -0.3448 GHz` |
