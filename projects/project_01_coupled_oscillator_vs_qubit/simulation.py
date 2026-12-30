"""Project 1: Classical 2-DOF Coupled Spring-Mass Oscillator vs. 1-Qubit Rabi Oscillation.

Exact numerical simulations comparing:
1. Undamped 2-DOF coupled spring-mass modal & ODE dynamics (NumPy + SciPy).
2. Resonant 1-qubit Rabi oscillations under H = (Omega / 2) * sigma_x using:
   - Exact matrix exponential U(t) = exp(-i * H * t) in NumPy/SciPy,
   - Qiskit QuantumCircuit + Statevector exact simulation,
   - Qiskit StatevectorSampler finite-shot measurement simulation.

Physics Integrity Note:
All outputs from this module are exact mathematical/numerical simulations
(distinct from conceptual Google Flow animations). In the weak-coupling limit
(k_c << k), the slow classical energy-transfer envelope matches the quantum
Rabi probability curves cos^2(Omega * t / 2) and sin^2(Omega * t / 2), while
strong coupling and finite-shot measurement noise expose the physical limits
of the analogy.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit.quantum_info import Statevector
from scipy.integrate import solve_ivp
from scipy.linalg import eigh, expm

PAULI_X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)


def _validate_real_scalar(name: str, val: Any) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float, np.integer, np.floating)):
        raise TypeError(f"Parameter '{name}' must be a real number, got {val!r}.")
    fval = float(val)
    if not math.isfinite(fval):
        raise ValueError(f"Parameter '{name}' must be finite, got {val}.")
    return fval


def _validate_int(name: str, val: Any, minimum: int = 1) -> int:
    if isinstance(val, bool) or not isinstance(val, (int, np.integer)):
        raise TypeError(f"'{name}' must be an integer >= {minimum}, got {val!r}.")
    ival = int(val)
    if ival < minimum:
        raise ValueError(f"'{name}' must be >= {minimum}, got {ival}.")
    return ival


@dataclass(frozen=True)
class OscillatorParams:
    """Physical parameters for a symmetric 2-DOF coupled spring-mass system.

    Attributes:
        m: Mass of each identical block (kg), strictly positive.
        k: Wall spring stiffness (N/m), strictly positive.
        k_c: Central coupling spring stiffness (N/m), non-negative.
        x0: Initial displacement of Mass 1 (m); Mass 2 starts at 0, both at rest.
    """

    m: float = 1.0
    k: float = 10.0
    k_c: float = 0.5
    x0: float = 1.0

    def __post_init__(self) -> None:
        m_val = _validate_real_scalar("m", self.m)
        k_val = _validate_real_scalar("k", self.k)
        kc_val = _validate_real_scalar("k_c", self.k_c)
        x0_val = _validate_real_scalar("x0", self.x0)
        if m_val <= 0.0:
            raise ValueError(f"Mass 'm' must be strictly positive, got {m_val}.")
        if k_val <= 0.0:
            raise ValueError(f"Wall stiffness 'k' must be strictly positive, got {k_val}.")
        if kc_val < 0.0:
            raise ValueError(f"Coupling stiffness 'k_c' must be non-negative, got {kc_val}.")
        object.__setattr__(self, "m", m_val)
        object.__setattr__(self, "k", k_val)
        object.__setattr__(self, "k_c", kc_val)
        object.__setattr__(self, "x0", x0_val)


def _validate_params(params: Any) -> OscillatorParams:
    if not isinstance(params, OscillatorParams):
        raise TypeError(
            f"'params' must be an OscillatorParams instance, got {type(params).__name__}."
        )
    return params


def build_oscillator_matrices(params: OscillatorParams) -> tuple[np.ndarray, np.ndarray]:
    """Construct the 2x2 mass matrix M and stiffness matrix K."""
    params = _validate_params(params)
    mass_matrix = np.array([[params.m, 0.0], [0.0, params.m]], dtype=float)
    stiffness_matrix = np.array(
        [
            [params.k + params.k_c, -params.k_c],
            [-params.k_c, params.k + params.k_c],
        ],
        dtype=float,
    )
    return mass_matrix, stiffness_matrix


def solve_modal_analysis(
    params: OscillatorParams,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Solve the generalized FEA eigenproblem K * phi = omega^2 * M * phi.

    Returns:
        omega: Natural angular frequencies [omega_1, omega_2] (rad/s), sorted ascending.
        phi: 2x2 matrix whose columns are mass-orthonormal mode shapes (phi^T M phi = I).
        M: 2x2 mass matrix.
        K: 2x2 stiffness matrix.
    """
    mass_matrix, stiffness_matrix = build_oscillator_matrices(params)
    eigenvalues, eigenvectors = eigh(stiffness_matrix, mass_matrix)
    eigenvalues = np.maximum(eigenvalues, 0.0)
    omega = np.sqrt(eigenvalues)

    # Canonicalize column signs deterministically (first non-zero entry positive)
    for col in range(eigenvectors.shape[1]):
        for entry in eigenvectors[:, col]:
            if abs(entry) > 1e-12:
                if entry < 0.0:
                    eigenvectors[:, col] *= -1.0
                break

    return omega, eigenvectors, mass_matrix, stiffness_matrix


def _validate_time_array(t: np.ndarray) -> np.ndarray:
    raw = np.asarray(t)
    if raw.ndim != 1:
        raise ValueError(f"Time array 't' must be 1D, got shape {raw.shape}.")
    if raw.size == 0:
        return np.array([], dtype=float)
    if raw.dtype == object:
        t_arr = np.array([_validate_real_scalar("t[]", item) for item in raw.tolist()], dtype=float)
    elif np.issubdtype(raw.dtype, np.integer) or np.issubdtype(raw.dtype, np.floating):
        t_arr = raw.astype(float, copy=False)
    else:
        raise TypeError(f"Time array 't' must contain real numbers, got dtype {raw.dtype}.")
    if not np.all(np.isfinite(t_arr)):
        raise ValueError("Time array 't' must contain only finite numbers.")
    return t_arr


def _compute_oscillator_energies(
    params: OscillatorParams,
    x1: np.ndarray,
    x2: np.ndarray,
    v1: np.ndarray,
    v2: np.ndarray,
) -> dict[str, np.ndarray]:
    e1_local = 0.5 * params.m * v1**2 + 0.5 * params.k * x1**2
    e2_local = 0.5 * params.m * v2**2 + 0.5 * params.k * x2**2
    e_coupling = 0.5 * params.k_c * (x1 - x2) ** 2
    e_total = e1_local + e2_local + e_coupling

    e_init = 0.5 * (params.k + params.k_c) * params.x0**2
    if e_init > 0.0:
        e1_share = (e1_local + 0.5 * e_coupling) / e_total
        e2_share = (e2_local + 0.5 * e_coupling) / e_total
    else:
        e1_share = np.zeros_like(e_total)
        e2_share = np.zeros_like(e_total)

    return {
        "E1_local": e1_local,
        "E2_local": e2_local,
        "E_coupling": e_coupling,
        "E_total": e_total,
        "E1_share": e1_share,
        "E2_share": e2_share,
    }


def simulate_coupled_oscillator_analytical(
    params: OscillatorParams,
    t: np.ndarray,
) -> dict[str, Any]:
    """Compute exact closed-form modal dynamics for x(0) = [x0, 0]^T, v(0) = [0, 0]^T."""
    params = _validate_params(params)
    t_arr = _validate_time_array(t)
    omega_1 = math.sqrt(params.k / params.m)
    omega_2 = math.sqrt((params.k + 2.0 * params.k_c) / params.m)
    omega_beat = omega_2 - omega_1

    x1 = 0.5 * params.x0 * (np.cos(omega_1 * t_arr) + np.cos(omega_2 * t_arr))
    x2 = 0.5 * params.x0 * (np.cos(omega_1 * t_arr) - np.cos(omega_2 * t_arr))
    v1 = -0.5 * params.x0 * (omega_1 * np.sin(omega_1 * t_arr) + omega_2 * np.sin(omega_2 * t_arr))
    v2 = -0.5 * params.x0 * (omega_1 * np.sin(omega_1 * t_arr) - omega_2 * np.sin(omega_2 * t_arr))

    energies = _compute_oscillator_energies(params, x1, x2, v1, v2)
    envelope_1 = np.cos(0.5 * omega_beat * t_arr) ** 2
    envelope_2 = np.sin(0.5 * omega_beat * t_arr) ** 2

    return {
        "t": t_arr,
        "x1": x1,
        "x2": x2,
        "v1": v1,
        "v2": v2,
        "omega1": omega_1,
        "omega2": omega_2,
        "omega_beat": omega_beat,
        "envelope_1": envelope_1,
        "envelope_2": envelope_2,
        **energies,
    }


def simulate_coupled_oscillator_ode(
    params: OscillatorParams,
    t: np.ndarray,
    rtol: float = 1e-10,
    atol: float = 1e-12,
) -> dict[str, Any]:
    """Integrate M * x_ddot + K * x = 0 numerically via high-order Runge-Kutta (DOP853)."""
    params = _validate_params(params)
    rtol = _validate_real_scalar("rtol", rtol)
    atol = _validate_real_scalar("atol", atol)
    if rtol <= 0.0:
        raise ValueError(f"Parameter 'rtol' must be strictly positive, got {rtol}.")
    if atol <= 0.0:
        raise ValueError(f"Parameter 'atol' must be strictly positive, got {atol}.")
    t_arr = _validate_time_array(t)
    if t_arr.size == 0:
        empty = np.array([], dtype=float)
        return {
            "t": empty,
            "x1": empty,
            "x2": empty,
            "v1": empty,
            "v2": empty,
            **_compute_oscillator_energies(params, empty, empty, empty, empty),
        }

    if np.any(t_arr < 0.0):
        raise ValueError("ODE integration requires non-negative time samples (t >= 0).")
    if t_arr.size > 1 and np.any(np.diff(t_arr) < 0.0):
        raise ValueError("Time array 't' must be non-decreasing for ODE integration.")

    y0 = np.array([params.x0, 0.0, 0.0, 0.0], dtype=float)
    if float(t_arr[-1]) == 0.0:
        x1 = np.full_like(t_arr, params.x0)
        x2 = np.zeros_like(t_arr)
        v1 = np.zeros_like(t_arr)
        v2 = np.zeros_like(t_arr)
    else:
        _, stiffness = build_oscillator_matrices(params)
        inv_m_k = stiffness / params.m

        def rhs(_ti: float, y: np.ndarray) -> np.ndarray:
            pos = y[:2]
            vel = y[2:]
            acc = -(inv_m_k @ pos)
            return np.concatenate([vel, acc])

        t_unique, inverse_idx = np.unique(t_arr, return_inverse=True)

        sol = solve_ivp(
            rhs,
            t_span=(0.0, float(t_unique[-1])),
            y0=y0,
            t_eval=t_unique,
            method="DOP853",
            rtol=rtol,
            atol=atol,
        )
        if not sol.success:
            raise RuntimeError(f"ODE solver failed: {sol.message}")
        x1 = sol.y[0][inverse_idx]
        x2 = sol.y[1][inverse_idx]
        v1 = sol.y[2][inverse_idx]
        v2 = sol.y[3][inverse_idx]

    energies = _compute_oscillator_energies(params, x1, x2, v1, v2)
    return {
        "t": t_arr,
        "x1": x1,
        "x2": x2,
        "v1": v1,
        "v2": v2,
        **energies,
    }


def build_rabi_circuit(omega_rabi: float, t: float, measure: bool = False) -> QuantumCircuit:
    """Build a 1-qubit Qiskit circuit implementing U(t) = exp(-i * (Omega/2) * sigma_x * t).

    In Qiskit, R_x(theta) = exp(-i * (theta / 2) * sigma_x), so theta = omega_rabi * t.
    """
    omega_rabi = _validate_real_scalar("omega_rabi", omega_rabi)
    t = _validate_real_scalar("t", t)
    qc = QuantumCircuit(1, name="rabi_1q")
    qc.rx(omega_rabi * t, 0)
    if measure:
        qc.measure_all()
    return qc


def simulate_rabi_exact_numpy(omega_rabi: float, t: np.ndarray) -> dict[str, Any]:
    """Compute exact 1-qubit Rabi dynamics via matrix exponential U(t) = exp(-i H t)."""
    omega_rabi = _validate_real_scalar("omega_rabi", omega_rabi)
    t_arr = _validate_time_array(t)
    hamiltonian = 0.5 * omega_rabi * PAULI_X
    psi0 = np.array([1.0, 0.0], dtype=np.complex128)

    n = t_arr.size
    alpha = np.empty(n, dtype=np.complex128)
    beta = np.empty(n, dtype=np.complex128)
    unitaries = np.empty((n, 2, 2), dtype=np.complex128)

    for idx, ti in enumerate(t_arr):
        u_t = expm(-1j * hamiltonian * float(ti))
        psi_t = u_t @ psi0
        unitaries[idx] = u_t
        alpha[idx] = psi_t[0]
        beta[idx] = psi_t[1]

    p0 = np.abs(alpha) ** 2
    p1 = np.abs(beta) ** 2
    norm_sq = p0 + p1

    return {
        "t": t_arr,
        "omega_rabi": omega_rabi,
        "hamiltonian": hamiltonian,
        "unitaries": unitaries,
        "alpha": alpha,
        "beta": beta,
        "p0": p0,
        "p1": p1,
        "norm_sq": norm_sq,
    }


def simulate_rabi_qiskit_statevector(omega_rabi: float, t: np.ndarray) -> dict[str, Any]:
    """Evaluate exact 1-qubit Rabi amplitudes and probabilities using Qiskit Statevector."""
    omega_rabi = _validate_real_scalar("omega_rabi", omega_rabi)
    t_arr = _validate_time_array(t)

    n = t_arr.size
    alpha = np.empty(n, dtype=np.complex128)
    beta = np.empty(n, dtype=np.complex128)

    for idx, ti in enumerate(t_arr):
        qc = build_rabi_circuit(omega_rabi, float(ti), measure=False)
        sv = Statevector.from_instruction(qc)
        alpha[idx] = sv.data[0]
        beta[idx] = sv.data[1]

    p0 = np.abs(alpha) ** 2
    p1 = np.abs(beta) ** 2
    norm_sq = p0 + p1

    return {
        "t": t_arr,
        "omega_rabi": omega_rabi,
        "alpha": alpha,
        "beta": beta,
        "p0": p0,
        "p1": p1,
        "norm_sq": norm_sq,
    }


def simulate_rabi_qiskit_shots(
    omega_rabi: float,
    t: np.ndarray,
    shots: int = 2048,
    seed: int | None = 42,
) -> dict[str, Any]:
    """Simulate finite-shot projective measurements of Rabi oscillation via Qiskit StatevectorSampler."""
    omega_rabi = _validate_real_scalar("omega_rabi", omega_rabi)
    shots = _validate_int("shots", shots, minimum=1)
    if seed is not None:
        seed = _validate_int("seed", seed, minimum=0)
    t_arr = _validate_time_array(t)

    n = t_arr.size
    if n == 0:
        empty_f = np.array([], dtype=float)
        empty_i = np.array([], dtype=int)
        return {
            "t": empty_f,
            "omega_rabi": omega_rabi,
            "shots": shots,
            "counts_0": empty_i,
            "counts_1": empty_i,
            "p0_est": empty_f,
            "p1_est": empty_f,
            "std_err": empty_f,
        }

    circuits = [build_rabi_circuit(omega_rabi, float(ti), measure=True) for ti in t_arr]
    sampler = StatevectorSampler(seed=seed)
    result = sampler.run(circuits, shots=shots).result()

    counts_0 = np.empty(n, dtype=int)
    counts_1 = np.empty(n, dtype=int)
    for idx, pub_result in enumerate(result):
        counts = pub_result.data.meas.get_counts()
        counts_0[idx] = int(counts.get("0", 0))
        counts_1[idx] = int(counts.get("1", 0))

    p0_est = counts_0 / float(shots)
    p1_est = counts_1 / float(shots)
    std_err = np.sqrt(p0_est * (1.0 - p0_est) / float(shots))

    return {
        "t": t_arr,
        "omega_rabi": omega_rabi,
        "shots": shots,
        "counts_0": counts_0,
        "counts_1": counts_1,
        "p0_est": p0_est,
        "p1_est": p1_est,
        "std_err": std_err,
    }


def compare_oscillator_and_qubit(
    params: OscillatorParams | None = None,
    n_beat_periods: float = 1.5,
    n_points: int = 1200,
    shot_points: int = 25,
    shots: int = 2048,
    seed: int | None = 42,
) -> dict[str, Any]:
    """Run matched classical 2-DOF oscillator and 1-qubit Rabi simulations (Omega_Rabi = omega_beat)."""
    if params is None:
        params = OscillatorParams()
    else:
        params = _validate_params(params)
    n_beat_periods = _validate_real_scalar("n_beat_periods", n_beat_periods)
    if n_beat_periods <= 0.0:
        raise ValueError(f"'n_beat_periods' must be positive and finite, got {n_beat_periods}.")
    n_points = _validate_int("n_points", n_points, minimum=2)
    shot_points = _validate_int("shot_points", shot_points, minimum=2)
    shots = _validate_int("shots", shots, minimum=1)
    if seed is not None:
        seed = _validate_int("seed", seed, minimum=0)

    omega, phi, mass_matrix, stiffness_matrix = solve_modal_analysis(params)
    omega_beat = float(omega[1] - omega[0])

    if omega_beat > 0.0:
        t_end = n_beat_periods * (2.0 * math.pi / omega_beat)
    else:
        t_end = n_beat_periods * (2.0 * math.pi / float(omega[0]))

    t_dense = np.linspace(0.0, t_end, n_points)
    t_shots = np.linspace(0.0, t_end, shot_points)

    classical_analytical = simulate_coupled_oscillator_analytical(params, t_dense)
    classical_ode = simulate_coupled_oscillator_ode(params, t_dense)
    rabi_numpy = simulate_rabi_exact_numpy(omega_beat, t_dense)
    rabi_qiskit = simulate_rabi_qiskit_statevector(omega_beat, t_dense)
    rabi_shots = simulate_rabi_qiskit_shots(omega_beat, t_shots, shots=shots, seed=seed)

    return {
        "params": params,
        "modal": {
            "omega": omega,
            "phi": phi,
            "M": mass_matrix,
            "K": stiffness_matrix,
            "omega_beat": omega_beat,
        },
        "t_dense": t_dense,
        "t_shots": t_shots,
        "classical_analytical": classical_analytical,
        "classical_ode": classical_ode,
        "rabi_numpy": rabi_numpy,
        "rabi_qiskit": rabi_qiskit,
        "rabi_shots": rabi_shots,
    }


def plot_comparison(results: dict[str, Any], save_path: str | Path | None = None):
    """Create a 3-panel comparison plot of classical coupled oscillator vs. 1-qubit Rabi dynamics."""
    import matplotlib.pyplot as plt

    t = results["t_dense"]
    ca = results["classical_analytical"]
    rq = results["rabi_qiskit"]
    rs = results["rabi_shots"]
    params: OscillatorParams = results["params"]
    omega_beat = results["modal"]["omega_beat"]

    fig, axes = plt.subplots(3, 1, figsize=(10, 9.5), sharex=True, constrained_layout=True)

    # Panel 1: Classical displacements
    axes[0].plot(t, ca["x1"], label=r"Mass 1 displacement $x_1(t)$", color="#0f4c81", lw=1.4)
    axes[0].plot(t, ca["x2"], label=r"Mass 2 displacement $x_2(t)$", color="#d97706", lw=1.2, alpha=0.85)
    max_amp = max(
        float(np.max(np.abs(ca["x1"]))) if ca["x1"].size else 1.0,
        float(np.max(np.abs(ca["x2"]))) if ca["x2"].size else 1.0,
        1e-6,
    )
    axes[0].set_ylim(-1.12 * max_amp, 1.38 * max_amp)
    axes[0].set_ylabel("Displacement (m)")
    axes[0].set_title(
        f"Classical 2-DOF Coupled Oscillator ($m={params.m}$ kg, $k={params.k}$ N/m, "
        f"$k_c={params.k_c}$ N/m) vs. 1-Qubit Rabi Oscillation ($\\Omega = {omega_beat:.4f}$ rad/s)"
    )
    axes[0].legend(loc="upper center", ncol=2, frameon=True, framealpha=0.92)
    axes[0].grid(True, alpha=0.3)

    # Panel 2: Classical energy share vs Quantum probabilities
    axes[1].plot(
        t,
        ca["E1_share"],
        label=r"Classical Mass 1 energy share $E_1(t)/E_{\mathrm{tot}}$",
        color="#0f4c81",
        lw=2.0,
        alpha=0.85,
    )
    axes[1].plot(
        t,
        rq["p0"],
        "--",
        label=r"Qiskit Statevector $P(|0\rangle; t) = \cos^2(\Omega t/2)$",
        color="#059669",
        lw=2.0,
    )
    axes[1].errorbar(
        rs["t"],
        rs["p0_est"],
        yerr=2.0 * rs["std_err"],
        fmt="o",
        ms=4.5,
        capsize=3,
        color="#dc2626",
        label=f"Qiskit Sampler ({rs['shots']} shots, $\\pm 2\\sigma$)",
    )
    axes[1].set_ylabel("Energy Fraction / Probability")
    axes[1].set_ylim(-0.08, 1.36)
    axes[1].legend(loc="upper center", ncol=2, frameon=True, framealpha=0.92)
    axes[1].grid(True, alpha=0.3)

    # Panel 3: Conservation law residuals
    e_init = float(ca["E_total"][0]) if ca["E_total"].size else 0.0
    if e_init > 0.0:
        e_rel_err = np.abs(results["classical_ode"]["E_total"] - e_init) / e_init
    else:
        e_rel_err = np.zeros_like(t)
    p_err = np.abs(rq["norm_sq"] - 1.0)

    axes[2].semilogy(t, np.maximum(e_rel_err, 1e-16), label="Classical ODE Energy Rel. Error", color="#0f4c81")
    axes[2].semilogy(t, np.maximum(p_err, 1e-16), "--", label=r"Qiskit $| |\alpha|^2 + |\beta|^2 - 1 |$", color="#059669")
    max_err = max(
        float(np.max(e_rel_err)) if e_rel_err.size else 0.0,
        float(np.max(p_err)) if p_err.size else 0.0,
    )
    top_err = max(1e-8, max_err * 10.0)
    axes[2].set_ylim(3e-17, top_err)
    axes[2].set_xlabel("Time $t$ (s)")
    axes[2].set_ylabel("Conservation Residual")
    axes[2].legend(loc="center right", frameon=True, framealpha=0.92)
    axes[2].grid(True, alpha=0.3)

    if save_path is not None:
        out_path = Path(save_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=150)

    return fig


def main() -> None:
    """CLI entry point running the default weak-coupling comparison and printing summary checks."""
    results = compare_oscillator_and_qubit()
    modal = results["modal"]
    ca = results["classical_analytical"]
    co = results["classical_ode"]
    rn = results["rabi_numpy"]
    rq = results["rabi_qiskit"]
    rs = results["rabi_shots"]

    max_ode_diff = float(np.max(np.abs(ca["x1"] - co["x1"])))
    max_energy_drift = float(np.max(np.abs(co["E_total"] - ca["E_total"][0])) / ca["E_total"][0])
    max_prob_drift = float(np.max(np.abs(rq["norm_sq"] - 1.0)))
    max_numpy_qiskit_diff = float(np.max(np.abs(rn["p0"] - rq["p0"])))
    max_envelope_diff = float(np.max(np.abs(ca["E1_share"] - rq["p0"])))

    print("=== Project 1: 2-DOF Coupled Oscillator vs. 1-Qubit Rabi Oscillation ===")
    print(f"Natural frequencies: omega_1 = {modal['omega'][0]:.6f} rad/s, omega_2 = {modal['omega'][1]:.6f} rad/s")
    print(f"Matched beat / Rabi frequency: Omega = {modal['omega_beat']:.6f} rad/s")
    print(f"Max |x1_analytical - x1_ODE|            : {max_ode_diff:.3e} m")
    print(f"Max classical ODE energy rel. drift     : {max_energy_drift:.3e}")
    print(f"Max Qiskit ||alpha|^2 + |beta|^2 - 1|   : {max_prob_drift:.3e}")
    print(f"Max |P0_NumPy_expm - P0_Qiskit_SV|      : {max_numpy_qiskit_diff:.3e}")
    print(f"Max |E1_share - P0_exact| (k_c/k = 0.05): {max_envelope_diff:.4f}")
    print(f"Qiskit Sampler shot points              : {len(rs['t'])} points x {rs['shots']} shots")


if __name__ == "__main__":
    main()
