"""Project 1B: Quantum Mechanics — Wavefunctions, Spin-1/2 & Tunneling.

Exact numerical simulations and analytical benchmarks bridging mechanical engineering
continuum mechanics / modal analysis to foundational quantum mechanics:
1. Photoelectric effect threshold K_max = max(0, E - phi) and Fraunhofer double-slit
   interference (coherent cos^2 fringes vs. incoherent which-way sum).
2. Sequential Stern-Gerlach spin-1/2 analyzers (+Z -> +X -> -Z, arbitrary tilt
   theta in the XZ plane) and exact unitary Larmor precession U(t) = exp(-i w0 t Z / 2),
   cross-checked against Qiskit QuantumCircuit + Statevector.
3. Symmetric tridiagonal finite-difference 1D Time-Independent Schrodinger Equation
   (TISE) solver (scipy.linalg.eigh_tridiagonal) for the infinite square well, finite
   potential well (evanescent wall penetration), and quantum harmonic oscillator (QHO)
   with exact spectral momentum uncertainty dx * dp >= hbar / 2.
4. Exact analytical rectangular barrier transmission (E < V0 tunneling, E == V0 limit,
   and E > V0 over-barrier resonances) alongside a unitary Crank-Nicolson 1D TDSE
   Gaussian wavepacket tunneling solver (norm conserved to < 1e-13, R + I + T = 1).
5. Superconducting transmon cosine well H = 4 E_C n^2 - E_J cos(phi) in the charge
   basis via eigh_tridiagonal, demonstrating negative anharmonicity omega_12 < omega_01.

Physics Integrity Note:
All outputs are exact analytical evaluations or numerical simulations (NumPy, SciPy,
and Qiskit Statevector), distinct from conceptual Google Flow animations. 1D quantum
mechanics simulations here require O(N) classical memory and are taught to build exact
physical intuition rather than as a claim of standalone 1D quantum speedup.
"""

from __future__ import annotations

import argparse
import math
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp, Statevector
from scipy.integrate import cumulative_trapezoid
from scipy.linalg import eigh_tridiagonal, expm
from scipy.sparse import diags
from scipy.sparse.linalg import splu

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_ASSETS_DIR = REPO_ROOT / "web" / "assets"

PAULI_X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
PAULI_Y = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
PAULI_Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
INV_SQRT2 = math.sqrt(0.5)


def _get_pyplot():
    import matplotlib

    if "matplotlib.pyplot" not in sys.modules:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    return plt


def _validate_real_scalar(name: str, val: Any) -> float:
    if isinstance(val, (bool, np.bool_)) or not isinstance(
        val, (int, float, np.integer, np.floating)
    ):
        raise TypeError(f"Parameter '{name}' must be a real number, got {val!r}.")
    fval = float(val)
    if not math.isfinite(fval):
        raise ValueError(f"Parameter '{name}' must be finite, got {val}.")
    return fval


def _validate_positive_scalar(name: str, val: Any) -> float:
    fval = _validate_real_scalar(name, val)
    if fval <= 0.0:
        raise ValueError(f"Parameter '{name}' must be strictly positive, got {fval}.")
    return fval


def _validate_nonnegative_scalar(name: str, val: Any) -> float:
    fval = _validate_real_scalar(name, val)
    if fval < 0.0:
        raise ValueError(f"Parameter '{name}' must be non-negative, got {fval}.")
    return fval


def _validate_int(name: str, val: Any, minimum: int = 1) -> int:
    if isinstance(val, (bool, np.bool_)) or not isinstance(val, (int, np.integer)):
        raise TypeError(f"Parameter '{name}' must be an integer >= {minimum}, got {val!r}.")
    ival = int(val)
    if ival < minimum:
        raise ValueError(f"Parameter '{name}' must be >= {minimum}, got {ival}.")
    return ival


def _validate_bool(name: str, val: Any) -> bool:
    if not isinstance(val, (bool, np.bool_)):
        raise TypeError(f"Parameter '{name}' must be a boolean, got {val!r}.")
    return bool(val)


def _validate_real_1d_array(name: str, values: Any) -> np.ndarray:
    if isinstance(values, (str, bytes, dict, set, bool, np.bool_)) or not isinstance(
        values, (list, tuple, np.ndarray)
    ):
        raise TypeError(
            f"Parameter '{name}' must be a 1D sequence/ndarray of real numbers, "
            f"got {type(values).__name__}."
        )
    raw = np.asarray(values)
    if raw.ndim != 1:
        raise ValueError(f"Parameter '{name}' must be 1D, got shape {raw.shape}.")
    if raw.size == 0:
        return np.array([], dtype=float)
    if raw.dtype == np.bool_:
        raise TypeError(f"Parameter '{name}' must contain real numbers, not booleans.")
    if isinstance(values, (list, tuple)):
        arr = np.array(
            [_validate_real_scalar(f"{name}[]", item) for item in values],
            dtype=float,
        )
    elif raw.dtype == object:
        arr = np.array(
            [_validate_real_scalar(f"{name}[]", item) for item in raw.tolist()],
            dtype=float,
        )
    elif np.issubdtype(raw.dtype, np.integer) or np.issubdtype(raw.dtype, np.floating):
        arr = raw.astype(float, copy=False)
    else:
        raise TypeError(f"Parameter '{name}' must contain real numbers, got dtype {raw.dtype}.")
    if not np.all(np.isfinite(arr)):
        raise ValueError(f"Parameter '{name}' must contain only finite numbers.")
    return arr


def _validate_output_dir(output_dir: str | Path | None) -> Path:
    if output_dir is None:
        return DEFAULT_ASSETS_DIR
    if isinstance(output_dir, bool) or not isinstance(output_dir, (str, Path)):
        raise TypeError(
            f"Parameter 'output_dir' must be a path or None, got {type(output_dir).__name__}."
        )
    return Path(output_dir)


def _validate_save_path(save_path: str | Path | None) -> Path | None:
    if save_path is None:
        return None
    if isinstance(save_path, bool) or not isinstance(save_path, (str, Path)):
        raise TypeError(
            f"Parameter 'save_path' must be a path or None, got {type(save_path).__name__}."
        )
    return Path(save_path)


def _validate_spin_state(state: Any) -> np.ndarray:
    if state is None:
        return np.array([1.0, 0.0], dtype=np.complex128)
    if isinstance(state, (str, bytes, dict, set, bool, np.bool_)) or not isinstance(
        state, (list, tuple, np.ndarray)
    ):
        raise TypeError(
            f"Parameter 'initial_state' must be a 2-element complex sequence or None, "
            f"got {type(state).__name__}."
        )
    if isinstance(state, (list, tuple)):
        for item in state:
            if isinstance(item, (bool, np.bool_)) or not isinstance(
                item,
                (int, float, complex, np.integer, np.floating, np.complexfloating),
            ):
                raise TypeError(
                    f"Parameter 'initial_state' elements must be numeric, got {item!r}."
                )
    raw = np.asarray(state)
    if raw.ndim != 1 or raw.size != 2:
        raise ValueError(f"Parameter 'initial_state' must have shape (2,), got {raw.shape}.")
    if raw.dtype == np.bool_ or not (
        np.issubdtype(raw.dtype, np.integer)
        or np.issubdtype(raw.dtype, np.floating)
        or np.issubdtype(raw.dtype, np.complexfloating)
    ):
        raise TypeError(f"Parameter 'initial_state' must have numeric dtype, got {raw.dtype}.")
    vec = raw.astype(np.complex128, copy=True)
    if not (np.all(np.isfinite(vec.real)) and np.all(np.isfinite(vec.imag))):
        raise ValueError("Parameter 'initial_state' must contain only finite entries.")
    norm = float(np.linalg.norm(vec))
    if not math.isclose(norm, 1.0, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError(
            f"Parameter 'initial_state' must be unit-normalized (||psi|| = 1), got {norm:.8f}."
        )
    return vec / norm


def _canonicalize_real_modes(modes: np.ndarray) -> np.ndarray:
    """Fix overall sign of each real eigenfunction deterministically."""
    out = modes.copy()
    for idx in range(out.shape[0]):
        row = out[idx]
        for val in row:
            if abs(val) > 1e-8:
                if val < 0.0:
                    out[idx] = -row
                break
    return out


# ---------------------------------------------------------------------------
# 1. Photoelectric Effect & Double-Slit Interference
# ---------------------------------------------------------------------------


def photoelectric_kinetic_energy_ev(photon_energy_ev: float, work_function_ev: float) -> float:
    """Compute maximum photoelectron kinetic energy K_max = max(0.0, E - phi) in eV.

    Mechanical analogy: Coulomb breakaway friction / yield threshold where excess
    energy above the threshold barrier converts linearly into kinetic energy.
    """
    e_val = _validate_nonnegative_scalar("photon_energy_ev", photon_energy_ev)
    phi_val = _validate_positive_scalar("work_function_ev", work_function_ev)
    return float(max(0.0, e_val - phi_val))


def double_slit_probability_profile(
    y_m: np.ndarray | list[float] | tuple[float, ...],
    slit_sep_m: float,
    wavelength_m: float,
    screen_dist_m: float,
    which_way: bool = False,
) -> np.ndarray:
    """Evaluate far-field double-slit intensity profile P(y) in [0, 1].

    When ``which_way=False`` (coherent superposition), interference yields
    ``cos^2(pi * d * y / (lambda * L))`` with average value 0.5.
    When ``which_way=True`` (path information measured), cross terms vanish and
    the incoherent classical sum gives a flat profile ``0.5`` with identical mean flux.
    """
    y_arr = _validate_real_1d_array("y_m", y_m)
    d_val = _validate_positive_scalar("slit_sep_m", slit_sep_m)
    lam_val = _validate_positive_scalar("wavelength_m", wavelength_m)
    dist_val = _validate_positive_scalar("screen_dist_m", screen_dist_m)
    which_way_flag = _validate_bool("which_way", which_way)

    if y_arr.size == 0:
        return np.array([], dtype=float)
    if which_way_flag:
        return np.full_like(y_arr, 0.5, dtype=float)
    phase = math.pi * d_val * y_arr / (lam_val * dist_val)
    return np.cos(phase) ** 2


# ---------------------------------------------------------------------------
# 2. Sequential Stern-Gerlach & Larmor Precession (with Qiskit cross-checks)
# ---------------------------------------------------------------------------


def _sg_eigenstate(theta_deg: float, branch: int) -> np.ndarray:
    half_theta = 0.5 * math.radians(theta_deg)
    c = math.cos(half_theta)
    s = math.sin(half_theta)
    if branch == 1:
        return np.array([c, s], dtype=np.complex128)
    return np.array([-s, c], dtype=np.complex128)


def simulate_sequential_stern_gerlach(
    stages: list[tuple[float, int]] | tuple[tuple[float, int], ...],
    initial_state: Any = None,
) -> dict[str, Any]:
    """Simulate sequential tilted Stern-Gerlach spin-1/2 analyzers in the XZ plane.

    Args:
        stages: Sequence of ``(axis_theta_deg, keep_branch)`` tuples where
            ``axis_theta_deg`` is measured from +Z toward +X and ``keep_branch``
            is strictly ``+1`` or ``-1``.
        initial_state: Optional 2-element unit statevector; defaults to ``|+Z> = [1, 0]^T``.

    Returns:
        Dictionary containing ``stages``, ``stage_fractions``, ``cumulative_fractions``,
        ``final_fraction``, ``final_state``, ``states``, and ``initial_state``.
    """
    if isinstance(stages, (str, bytes, dict, set, bool, np.bool_)) or not isinstance(
        stages, (list, tuple)
    ):
        raise TypeError(
            f"Parameter 'stages' must be a sequence of (axis_theta_deg, keep_branch) pairs, "
            f"got {type(stages).__name__}."
        )

    validated_stages: list[tuple[float, int]] = []
    for idx, stage in enumerate(stages):
        if isinstance(stage, (str, bytes, dict, set, bool, np.bool_)) or not isinstance(
            stage, (list, tuple)
        ):
            raise TypeError(
                f"Stage {idx} must be a 2-tuple (axis_theta_deg, keep_branch), got {stage!r}."
            )
        if len(stage) != 2:
            raise ValueError(
                f"Stage {idx} must have length 2 (axis_theta_deg, keep_branch), got {len(stage)}."
            )
        theta_deg = _validate_real_scalar(f"stages[{idx}][0]", stage[0])
        branch_raw = stage[1]
        if isinstance(branch_raw, (bool, np.bool_)) or not isinstance(
            branch_raw, (int, np.integer)
        ):
            raise TypeError(
                f"Stage {idx} keep_branch must be integer +1 or -1, got {branch_raw!r}."
            )
        branch = int(branch_raw)
        if branch not in (-1, 1):
            raise ValueError(
                f"Stage {idx} keep_branch must be +1 or -1, got {branch}."
            )
        validated_stages.append((theta_deg, branch))

    psi_init = _validate_spin_state(initial_state)
    psi = psi_init.copy()
    cum_frac = 1.0
    stage_fractions: list[float] = []
    cumulative_fractions: list[float] = []
    states: list[np.ndarray] = [psi_init.copy()]

    for theta_deg, branch in validated_stages:
        proj_state = _sg_eigenstate(theta_deg, branch)
        overlap = complex(np.vdot(proj_state, psi))
        transmitted = float(min(1.0, max(0.0, abs(overlap) ** 2)))
        cum_frac *= transmitted
        stage_fractions.append(transmitted)
        cumulative_fractions.append(cum_frac)
        psi = proj_state.copy()
        states.append(psi.copy())

    return {
        "stages": validated_stages,
        "initial_state": psi_init,
        "stage_fractions": stage_fractions,
        "cumulative_fractions": cumulative_fractions,
        "final_fraction": float(cum_frac),
        "final_state": psi,
        "states": states,
    }


def simulate_larmor_precession(
    times: np.ndarray | list[float] | tuple[float, ...],
    omega0: float,
    hbar: float = 1.0,
) -> dict[str, Any]:
    """Simulate exact unitary Larmor precession U(t) = exp(-i * omega0 * t / 2 * Z) from |+_x>."""
    t_arr = _validate_real_1d_array("times", times)
    omega_val = _validate_real_scalar("omega0", omega0)
    hbar_val = _validate_positive_scalar("hbar", hbar)

    psi0 = np.array([INV_SQRT2, INV_SQRT2], dtype=np.complex128)
    n = t_arr.size

    states = np.empty((n, 2), dtype=np.complex128)
    unitaries = np.empty((n, 2, 2), dtype=np.complex128)
    x_exp = np.empty(n, dtype=float)
    y_exp = np.empty(n, dtype=float)
    z_exp = np.empty(n, dtype=float)
    norm_sq = np.empty(n, dtype=float)

    for idx, ti in enumerate(t_arr):
        u_t = expm(-1j * 0.5 * omega_val * float(ti) * PAULI_Z)
        psi_t = u_t @ psi0
        unitaries[idx] = u_t
        states[idx] = psi_t
        x_exp[idx] = float(np.real(np.vdot(psi_t, PAULI_X @ psi_t)))
        y_exp[idx] = float(np.real(np.vdot(psi_t, PAULI_Y @ psi_t)))
        z_exp[idx] = float(np.real(np.vdot(psi_t, PAULI_Z @ psi_t)))
        norm_sq[idx] = float(np.real(np.vdot(psi_t, psi_t)))

    return {
        "t": t_arr,
        "omega0": omega_val,
        "hbar": hbar_val,
        "states": states,
        "unitaries": unitaries,
        "x_expectation": x_exp,
        "y_expectation": y_exp,
        "z_expectation": z_exp,
        "sx_expectation": 0.5 * hbar_val * x_exp,
        "sy_expectation": 0.5 * hbar_val * y_exp,
        "sz_expectation": 0.5 * hbar_val * z_exp,
        "norm_sq": norm_sq,
    }


def verify_larmor_qiskit_statevector(
    times: np.ndarray | list[float] | tuple[float, ...],
    omega0: float,
    hbar: float = 1.0,
    tol: float = 1e-12,
) -> dict[str, Any]:
    """Cross-check Larmor precession against Qiskit QuantumCircuit (H -> RZ(omega0 * t)) + Statevector."""
    tol_val = _validate_positive_scalar("tol", tol)
    np_res = simulate_larmor_precession(times, omega0, hbar=hbar)
    t_arr = np_res["t"]
    omega_val = np_res["omega0"]
    n = t_arr.size

    op_x = SparsePauliOp("X")
    op_y = SparsePauliOp("Y")
    op_z = SparsePauliOp("Z")

    qk_x = np.empty(n, dtype=float)
    qk_y = np.empty(n, dtype=float)
    qk_z = np.empty(n, dtype=float)
    qk_norm = np.empty(n, dtype=float)

    for idx, ti in enumerate(t_arr):
        qc = QuantumCircuit(1, name="larmor_1q")
        qc.h(0)
        qc.rz(omega_val * float(ti), 0)
        sv = Statevector.from_instruction(qc)
        qk_x[idx] = float(np.real(sv.expectation_value(op_x)))
        qk_y[idx] = float(np.real(sv.expectation_value(op_y)))
        qk_z[idx] = float(np.real(sv.expectation_value(op_z)))
        qk_norm[idx] = float(np.real(np.vdot(sv.data, sv.data)))

    max_x_diff = float(np.max(np.abs(qk_x - np_res["x_expectation"]))) if n else 0.0
    max_y_diff = float(np.max(np.abs(qk_y - np_res["y_expectation"]))) if n else 0.0
    max_z_diff = float(np.max(np.abs(qk_z - np_res["z_expectation"]))) if n else 0.0
    max_diff = max(max_x_diff, max_y_diff, max_z_diff)

    if max_diff >= tol_val:
        raise AssertionError(
            f"Qiskit vs. NumPy Larmor expectation mismatch: {max_diff:.3e} >= {tol_val:.3e}."
        )

    return {
        "t": t_arr,
        "omega0": omega_val,
        "hbar": np_res["hbar"],
        "numpy": np_res,
        "qiskit_x": qk_x,
        "qiskit_y": qk_y,
        "qiskit_z": qk_z,
        "qiskit_norm_sq": qk_norm,
        "max_expectation_diff": max_diff,
    }


def verify_stern_gerlach_qiskit_statevector(
    stages: list[tuple[float, int]] | tuple[tuple[float, int], ...],
    tol: float = 1e-12,
) -> dict[str, Any]:
    """Cross-check sequential Stern-Gerlach fractions using Qiskit Ry basis rotations + Statevector."""
    tol_val = _validate_positive_scalar("tol", tol)
    np_res = simulate_sequential_stern_gerlach(stages)

    # Start in |+Z> = |0>
    sv = Statevector.from_label("0")
    qk_stage_fractions: list[float] = []
    qk_cumulative_fractions: list[float] = []
    cum = 1.0

    for theta_deg, branch in np_res["stages"]:
        theta_rad = math.radians(theta_deg)
        rot_qc = QuantumCircuit(1)
        rot_qc.ry(-theta_rad, 0)
        sv_rot = sv.evolve(rot_qc)
        probs = sv_rot.probabilities()
        p_branch = float(probs[0] if branch == 1 else probs[1])
        cum *= p_branch
        qk_stage_fractions.append(p_branch)
        qk_cumulative_fractions.append(cum)

        prep_qc = QuantumCircuit(1)
        if branch == -1:
            prep_qc.x(0)
        prep_qc.ry(theta_rad, 0)
        sv = Statevector.from_instruction(prep_qc)

    if qk_stage_fractions:
        max_stage_diff = float(
            np.max(np.abs(np.array(qk_stage_fractions) - np.array(np_res["stage_fractions"])))
        )
        max_cum_diff = float(
            np.max(
                np.abs(
                    np.array(qk_cumulative_fractions) - np.array(np_res["cumulative_fractions"])
                )
            )
        )
    else:
        max_stage_diff = 0.0
        max_cum_diff = 0.0

    max_diff = max(max_stage_diff, max_cum_diff)
    if max_diff >= tol_val:
        raise AssertionError(
            f"Qiskit vs. NumPy Stern-Gerlach mismatch: {max_diff:.3e} >= {tol_val:.3e}."
        )

    return {
        "stages": np_res["stages"],
        "numpy": np_res,
        "qiskit_stage_fractions": qk_stage_fractions,
        "qiskit_cumulative_fractions": qk_cumulative_fractions,
        "qiskit_final_fraction": float(cum),
        "max_prob_diff": max_diff,
    }


# ---------------------------------------------------------------------------
# 3. 1D Finite-Difference TISE Solver (Infinite Well, Finite Well, QHO)
# ---------------------------------------------------------------------------


def solve_1d_tise_fd(
    x_min: float,
    x_max: float,
    n_points: int,
    potential_fn_or_array: Callable[[np.ndarray], np.ndarray] | np.ndarray | list[float] | tuple[float, ...],
    n_states: int = 5,
    mass: float = 1.0,
    hbar: float = 1.0,
) -> dict[str, Any]:
    """Solve the 1D Time-Independent Schrodinger Equation via symmetric tridiagonal FD.

    Enforces Dirichlet boundary conditions psi(x_min) = psi(x_max) = 0 on the
    (n_points - 2) interior nodes using ``scipy.linalg.eigh_tridiagonal``.
    Position uncertainty ``dx`` is integrated via trapezoidal quadrature and
    momentum uncertainty ``dp`` is evaluated via Parseval FFT momentum spectrum so
    ``dx * dp >= hbar / 2`` holds without central-difference attenuation artifacts.
    """
    x_min_val = _validate_real_scalar("x_min", x_min)
    x_max_val = _validate_real_scalar("x_max", x_max)
    if x_max_val <= x_min_val:
        raise ValueError(
            f"Domain must satisfy x_max > x_min, got x_min={x_min_val}, x_max={x_max_val}."
        )
    n_pts = _validate_int("n_points", n_points, minimum=5)
    n_st = _validate_int("n_states", n_states, minimum=1)
    if n_st > n_pts - 2:
        raise ValueError(
            f"Requested n_states={n_st} exceeds interior grid points (n_points - 2 = {n_pts - 2})."
        )
    mass_val = _validate_positive_scalar("mass", mass)
    hbar_val = _validate_positive_scalar("hbar", hbar)

    x = np.linspace(x_min_val, x_max_val, n_pts, dtype=float)
    dx_grid = float(x[1] - x[0])

    if callable(potential_fn_or_array):
        v_raw = potential_fn_or_array(x)
        if np.ndim(v_raw) == 0:
            v_scalar = _validate_real_scalar("potential()", v_raw)
            v_full = np.full_like(x, v_scalar, dtype=float)
        else:
            v_full = _validate_real_1d_array("potential(x)", v_raw)
            if v_full.size != n_pts:
                raise ValueError(
                    f"Potential callable must return array of length {n_pts}, got {v_full.size}."
                )
    else:
        v_full = _validate_real_1d_array("potential_fn_or_array", potential_fn_or_array)
        if v_full.size != n_pts:
            raise ValueError(
                f"Potential array must have length n_points={n_pts}, got {v_full.size}."
            )

    v_int = v_full[1:-1]
    t_coeff = (hbar_val**2) / (2.0 * mass_val * (dx_grid**2))
    diag = 2.0 * t_coeff + v_int
    off_diag = np.full(v_int.size - 1, -t_coeff, dtype=float)

    energies, vecs = eigh_tridiagonal(diag, off_diag, select="i", select_range=(0, n_st - 1))

    psi = np.zeros((n_st, n_pts), dtype=float)
    psi[:, 1:-1] = vecs.T
    psi = _canonicalize_real_modes(psi)

    # Normalize via trapezoidal quadrature: int |psi|^2 dx == 1.0
    raw_norms = np.trapezoid(psi**2, x, axis=1)
    psi = psi / np.sqrt(raw_norms)[:, None]
    prob_density = psi**2
    norms = np.trapezoid(prob_density, x, axis=1)

    x_mean = np.trapezoid(x[None, :] * prob_density, x, axis=1)
    dx_unc = np.sqrt(
        np.maximum(0.0, np.trapezoid(((x[None, :] - x_mean[:, None]) ** 2) * prob_density, x, axis=1))
    )

    # Exact spectral momentum moments (Parseval) in units of hbar * k
    k_grid = 2.0 * math.pi * np.fft.fftfreq(n_pts, d=dx_grid)
    psi_hat = np.fft.fft(psi, axis=1)
    spec_power = np.abs(psi_hat) ** 2
    spec_norm = np.sum(spec_power, axis=1)
    p_grid = hbar_val * k_grid
    p_mean = np.sum(p_grid[None, :] * spec_power, axis=1) / spec_norm
    dp_unc = np.sqrt(
        np.maximum(
            0.0,
            np.sum(((p_grid[None, :] - p_mean[:, None]) ** 2) * spec_power, axis=1) / spec_norm,
        )
    )
    uncertainty_product = dx_unc * dp_unc

    return {
        "x": x,
        "V": v_full,
        "dx_grid": dx_grid,
        "energies": energies.astype(float),
        "psi": psi,
        "prob_density": prob_density,
        "norms": norms,
        "x_mean": x_mean,
        "dx": dx_unc,
        "p_mean": p_mean,
        "dp": dp_unc,
        "uncertainty_product": uncertainty_product,
        "mass": mass_val,
        "hbar": hbar_val,
    }


# ---------------------------------------------------------------------------
# 4. Analytical Barrier Transmission & Crank-Nicolson 1D TDSE Tunneling
# ---------------------------------------------------------------------------


def exact_rectangular_barrier_transmission(
    energy: float,
    barrier_height: float,
    barrier_width: float,
    mass: float = 1.0,
    hbar: float = 1.0,
) -> dict[str, Any]:
    """Compute exact 1D rectangular barrier transmission T and reflection R = 1 - T.

    Handles all three physical regimes smoothly:
    - ``E < V0`` (tunneling): ``T = [1 + V0^2 sinh^2(kappa*a) / (4 E (V0 - E))]^-1``
    - ``E == V0`` (threshold limit): ``T = [1 + m * V0 * a^2 / (2 * hbar^2)]^-1``
    - ``E > V0`` (over-barrier): ``T = [1 + V0^2 sin^2(k2*a) / (4 E (E - V0))]^-1``
    """
    e_val = _validate_nonnegative_scalar("energy", energy)
    v0_val = _validate_nonnegative_scalar("barrier_height", barrier_height)
    a_val = _validate_nonnegative_scalar("barrier_width", barrier_width)
    m_val = _validate_positive_scalar("mass", mass)
    hbar_val = _validate_positive_scalar("hbar", hbar)

    if v0_val == 0.0 or a_val == 0.0:
        return {
            "T": 1.0,
            "R": 0.0,
            "regime": "free",
            "kappa": 0.0,
            "kappa_a": 0.0,
            "wkb_T": 1.0,
            "energy": e_val,
            "barrier_height": v0_val,
            "barrier_width": a_val,
        }

    if e_val == 0.0:
        kappa = math.sqrt(2.0 * m_val * v0_val) / hbar_val
        return {
            "T": 0.0,
            "R": 1.0,
            "regime": "zero_energy",
            "kappa": kappa,
            "kappa_a": kappa * a_val,
            "wkb_T": 0.0,
            "energy": e_val,
            "barrier_height": v0_val,
            "barrier_width": a_val,
        }

    rel_diff = abs(e_val - v0_val) / v0_val
    if rel_diff <= 1e-12:
        denom = 1.0 + (m_val * v0_val * (a_val**2)) / (2.0 * (hbar_val**2))
        t_val = 1.0 / denom
        return {
            "T": float(t_val),
            "R": float(1.0 - t_val),
            "regime": "threshold",
            "kappa": 0.0,
            "kappa_a": 0.0,
            "wkb_T": None,
            "energy": e_val,
            "barrier_height": v0_val,
            "barrier_width": a_val,
        }

    if e_val < v0_val:
        kappa = math.sqrt(2.0 * m_val * (v0_val - e_val)) / hbar_val
        ka = kappa * a_val
        pref = (v0_val**2) / (4.0 * e_val * (v0_val - e_val))
        wkb_pref = 16.0 * e_val * (v0_val - e_val) / (v0_val**2)
        wkb_t = wkb_pref * math.exp(-2.0 * ka) if ka < 350.0 else 0.0
        if ka > 300.0:
            t_val = wkb_t
        else:
            denom = 1.0 + pref * (math.sinh(ka) ** 2)
            t_val = 1.0 / denom
        return {
            "T": float(t_val),
            "R": float(1.0 - t_val),
            "regime": "tunneling",
            "kappa": kappa,
            "kappa_a": ka,
            "wkb_T": float(wkb_t),
            "energy": e_val,
            "barrier_height": v0_val,
            "barrier_width": a_val,
        }

    # Over-barrier (E > V0)
    k2 = math.sqrt(2.0 * m_val * (e_val - v0_val)) / hbar_val
    pref = (v0_val**2) / (4.0 * e_val * (e_val - v0_val))
    denom = 1.0 + pref * (math.sin(k2 * a_val) ** 2)
    t_val = 1.0 / denom
    return {
        "T": float(t_val),
        "R": float(1.0 - t_val),
        "regime": "over_barrier",
        "kappa": 0.0,
        "kappa_a": 0.0,
        "k2_a": k2 * a_val,
        "wkb_T": None,
        "energy": e_val,
        "barrier_height": v0_val,
        "barrier_width": a_val,
    }


def _partition_barrier_probabilities(
    x: np.ndarray,
    prob_density: np.ndarray,
    barrier_left: float,
    barrier_right: float,
) -> tuple[float, float, float]:
    """Partition int |psi|^2 dx exactly into (reflection, inside, transmission) summing to 1."""
    cum = cumulative_trapezoid(prob_density, x, initial=0.0)
    total = float(cum[-1])
    f_left = float(np.interp(barrier_left, x, cum))
    f_right = float(np.interp(barrier_right, x, cum))
    reflection = f_left
    inside = max(0.0, f_right - f_left)
    transmission = max(0.0, total - f_right)
    return reflection, inside, transmission


def simulate_tdse_tunneling_crank_nicolson(
    x_min: float = -35.0,
    x_max: float = 35.0,
    n_points: int = 1401,
    dt: float = 0.01,
    n_steps: int = 700,
    x0: float = -10.0,
    sigma0: float = 2.0,
    k0: float = 3.0,
    barrier_center: float = 0.0,
    barrier_width: float = 1.0,
    barrier_height: float = 5.5,
    mass: float = 1.0,
    hbar: float = 1.0,
    snapshot_steps: list[int] | tuple[int, ...] | None = None,
) -> dict[str, Any]:
    """Propagate a 1D Gaussian wavepacket into a rectangular barrier via unitary Crank-Nicolson.

    Solves (I + i dt / (2 hbar) H) psi^{n+1} = (I - i dt / (2 hbar) H) psi^n
    using pre-factored sparse LU on the tridiagonal Hamiltonian H. Unitarity preserves
    trapezoid(|psi|^2, x) == 1.0 to < 1e-12 at every step and R + I + T == 1.0.
    """
    x_min_val = _validate_real_scalar("x_min", x_min)
    x_max_val = _validate_real_scalar("x_max", x_max)
    if x_max_val <= x_min_val:
        raise ValueError(f"Must satisfy x_max > x_min, got {x_min_val}, {x_max_val}.")
    n_pts = _validate_int("n_points", n_points, minimum=11)
    dt_val = _validate_positive_scalar("dt", dt)
    steps_val = _validate_int("n_steps", n_steps, minimum=0)
    x0_val = _validate_real_scalar("x0", x0)
    if not (x_min_val < x0_val < x_max_val):
        raise ValueError(f"Initial center x0={x0_val} must lie strictly inside ({x_min_val}, {x_max_val}).")
    sigma0_val = _validate_positive_scalar("sigma0", sigma0)
    k0_val = _validate_real_scalar("k0", k0)
    b_center = _validate_real_scalar("barrier_center", barrier_center)
    b_width = _validate_nonnegative_scalar("barrier_width", barrier_width)
    b_height = _validate_nonnegative_scalar("barrier_height", barrier_height)
    mass_val = _validate_positive_scalar("mass", mass)
    hbar_val = _validate_positive_scalar("hbar", hbar)

    b_left = b_center - 0.5 * b_width
    b_right = b_center + 0.5 * b_width

    x = np.linspace(x_min_val, x_max_val, n_pts, dtype=float)
    dx = float(x[1] - x[0])
    if b_width == 0.0 or b_height == 0.0:
        v_pot = np.zeros_like(x, dtype=float)
    else:
        v_pot = np.where((x >= b_left) & (x <= b_right), b_height, 0.0).astype(float)

    # Interior tridiagonal Hamiltonian (Dirichlet endpoints psi[0] = psi[-1] = 0)
    xi = x[1:-1]
    vi = v_pot[1:-1]
    m_int = xi.size
    t_coeff = (hbar_val**2) / (2.0 * mass_val * (dx**2))
    diag_h = 2.0 * t_coeff + vi
    off_h = np.full(m_int - 1, -t_coeff, dtype=float)
    h_mat = diags([off_h, diag_h, off_h], [-1, 0, 1], format="csc")
    ident = diags([np.ones(m_int, dtype=float)], [0], format="csc")

    factor = 0.5j * dt_val / hbar_val
    a_mat = (ident + factor * h_mat).tocsc()
    b_mat = (ident - factor * h_mat).tocsc()
    lu = splu(a_mat)

    # Initial Gaussian wavepacket
    psi = np.zeros(n_pts, dtype=np.complex128)
    env = np.exp(-((xi - x0_val) ** 2) / (4.0 * (sigma0_val**2)))
    psi[1:-1] = env * np.exp(1j * k0_val * (xi - x0_val))
    init_norm = float(np.trapezoid(np.abs(psi) ** 2, x))
    if not math.isfinite(init_norm) or init_norm <= 0.0:
        raise ValueError(
            "Initial wavepacket norm underflowed to zero; increase sigma0 or move x0 away from boundary."
        )
    psi /= math.sqrt(init_norm)
    psi_initial = psi.copy()

    # Determine snapshot steps
    if snapshot_steps is None:
        v_group = abs(hbar_val * k0_val / mass_val)
        if v_group > 1e-12 and steps_val > 0:
            t_hit = abs(b_center - x0_val) / v_group
            hit_step = int(min(steps_val, max(1, round(t_hit / dt_val))))
        else:
            hit_step = steps_val // 2
        snap_set = {0, hit_step, steps_val}
    else:
        if isinstance(snapshot_steps, (str, bytes, dict, set, bool, np.bool_)) or not isinstance(
            snapshot_steps, (list, tuple)
        ):
            raise TypeError(
                f"Parameter 'snapshot_steps' must be a list/tuple of ints or None, "
                f"got {type(snapshot_steps).__name__}."
            )
        snap_set = set()
        for idx, s in enumerate(snapshot_steps):
            s_val = _validate_int(f"snapshot_steps[{idx}]", s, minimum=0)
            if s_val > steps_val:
                raise ValueError(
                    f"Snapshot step {s_val} exceeds n_steps={steps_val}."
                )
            snap_set.add(s_val)

    times = np.arange(steps_val + 1, dtype=float) * dt_val
    norms = np.empty(steps_val + 1, dtype=float)
    r_hist = np.empty(steps_val + 1, dtype=float)
    i_hist = np.empty(steps_val + 1, dtype=float)
    t_hist = np.empty(steps_val + 1, dtype=float)

    prob_0 = np.abs(psi) ** 2
    norms[0] = float(np.trapezoid(prob_0, x))
    r_hist[0], i_hist[0], t_hist[0] = _partition_barrier_probabilities(x, prob_0, b_left, b_right)

    snapshots: dict[int, dict[str, Any]] = {}
    if 0 in snap_set:
        snapshots[0] = {"t": 0.0, "psi": psi.copy(), "prob": prob_0.copy()}

    psi_i = psi[1:-1].copy()
    for step in range(1, steps_val + 1):
        psi_i = lu.solve(b_mat @ psi_i)
        psi[1:-1] = psi_i
        prob = np.abs(psi) ** 2
        norms[step] = float(np.trapezoid(prob, x))
        r_hist[step], i_hist[step], t_hist[step] = _partition_barrier_probabilities(
            x, prob, b_left, b_right
        )
        if step in snap_set:
            snapshots[step] = {
                "t": float(step * dt_val),
                "psi": psi.copy(),
                "prob": prob.copy(),
            }

    max_norm_drift = float(np.max(np.abs(norms - 1.0)))
    if max_norm_drift >= 1e-10:
        raise RuntimeError(
            f"Crank-Nicolson norm conservation drift {max_norm_drift:.3e} exceeded 1e-10."
        )

    mean_energy = (hbar_val**2) * (k0_val**2) / (2.0 * mass_val) + (hbar_val**2) / (
        8.0 * mass_val * (sigma0_val**2)
    )

    return {
        "x": x,
        "V": v_pot,
        "dx": dx,
        "dt": dt_val,
        "n_steps": steps_val,
        "times": times,
        "norms": norms,
        "max_norm_drift": max_norm_drift,
        "psi_initial": psi_initial,
        "psi_final": psi.copy(),
        "prob_initial": prob_0,
        "prob_final": np.abs(psi) ** 2,
        "reflection_prob": float(r_hist[-1]),
        "inside_prob": float(i_hist[-1]),
        "transmission_prob": float(t_hist[-1]),
        "reflection_history": r_hist,
        "inside_history": i_hist,
        "transmission_history": t_hist,
        "snapshots": snapshots,
        "mean_energy": float(mean_energy),
        "barrier_center": b_center,
        "barrier_left": b_left,
        "barrier_right": b_right,
        "barrier_width": b_width,
        "barrier_height": b_height,
        "mass": mass_val,
        "hbar": hbar_val,
    }


# ---------------------------------------------------------------------------
# 5. Superconducting Transmon Cosine-Well Anharmonic Oscillator
# ---------------------------------------------------------------------------


def transmon_cosine_well_levels(
    e_j: float,
    e_c: float,
    n_levels: int = 4,
    n_phi_points: int = 401,
) -> dict[str, Any]:
    """Solve the transmon Hamiltonian H = 4 E_C n^2 - E_J cos(phi) in the charge basis.

    Uses exact symmetric tridiagonal diagonalization ``eigh_tridiagonal`` over
    charge states ``n in [-N_cut, +N_cut]`` (zero offset charge n_g = 0), showing
    negative anharmonicity ``omega_12 < omega_01`` (``alpha ~ -E_C``) vs. the
    equal spacing ``sqrt(8 E_J E_C)`` of a linear QHO.
    """
    ej_val = _validate_positive_scalar("e_j", e_j)
    ec_val = _validate_positive_scalar("e_c", e_c)
    levels_val = _validate_int("n_levels", n_levels, minimum=3)
    phi_pts = _validate_int("n_phi_points", n_phi_points, minimum=51)

    ratio = ej_val / ec_val
    n_cut = max(45, int(6.0 * (ratio**0.25) + 8.0 * levels_val))
    n_cut = min(n_cut, 600)
    if 2 * n_cut + 1 < levels_val:
        n_cut = levels_val + 10

    n_vals = np.arange(-n_cut, n_cut + 1, dtype=float)
    diag = 4.0 * ec_val * (n_vals**2)
    off_diag = np.full(n_vals.size - 1, -0.5 * ej_val, dtype=float)

    energies, evecs = eigh_tridiagonal(
        diag, off_diag, select="i", select_range=(0, levels_val - 1)
    )

    harmonic_spacing = math.sqrt(8.0 * ej_val * ec_val)
    harmonic_energies = -ej_val + harmonic_spacing * (np.arange(levels_val, dtype=float) + 0.5)
    spacings = np.diff(energies)
    omega_01 = float(spacings[0])
    omega_12 = float(spacings[1])
    anharmonicity = omega_12 - omega_01

    # Reconstruct phase-space wavefunctions psi_m(phi) on [-pi, pi]
    phi = np.linspace(-math.pi, math.pi, phi_pts, dtype=float)
    basis = np.exp(1j * np.outer(n_vals, phi)) / math.sqrt(2.0 * math.pi)
    psi_complex = evecs.T @ basis
    # Remove trivial global phase at phi = 0 (center index) so real modes are clean
    center_idx = phi_pts // 2
    psi_phi = np.empty((levels_val, phi_pts), dtype=float)
    for m in range(levels_val):
        max_idx = int(np.argmax(np.abs(psi_complex[m])))
        phase_ref = np.angle(psi_complex[m, max_idx])
        real_mode = np.real(psi_complex[m] * np.exp(-1j * phase_ref))
        # Ensure positive center-slope or positive peak parity convention
        if abs(real_mode[center_idx]) > 1e-6 and real_mode[center_idx] < 0.0:
            real_mode = -real_mode
        norm = math.sqrt(float(np.trapezoid(real_mode**2, phi)))
        psi_phi[m] = real_mode / norm

    psi_phi = _canonicalize_real_modes(psi_phi)
    cosine_potential = -ej_val * np.cos(phi)
    harmonic_potential = -ej_val + 0.5 * ej_val * (phi**2)

    return {
        "e_j": ej_val,
        "e_c": ec_val,
        "ej_ec_ratio": ratio,
        "n_cut": n_cut,
        "energies": energies.astype(float),
        "harmonic_energies": harmonic_energies.astype(float),
        "spacings": spacings.astype(float),
        "harmonic_spacing": float(harmonic_spacing),
        "omega_01": omega_01,
        "omega_12": omega_12,
        "anharmonicity": float(anharmonicity),
        "phi": phi,
        "cosine_potential": cosine_potential,
        "harmonic_potential": harmonic_potential,
        "psi_phi": psi_phi,
    }


# ---------------------------------------------------------------------------
# 6. Headless Publication-Grade Plot Generators (6 PNGs in web/assets/)
# ---------------------------------------------------------------------------


def plot_lesson_qm_01_double_slit_photoelectric(
    save_path: str | Path | None = None,
    dpi: int = 180,
):
    """Figure 1: Photoelectric threshold (phi = 2.0 eV) & Double-Slit coherence vs which-way."""
    plt = _get_pyplot()
    out_path = _validate_save_path(save_path)
    dpi_val = _validate_int("dpi", dpi, minimum=50)

    phi_ev = 2.0
    energies_ev = np.linspace(0.0, 5.0, 400)
    k_max = np.array([photoelectric_kinetic_energy_ev(float(e), phi_ev) for e in energies_ev])

    y_mm = np.linspace(-6.0, 6.0, 600)
    y_m = y_mm * 1e-3
    slit_sep_m = 0.25e-3
    wavelength_m = 500e-9
    screen_dist_m = 1.0
    p_coherent = double_slit_probability_profile(
        y_m, slit_sep_m, wavelength_m, screen_dist_m, which_way=False
    )
    p_which_way = double_slit_probability_profile(
        y_m, slit_sep_m, wavelength_m, screen_dist_m, which_way=True
    )

    fig, (ax_l, ax_r) = plt.subplots(1, 2, figsize=(12.2, 4.8), constrained_layout=True)

    # Left panel: Photoelectric K_max(E)
    ax_l.plot(
        energies_ev,
        k_max,
        lw=2.5,
        color="#0f4c81",
        label=r"$K_{\max} = \max(0,\, h\nu - \phi)$ ($\phi = 2.0\text{ eV}$)",
        zorder=3,
    )
    ax_l.axvline(phi_ev, color="#dc2626", ls="--", lw=1.5, label=r"Cutoff $h\nu_0 = \phi = 2.0\text{ eV}$")
    ax_l.scatter([phi_ev], [0.0], s=65, color="#dc2626", zorder=4)
    ax_l.axvspan(0.0, phi_ev, color="#fee2e2", alpha=0.45, label="Sub-threshold (0 e- emitted)")
    ax_l.annotate(
        "Slope = 1 (independent\nof beam intensity)",
        xy=(3.7, 1.7),
        xytext=(2.45, 2.55),
        fontsize=8.8,
        color="#0f4c81",
        bbox={"boxstyle": "round,pad=0.28", "facecolor": "#f0f7ff", "edgecolor": "#0f4c81", "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": "#0f4c81", "lw": 1.2},
    )
    ax_l.set_xlim(0.0, 5.0)
    ax_l.set_ylim(-0.18, 3.3)
    ax_l.set_xlabel(r"Photon Energy $h\nu$ (eV)")
    ax_l.set_ylabel(r"Max Electron Kinetic Energy $K_{\max}$ (eV)")
    ax_l.set_title("Photoelectric Threshold: Energy Quantization", fontsize=11.4, pad=8)
    ax_l.legend(loc="upper left", fontsize=8.4, frameon=True, framealpha=0.94)
    ax_l.grid(True, alpha=0.28)

    # Right panel: Double-slit coherent vs which-way
    ax_r.plot(
        y_mm,
        p_coherent,
        lw=2.2,
        color="#059669",
        label=r"Coherent superposition: $\cos^2(\pi d y / \lambda D)$",
        zorder=3,
    )
    ax_r.plot(
        y_mm,
        p_which_way,
        "--",
        lw=2.2,
        color="#d97706",
        label=r"Which-way detector (which_way=True): flat sum $0.5$",
        zorder=4,
    )
    ax_r.fill_between(y_mm, 0.0, p_coherent, color="#10b981", alpha=0.14)
    ax_r.annotate(
        "Destructive nodes\n(cross-term = $-0.5$)",
        xy=(1.0, 0.0),
        xytext=(2.3, 0.14),
        fontsize=8.5,
        color="#047857",
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "#ecfdf5", "edgecolor": "#059669", "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": "#059669", "lw": 1.2},
    )
    ax_r.set_xlim(-6.0, 6.0)
    ax_r.set_ylim(-0.05, 1.22)
    ax_r.set_xlabel("Screen Position $y$ (mm)")
    ax_r.set_ylabel("Normalized Detection Probability")
    ax_r.set_title("Double-Slit Interference vs. Which-Way Collapse", fontsize=11.4, pad=8)
    ax_r.legend(loc="upper right", fontsize=8.3, frameon=True, framealpha=0.94)
    ax_r.grid(True, alpha=0.28)

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=dpi_val)

    return fig


def plot_lesson_qm_02_stern_gerlach_larmor(
    save_path: str | Path | None = None,
    dpi: int = 180,
):
    """Figure 2: Sequential Stern-Gerlach projection & Larmor spin precession."""
    plt = _get_pyplot()
    out_path = _validate_save_path(save_path)
    dpi_val = _validate_int("dpi", dpi, minimum=50)

    # Sequential SG: +Z -> +X -> -Z
    sg_seq = simulate_sequential_stern_gerlach([(0.0, 1), (90.0, 1), (0.0, -1)])
    thetas_deg = np.linspace(0.0, 180.0, 181)
    p_plus_curve = np.array(
        [simulate_sequential_stern_gerlach([(float(th), 1)])["final_fraction"] for th in thetas_deg]
    )
    p_minus_curve = 1.0 - p_plus_curve

    # Larmor precession
    omega0 = 2.0 * math.pi
    t_dense = np.linspace(0.0, 1.5, 240)
    larmor_np = simulate_larmor_precession(t_dense, omega0)
    t_qk = np.linspace(0.0, 1.5, 16)
    larmor_qk = verify_larmor_qiskit_statevector(t_qk, omega0)

    fig, (ax_l, ax_r) = plt.subplots(1, 2, figsize=(12.4, 4.9), constrained_layout=True)

    # Left panel: Sequential SG bars + inset Malus/Bloch cos^2(theta/2)
    stage_labels = ["Stage 1\n(+Z prep)", "Stage 2\n(+X filter)", "Stage 3\n(-Z filter)"]
    cum_pct = [100.0 * v for v in sg_seq["cumulative_fractions"]]
    x_idx = np.arange(3)
    bars = ax_l.bar(
        x_idx,
        cum_pct,
        width=0.52,
        color=["#0f4c81", "#059669", "#d97706"],
        edgecolor="#1e293b",
        linewidth=1.0,
        zorder=3,
    )
    for bar, pct in zip(bars, cum_pct):
        ax_l.text(
            bar.get_x() + bar.get_width() * 0.5,
            pct + 2.5,
            f"{pct:.0f}%",
            ha="center",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
        )
    ax_l.set_xticks(x_idx)
    ax_l.set_xticklabels(stage_labels, fontsize=9.0)
    ax_l.set_ylim(0.0, 122.0)
    ax_l.set_ylabel("Cumulative Surviving Beam (%)")
    ax_l.set_title(r"Sequential Stern-Gerlach ($+Z \to +X \to -Z$)", fontsize=11.4, pad=8)
    ax_l.grid(True, axis="y", alpha=0.28)

    # Inset: Tilted analyzer cos^2(theta/2) highlighting 60 deg -> 75% (+) / 25% (-)
    ax_in = ax_l.inset_axes([0.41, 0.48, 0.56, 0.47])
    ax_in.plot(thetas_deg, 100.0 * p_plus_curve, lw=2.0, color="#1d4ed8", label=r"$P(+)=\cos^2(\theta/2)$")
    ax_in.plot(thetas_deg, 100.0 * p_minus_curve, "--", lw=1.8, color="#dc2626", label=r"$P(-)=\sin^2(\theta/2)$")
    ax_in.scatter([60.0, 60.0], [75.0, 25.0], s=42, color=["#1d4ed8", "#dc2626"], zorder=5)
    ax_in.annotate(
        r"$60^\circ: 75\% / 25\%$",
        xy=(60.0, 75.0),
        xytext=(78.0, 82.0),
        fontsize=7.8,
        color="#1e293b",
        arrowprops={"arrowstyle": "->", "color": "#475569", "lw": 1.0},
    )
    ax_in.set_xlim(0.0, 180.0)
    ax_in.set_ylim(-5.0, 112.0)
    ax_in.set_xticks([0, 60, 90, 180])
    ax_in.set_xlabel(r"Tilt $\theta$ (deg)", fontsize=7.8)
    ax_in.set_ylabel("Prob (%)", fontsize=7.8)
    ax_in.set_title(r"Tilted SG from $\vert +Z\rangle$", fontsize=8.4, pad=3)
    ax_in.tick_params(labelsize=7.5)
    ax_in.legend(loc="center right", fontsize=7.0, frameon=True, framealpha=0.92)
    ax_in.grid(True, alpha=0.25)

    # Right panel: Larmor spin precession
    ax_r.plot(t_dense, larmor_np["x_expectation"], lw=2.3, color="#0f4c81", label=r"$\langle X(t)\rangle = \cos(\omega_0 t)$")
    ax_r.plot(t_dense, larmor_np["y_expectation"], lw=2.3, color="#059669", label=r"$\langle Y(t)\rangle = \sin(\omega_0 t)$")
    ax_r.plot(t_dense, larmor_np["z_expectation"], ":", lw=1.8, color="#64748b", label=r"$\langle Z(t)\rangle = 0$")
    ax_r.scatter(t_qk, larmor_qk["qiskit_x"], s=28, color="#0f4c81", marker="o", zorder=5, label="Qiskit Statevector")
    ax_r.scatter(t_qk, larmor_qk["qiskit_y"], s=28, color="#059669", marker="s", zorder=5)
    ax_r.set_xlim(0.0, 1.5)
    ax_r.set_ylim(-1.18, 1.38)
    ax_r.set_xlabel(r"Time $t$ (cycles of $2\pi / \omega_0$)")
    ax_r.set_ylabel(r"Normalized Spin Expectation $\langle \sigma_i \rangle$")
    ax_r.set_title(r"Larmor Precession $U(t) = e^{-i \omega_0 t Z / 2}\vert +x\rangle$", fontsize=11.4, pad=8)
    ax_r.legend(loc="upper right", ncol=2, fontsize=8.0, frameon=True, framealpha=0.94)
    ax_r.grid(True, alpha=0.28)

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=dpi_val)

    return fig


def plot_lesson_qm_03_wells_and_modes(
    save_path: str | Path | None = None,
    dpi: int = 180,
):
    """Figure 3: Infinite well (1:4:9 ladder & 81.8% center) vs Finite well evanescent tails."""
    plt = _get_pyplot()
    out_path = _validate_save_path(save_path)
    dpi_val = _validate_int("dpi", dpi, minimum=50)

    # Infinite well on [0, L=1.0]
    length = 1.0
    inf_res = solve_1d_tise_fd(
        0.0, length, 401, lambda x: np.zeros_like(x), n_states=3, mass=1.0, hbar=1.0
    )
    x_inf = inf_res["x"]
    e1_inf = float(inf_res["energies"][0])
    e_ratios = inf_res["energies"] / e1_inf
    center_mask = (x_inf >= 0.25 * length) & (x_inf <= 0.75 * length)
    p_center = float(np.trapezoid(inf_res["prob_density"][0, center_mask], x_inf[center_mask]))

    # Finite well of width 2a = 1.0 (a = 0.5) inside [-3.0, 3.0], V0 = 40.0
    a_half = 0.5
    v0 = 40.0
    fin_res = solve_1d_tise_fd(
        -3.0,
        3.0,
        601,
        lambda x: np.where(np.abs(x) <= a_half, 0.0, v0),
        n_states=3,
        mass=1.0,
        hbar=1.0,
    )
    x_fin = fin_res["x"]
    wall_mask = np.abs(x_fin) > a_half
    p_wall_n1 = float(np.trapezoid(fin_res["prob_density"][0, wall_mask], x_fin[wall_mask]))

    fig, (ax_l, ax_r) = plt.subplots(1, 2, figsize=(12.4, 5.0), constrained_layout=True)

    # Left panel: Infinite well n=1,2,3 shifted by E_n / E_1
    colors = ["#0f4c81", "#059669", "#d97706"]
    ax_l.axvline(0.0, color="#1e293b", lw=2.5)
    ax_l.axvline(length, color="#1e293b", lw=2.5)
    for idx in range(3):
        lvl = float(e_ratios[idx])
        psi_scaled = lvl + 0.52 * inf_res["psi"][idx]
        ax_l.axhline(lvl, color=colors[idx], ls=":", lw=1.1, alpha=0.8)
        ax_l.plot(
            x_inf,
            psi_scaled,
            lw=2.1,
            color=colors[idx],
            label=rf"$n={idx + 1}$: $E_{idx + 1}/E_1 = {lvl:.2f}$",
        )
    # Highlight center-half probability on n=1
    psi1_plot = e_ratios[0] + 0.52 * inf_res["psi"][0]
    ax_l.fill_between(
        x_inf[center_mask],
        e_ratios[0],
        psi1_plot[center_mask],
        color="#3b82f6",
        alpha=0.24,
        label=rf"$P(0.25L..0.75L) = {100.0 * p_center:.1f}\%$",
    )
    ax_l.set_xlim(-0.08, 1.08)
    ax_l.set_ylim(-0.2, 12.4)
    ax_l.set_xlabel("Position $x / L$")
    ax_l.set_ylabel(r"Normalized Energy $E_n / E_1$ (+ scaled $\psi_n$)")
    ax_l.set_title(r"Infinite Well ($1:4:9$ Ladder & Center $81.8\%$)", fontsize=11.3, pad=8)
    ax_l.legend(loc="upper right", fontsize=8.1, frameon=True, framealpha=0.94)
    ax_l.grid(True, alpha=0.28)

    # Right panel: Finite well bound states with evanescent tails
    ax_r.plot(x_fin, fin_res["V"], color="#1e293b", lw=2.0, label=r"Potential $V(x)$ ($V_0 = 40$)")
    ax_r.axvspan(-3.0, -a_half, color="#fef3c7", alpha=0.45, label="Classically forbidden walls")
    ax_r.axvspan(a_half, 3.0, color="#fef3c7", alpha=0.45)

    for idx in range(3):
        en = float(fin_res["energies"][idx])
        if en < v0:
            psi_s = en + 3.8 * fin_res["psi"][idx]
            ax_r.axhline(en, color=colors[idx], ls=":", lw=1.0, alpha=0.75)
            ax_r.plot(
                x_fin,
                psi_s,
                lw=2.1,
                color=colors[idx],
                label=rf"Bound $n={idx + 1}$: $E={en:.2f}$",
            )
            if idx == 0:
                ax_r.fill_between(
                    x_fin[x_fin > a_half],
                    en,
                    psi_s[x_fin > a_half],
                    color="#dc2626",
                    alpha=0.32,
                )
                ax_r.fill_between(
                    x_fin[x_fin < -a_half],
                    en,
                    psi_s[x_fin < -a_half],
                    color="#dc2626",
                    alpha=0.32,
                    label=rf"$n=1$ wall penetration $P(|x|>a)={100.0 * p_wall_n1:.2f}\%$",
                )

    ax_r.annotate(
        f"$E_1^{{\\mathrm{{finite}}}} = {fin_res['energies'][0]:.2f}$\n$< E_1^{{\\mathrm{{inf}}}} = {e1_inf:.2f}$\n(softer BC $\\to e^{{-\\kappa |x|}}$)",
        xy=(0.72, float(fin_res["energies"][0])),
        xytext=(1.05, 16.0),
        fontsize=8.3,
        color="#991b1b",
        bbox={"boxstyle": "round,pad=0.28", "facecolor": "#fef2f2", "edgecolor": "#dc2626", "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": "#dc2626", "lw": 1.2},
    )
    ax_r.set_xlim(-1.8, 1.8)
    ax_r.set_ylim(-2.0, 48.0)
    ax_r.set_xlabel("Position $x$ ($a = 0.5$)")
    ax_r.set_ylabel(r"Energy $E$ (+ scaled $\psi_n$)")
    ax_r.set_title("Finite Well: Bound States & Evanescent Wall Tails", fontsize=11.3, pad=8)
    ax_r.legend(loc="upper center", ncol=2, fontsize=7.6, frameon=True, framealpha=0.94)
    ax_r.grid(True, alpha=0.28)

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=dpi_val)

    return fig


def plot_lesson_qm_04_tunneling_qho_transmon(
    save_path: str | Path | None = None,
    dpi: int = 180,
):
    """Figure 4: Rectangular barrier tunneling T vs kappa*a & QHO vs Transmon anharmonicity."""
    plt = _get_pyplot()
    out_path = _validate_save_path(save_path)
    dpi_val = _validate_int("dpi", dpi, minimum=50)

    # Left: V0 = 2E -> kappa = 1.0 when E=0.5, V0=1.0, m=1, hbar=1 -> a = kappa*a
    ka_grid = np.linspace(0.05, 5.0, 250)
    e_ref = 0.5
    v0_ref = 1.0
    t_exact = np.array(
        [exact_rectangular_barrier_transmission(e_ref, v0_ref, float(a))["T"] for a in ka_grid]
    )
    t_wkb_exp = np.exp(-2.0 * ka_grid)
    t_2 = exact_rectangular_barrier_transmission(e_ref, v0_ref, 2.0)["T"]
    t_4 = exact_rectangular_barrier_transmission(e_ref, v0_ref, 4.0)["T"]

    # Right: Transmon cosine well vs harmonic QHO approximation (E_J=15, E_C=0.3)
    tr = transmon_cosine_well_levels(e_j=15.0, e_c=0.3, n_levels=4)
    phi = tr["phi"]

    fig, (ax_l, ax_r) = plt.subplots(1, 2, figsize=(12.4, 5.0), constrained_layout=True)

    # Left panel: Log-scale transmission T vs kappa * a
    ax_l.semilogy(ka_grid, t_exact, lw=2.4, color="#0f4c81", label=r"Exact $T = \mathrm{sech}^2(\kappa a)$ ($V_0 = 2E$)")
    ax_l.semilogy(ka_grid, t_wkb_exp, "--", lw=1.9, color="#d97706", label=r"Thick WKB decay $e^{-2\kappa a}$")
    ax_l.scatter([2.0, 4.0], [t_2, t_4], s=60, color="#dc2626", zorder=5)
    ax_l.annotate(
        rf"$\kappa a = 2.0 \to T = {100.0 * t_2:.2f}\%$",
        xy=(2.0, t_2),
        xytext=(2.35, t_2 * 2.4),
        fontsize=8.6,
        color="#991b1b",
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "#fef2f2", "edgecolor": "#dc2626", "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": "#dc2626", "lw": 1.2},
    )
    ax_l.annotate(
        rf"$\kappa a = 4.0 \to T = {100.0 * t_4:.3f}\%$",
        xy=(4.0, t_4),
        xytext=(2.5, t_4 * 0.45),
        fontsize=8.6,
        color="#991b1b",
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "#fef2f2", "edgecolor": "#dc2626", "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": "#dc2626", "lw": 1.2},
    )
    ax_l.set_xlim(0.0, 5.0)
    ax_l.set_ylim(2e-5, 1.8)
    ax_l.set_xlabel(r"Dimensionless Barrier Opacity $\kappa a$")
    ax_l.set_ylabel("Transmission Probability $T$ (log scale)")
    ax_l.set_title(r"Rectangular Barrier Tunneling ($V_0 = 2E$)", fontsize=11.4, pad=8)
    ax_l.legend(loc="upper right", fontsize=8.3, frameon=True, framealpha=0.94)
    ax_l.grid(True, which="both", alpha=0.26)

    # Right panel: QHO parabolic well vs Transmon cosine well
    ax_r.plot(phi, tr["harmonic_potential"], "--", lw=1.8, color="#64748b", label=r"Harmonic $\frac{1}{2} E_J \phi^2 - E_J$")
    ax_r.plot(phi, tr["cosine_potential"], lw=2.4, color="#0f4c81", label=r"Transmon $-E_J \cos\phi$")

    for m in range(3):
        e_h = float(tr["harmonic_energies"][m])
        e_t = float(tr["energies"][m])
        ax_r.hlines(e_h, -1.55, 1.55, colors="#94a3b8", linestyles="--", lw=1.3)
        ax_r.hlines(e_t, -1.35, 1.35, colors="#059669", linestyles="-", lw=2.2)
        ax_r.text(1.42, e_t, rf"$|{m}\rangle$", va="center", fontsize=8.8, color="#047857", fontweight="bold")

    # Double arrows showing omega_01 != omega_12
    e0, e1, e2 = tr["energies"][:3]
    ax_r.annotate(
        "",
        xy=(-0.45, e1),
        xytext=(-0.45, e0),
        arrowprops={"arrowstyle": "<->", "color": "#1d4ed8", "lw": 1.6},
    )
    ax_r.text(-0.37, 0.5 * (e0 + e1), rf"$\omega_{{01}}={tr['omega_01']:.2f}$", ha="left", va="center", fontsize=8.3, color="#1d4ed8")

    ax_r.annotate(
        "",
        xy=(0.25, e2),
        xytext=(0.25, e1),
        arrowprops={"arrowstyle": "<->", "color": "#dc2626", "lw": 1.6},
    )
    ax_r.text(
        0.33,
        0.5 * (e1 + e2),
        rf"$\omega_{{12}}={tr['omega_12']:.2f}$" + "\n" + rf"($\alpha={tr['anharmonicity']:.2f}$)",
        ha="left",
        va="center",
        fontsize=8.1,
        color="#dc2626",
    )

    ax_r.set_xlim(-2.6, 2.6)
    ax_r.set_ylim(-16.5, 12.0)
    ax_r.set_xlabel(r"Superconducting Phase $\phi$ (rad)")
    ax_r.set_ylabel("Energy / Frequency (GHz)")
    ax_r.set_title(rf"QHO Equal Spacing vs. Transmon ($E_J/E_C={tr['ej_ec_ratio']:.0f}$)", fontsize=11.3, pad=8)
    ax_r.legend(loc="lower right", fontsize=8.0, frameon=True, framealpha=0.94)
    ax_r.grid(True, alpha=0.28)

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=dpi_val)

    return fig


def plot_project_01b_tdse_tunneling(
    tdse_results: dict[str, Any],
    save_path: str | Path | None = None,
    dpi: int = 180,
):
    """Figure 5: Crank-Nicolson 1D TDSE wavepacket snapshots & conservation summary."""
    plt = _get_pyplot()
    out_path = _validate_save_path(save_path)
    dpi_val = _validate_int("dpi", dpi, minimum=50)

    x = tdse_results["x"]
    b_left = tdse_results["barrier_left"]
    b_right = tdse_results["barrier_right"]
    snaps = sorted(tdse_results["snapshots"].items())

    fig, axes = plt.subplots(len(snaps), 1, figsize=(10.5, 8.2), sharex=True, constrained_layout=True)
    if len(snaps) == 1:
        axes = [axes]

    colors = ["#0f4c81", "#d97706", "#059669"]
    labels = ["Before Barrier", "Barrier Interaction (Evanescent Tail)", "After Barrier"]
    y_max = max(float(np.max(s[1]["prob"])) for s in snaps) * 1.25

    for idx, (step, snap) in enumerate(snaps):
        ax = axes[idx]
        lbl = labels[idx] if idx < len(labels) else f"Step {step}"
        ax.axvspan(b_left, b_right, color="#fca5a5", alpha=0.45, label=f"Barrier $V_0={tdse_results['barrier_height']:.1f}$ ($E_0={tdse_results['mean_energy']:.2f}$)")
        ax.plot(x, snap["prob"], lw=2.1, color=colors[idx % len(colors)], label=rf"{lbl} ($t={snap['t']:.2f}$)")
        ax.fill_between(x, 0.0, snap["prob"], color=colors[idx % len(colors)], alpha=0.16)
        ax.set_ylabel(r"$|\psi(x,t)|^2$")
        ax.set_ylim(-0.01, y_max)
        ax.legend(loc="upper right", fontsize=8.4, frameon=True, framealpha=0.94)
        ax.grid(True, alpha=0.28)

        if idx == len(snaps) - 1:
            r_val = tdse_results["reflection_prob"]
            i_val = tdse_results["inside_prob"]
            t_val = tdse_results["transmission_prob"]
            info = (
                f"$R = {r_val:.4f}$, $I = {i_val:.4f}$, $T = {t_val:.4f}$\n"
                f"$R + I + T = {r_val + i_val + t_val:.6f}$\n"
                f"Max norm drift = ${tdse_results['max_norm_drift']:.2e}$"
            )
            ax.text(
                0.02,
                0.72,
                info,
                transform=ax.transAxes,
                fontsize=8.6,
                va="center",
                bbox={"boxstyle": "round,pad=0.32", "facecolor": "#ecfdf5", "edgecolor": "#059669", "alpha": 0.95},
            )

    axes[0].set_title(
        "Unitary Crank-Nicolson 1D TDSE: Gaussian Wavepacket Tunneling Through a Rectangular Barrier",
        fontsize=11.6,
        pad=8,
    )
    axes[-1].set_xlim(-25.0, 25.0)
    axes[-1].set_xlabel("Position $x$")

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=dpi_val)

    return fig


def plot_project_01b_qho_and_sg_verification(
    qho_results: dict[str, Any],
    larmor_qk: dict[str, Any],
    sg_qk: dict[str, Any],
    save_path: str | Path | None = None,
    dpi: int = 180,
):
    """Figure 6: FD QHO eigenstates & dx*dp=0.5*hbar check alongside Qiskit spin verification."""
    plt = _get_pyplot()
    out_path = _validate_save_path(save_path)
    dpi_val = _validate_int("dpi", dpi, minimum=50)

    x = qho_results["x"]
    v_qho = qho_results["V"]
    hbar = qho_results["hbar"]

    fig, (ax_l, ax_r) = plt.subplots(1, 2, figsize=(12.4, 5.0), constrained_layout=True)

    # Left panel: FD QHO eigenstates n=0,1,2 & Heisenberg product
    ax_l.plot(x, v_qho, color="#1e293b", lw=2.0, label=r"QHO $V(x) = \frac{1}{2}m\omega^2 x^2$")
    colors = ["#0f4c81", "#059669", "#d97706"]
    for n in range(min(3, qho_results["energies"].size)):
        en = float(qho_results["energies"][n])
        prod = float(qho_results["uncertainty_product"][n])
        ax_l.axhline(en, color=colors[n], ls=":", lw=1.0)
        ax_l.plot(
            x,
            en + 0.55 * qho_results["psi"][n],
            lw=2.1,
            color=colors[n],
            label=rf"$n={n}$: $E={en:.4f}$, $\Delta x\Delta p={prod / hbar:.4f}\hbar$",
        )
    ax_l.set_xlim(-4.2, 4.2)
    ax_l.set_ylim(-0.1, 4.2)
    ax_l.set_xlabel("Position $x$")
    ax_l.set_ylabel(r"Energy $E_n / (\hbar\omega)$ (+ scaled $\psi_n$)")
    ax_l.set_title(r"FD QHO Modes & Ground-State $\Delta x \Delta p = 0.5\,\hbar$", fontsize=11.3, pad=8)
    ax_l.legend(loc="upper center", fontsize=8.0, frameon=True, framealpha=0.94)
    ax_l.grid(True, alpha=0.28)

    # Right panel: Qiskit Statevector verification of Larmor & SG
    t_qk = larmor_qk["t"]
    err_larmor = np.maximum(
        np.abs(larmor_qk["qiskit_x"] - larmor_qk["numpy"]["x_expectation"]),
        np.abs(larmor_qk["qiskit_y"] - larmor_qk["numpy"]["y_expectation"]),
    )
    stage_idx = np.arange(1, len(sg_qk["qiskit_cumulative_fractions"]) + 1)
    err_sg = np.abs(
        np.array(sg_qk["qiskit_cumulative_fractions"])
        - np.array(sg_qk["numpy"]["cumulative_fractions"])
    )

    ax_r.semilogy(
        t_qk,
        np.maximum(err_larmor, 1e-16),
        "o-",
        ms=4.5,
        lw=1.7,
        color="#0f4c81",
        label=rf"Larmor $|\langle\sigma\rangle_{{\mathrm{{Qiskit}}}} - \langle\sigma\rangle_{{\mathrm{{expm}}}}|$ (max {larmor_qk['max_expectation_diff']:.2e})",
    )
    ax_r.semilogy(
        np.linspace(0.0, float(t_qk[-1]), stage_idx.size),
        np.maximum(err_sg, 1e-16),
        "s--",
        ms=6.5,
        lw=1.8,
        color="#059669",
        label=rf"SG $+Z\to+X\to-Z$ $|P_{{\mathrm{{Qiskit}}}} - P_{{\mathrm{{NumPy}}}}|$ (max {sg_qk['max_prob_diff']:.2e})",
    )
    ax_r.axhline(1e-12, color="#dc2626", ls="--", lw=1.3, label=r"Verification tolerance $10^{-12}$")
    ax_r.set_ylim(3e-17, 1e-10)
    ax_r.set_xlabel("Time $t$ (Larmor) / Aligned SG Stage Index")
    ax_r.set_ylabel("Absolute Qiskit vs. NumPy Residual")
    ax_r.set_title("Qiskit Statevector Verification: Larmor & Stern-Gerlach", fontsize=11.3, pad=8)
    ax_r.legend(loc="upper right", fontsize=8.0, frameon=True, framealpha=0.94)
    ax_r.grid(True, which="both", alpha=0.26)

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=dpi_val)

    return fig


def generate_project_01b_plots(
    output_dir: str | Path | None = None,
    dpi: int = 180,
) -> dict[str, Any]:
    """Run Project 1B benchmarks, generate all 6 PNG figures into output_dir, and return summary."""
    out_dir = _validate_output_dir(output_dir)
    dpi_val = _validate_int("dpi", dpi, minimum=50)
    out_dir.mkdir(parents=True, exist_ok=True)

    plt = _get_pyplot()

    p1 = out_dir / "lesson_qm_01_double_slit_photoelectric.png"
    p2 = out_dir / "lesson_qm_02_stern_gerlach_larmor.png"
    p3 = out_dir / "lesson_qm_03_wells_and_modes.png"
    p4 = out_dir / "lesson_qm_04_tunneling_qho_transmon.png"
    p5 = out_dir / "project_01b_tdse_tunneling_wavepacket.png"
    p6 = out_dir / "project_01b_qho_and_sg_verification.png"

    fig1 = plot_lesson_qm_01_double_slit_photoelectric(save_path=p1, dpi=dpi_val)
    plt.close(fig1)

    fig2 = plot_lesson_qm_02_stern_gerlach_larmor(save_path=p2, dpi=dpi_val)
    plt.close(fig2)

    fig3 = plot_lesson_qm_03_wells_and_modes(save_path=p3, dpi=dpi_val)
    plt.close(fig3)

    fig4 = plot_lesson_qm_04_tunneling_qho_transmon(save_path=p4, dpi=dpi_val)
    plt.close(fig4)

    tdse_res = simulate_tdse_tunneling_crank_nicolson()
    fig5 = plot_project_01b_tdse_tunneling(tdse_res, save_path=p5, dpi=dpi_val)
    plt.close(fig5)

    qho_res = solve_1d_tise_fd(
        -8.0, 8.0, 501, lambda x: 0.5 * (x**2), n_states=5, mass=1.0, hbar=1.0
    )
    larmor_qk = verify_larmor_qiskit_statevector(np.linspace(0.0, 1.5, 17), 2.0 * math.pi)
    sg_qk = verify_stern_gerlach_qiskit_statevector([(0.0, 1), (90.0, 1), (0.0, -1)])
    fig6 = plot_project_01b_qho_and_sg_verification(
        qho_res, larmor_qk, sg_qk, save_path=p6, dpi=dpi_val
    )
    plt.close(fig6)

    # Summary benchmark calculations for CLI / README verification
    inf_well = solve_1d_tise_fd(0.0, 1.0, 401, lambda x: np.zeros_like(x), n_states=3)
    x_iw = inf_well["x"]
    center_mask = (x_iw >= 0.25) & (x_iw <= 0.75)
    p_center = float(np.trapezoid(inf_well["prob_density"][0, center_mask], x_iw[center_mask]))
    fin_well = solve_1d_tise_fd(
        -3.0, 3.0, 601, lambda x: np.where(np.abs(x) <= 0.5, 0.0, 40.0), n_states=3
    )
    wall_mask = np.abs(fin_well["x"]) > 0.5
    p_wall = float(np.trapezoid(fin_well["prob_density"][0, wall_mask], fin_well["x"][wall_mask]))
    t_ka2 = exact_rectangular_barrier_transmission(0.5, 1.0, 2.0)
    t_ka4 = exact_rectangular_barrier_transmission(0.5, 1.0, 4.0)
    tr = transmon_cosine_well_levels(15.0, 0.3, n_levels=4)

    return {
        "paths": [p1, p2, p3, p4, p5, p6],
        "tdse_results": tdse_res,
        "qho_results": qho_res,
        "larmor_qiskit": larmor_qk,
        "sg_qiskit": sg_qk,
        "inf_well": inf_well,
        "inf_well_center_prob": p_center,
        "fin_well": fin_well,
        "fin_well_wall_prob": p_wall,
        "t_ka2": t_ka2,
        "t_ka4": t_ka4,
        "transmon": tr,
    }


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Project 1B: Quantum Mechanics — Wavefunctions, Spin-1/2 & Tunneling"
    )
    parser.add_argument(
        "--plots",
        action="store_true",
        help="Generate all 6 PNG figures in web/assets/ (also generated by default).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Optional output directory for PNG figures (default: web/assets/).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    """CLI entry point: verify all Project 1B benchmarks and generate all 6 PNG plots."""
    args = _parse_args(argv)
    # Generate all 6 plots whether --plots is explicitly passed or run with no flags
    _ = args.plots
    res = generate_project_01b_plots(output_dir=args.output_dir)

    tdse = res["tdse_results"]
    qho = res["qho_results"]
    iw = res["inf_well"]
    fw = res["fin_well"]
    tr = res["transmon"]

    print("=== Project 1B: Quantum Mechanics — Wavefunctions, Spin-1/2 & Tunneling ===")
    print(
        f"SG +Z -> +X -> -Z cumulative fraction    : {res['sg_qiskit']['numpy']['final_fraction']:.6f} "
        f"(Qiskit diff {res['sg_qiskit']['max_prob_diff']:.2e})"
    )
    print(
        f"Larmor precession max Qiskit diff        : {res['larmor_qiskit']['max_expectation_diff']:.2e}"
    )
    print(
        f"Infinite well E1:E2:E3 ratios            : "
        f"{iw['energies'][0] / iw['energies'][0]:.4f} : "
        f"{iw['energies'][1] / iw['energies'][0]:.4f} : "
        f"{iw['energies'][2] / iw['energies'][0]:.4f}, "
        f"P(0.25L..0.75L) = {res['inf_well_center_prob']:.6f}"
    )
    print(
        f"Finite well E1 (< E1_inf)                : {fw['energies'][0]:.6f} < {iw['energies'][0]:.6f}, "
        f"P(|x|>a) = {res['fin_well_wall_prob']:.6f}"
    )
    print(
        f"QHO ground E0, dx*dp                     : {qho['energies'][0]:.6f}, "
        f"{qho['uncertainty_product'][0]:.8f}"
    )
    print(
        f"Barrier T (V0=2E): ka=2 -> {res['t_ka2']['T']:.6f}, ka=4 -> {res['t_ka4']['T']:.6f}"
    )
    print(
        f"TDSE Crank-Nicolson max norm drift       : {tdse['max_norm_drift']:.3e}, "
        f"R={tdse['reflection_prob']:.4f}, I={tdse['inside_prob']:.4f}, T={tdse['transmission_prob']:.4f}"
    )
    print(
        f"Transmon (EJ=15, EC=0.3) w01, w12, alpha : {tr['omega_01']:.4f}, {tr['omega_12']:.4f}, "
        f"{tr['anharmonicity']:.4f}"
    )
    print("Saved 6 plots:")
    for path in res["paths"]:
        print(f"  {path}")


if __name__ == "__main__":
    main()
