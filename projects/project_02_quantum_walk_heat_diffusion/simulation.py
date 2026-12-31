"""Project 2: Discrete-Time Quantum Walk vs. 1D Explicit Finite-Difference Heat Diffusion.

Exact numerical simulations comparing two canonical 1D lattice transport processes:
1. Classical 1D heat diffusion (parabolic PDE: dT/dt = alpha * d^2T/dx^2) solved via
   the explicit Forward-Time Central-Space (FTCS) finite-difference scheme with strict
   CFL stability enforcement (r = alpha * dt / dx^2 <= 0.5) and exact thermal mass
   conservation (zero-flux adiabatic Neumann or periodic boundaries). Spreading is
   diffusive: sigma_heat(t) = sqrt(2 * alpha * t) = sqrt(2 * r * n) * dx ~ t^0.5.
2. Discrete-time 1D Hadamard quantum walk on a lattice (unitary coin H + conditional
   shift x -> x +/- 1) initialized at x = 0 with symmetric coin state
   (|0> + i|1>) / sqrt(2). Constructive and destructive phase interference yields
   ballistic spreading with twin wavefront peaks near x = +/- t / sqrt(2) and
   sigma_QW(t) ~ sqrt(1 - 1/sqrt(2)) * t ~ t^1.0.
3. Exact 4-qubit Qiskit QuantumCircuit + Statevector cross-check (3 position qubits +
   1 coin qubit on an 8-site modular ring) implementing explicit Hadamard coin and
   multi-controlled increment/decrement shift gates, verified against NumPy to < 1e-12.

Physics Integrity Note:
All outputs from this module are exact mathematical and numerical simulations
(distinct from conceptual Google Flow animations). Ballistic spreading
(sigma ~ t vs. sqrt(t); quadratic in variance and time-to-distance) requires full phase coherence across all coin and position
steps; on noisy intermediate-scale quantum (NISQ) devices, dephasing (T2) and gate
errors rapidly suppress quantum interference and revert the walk toward classical
diffusive spreading. Moreover, simulating a 1D quantum walk on a classical computer
requires only O(n_steps) memory and O(n_steps^2) time, so this project illustrates quantum
interference physics rather than a practical quantum computational advantage.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_ASSETS_DIR = REPO_ROOT / "web" / "assets"

INV_SQRT2 = math.sqrt(0.5)
ASYMPTOTIC_HADAMARD_SPEED = math.sqrt(1.0 - math.sqrt(0.5))
MAX_QISKIT_STATEVECTOR_SITES = 1 << 14  # 16,384 sites = 15 total qubits (prevents Statevector OOM)


def _validate_real_scalar(name: str, val: Any) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float, np.integer, np.floating)):
        raise TypeError(f"Parameter '{name}' must be a real number, got {val!r}.")
    fval = float(val)
    if not math.isfinite(fval):
        raise ValueError(f"Parameter '{name}' must be finite, got {val}.")
    return fval


def _validate_int(name: str, val: Any, minimum: int = 0) -> int:
    if isinstance(val, bool) or not isinstance(val, (int, np.integer)):
        raise TypeError(f"Parameter '{name}' must be an integer >= {minimum}, got {val!r}.")
    ival = int(val)
    if ival < minimum:
        raise ValueError(f"Parameter '{name}' must be >= {minimum}, got {ival}.")
    return ival


def _validate_power_of_two(name: str, val: Any, minimum: int = 2) -> int:
    ival = _validate_int(name, val, minimum=minimum)
    if (ival & (ival - 1)) != 0:
        raise ValueError(
            f"Parameter '{name}' must be a power of 2 >= {minimum} (e.g., 2, 4, 8, 16), got {ival}."
        )
    return ival


def _validate_real_1d_array(name: str, values: Any) -> np.ndarray:
    if isinstance(values, (str, bytes, dict, set, bool, np.bool_)) or not isinstance(
        values, (list, tuple, np.ndarray)
    ):
        raise TypeError(
            f"Parameter '{name}' must be a 1D sequence/ndarray of real numbers, got {type(values).__name__}."
        )
    raw = np.asarray(values)
    if raw.ndim != 1:
        raise ValueError(f"Parameter '{name}' must be 1D, got shape {raw.shape}.")
    if raw.size == 0:
        return np.array([], dtype=float)
    if raw.dtype == np.bool_:
        raise TypeError(f"Parameter '{name}' must contain real numbers, not booleans.")
    if raw.dtype == object:
        arr = np.array([_validate_real_scalar(f"{name}[]", item) for item in raw.tolist()], dtype=float)
    elif np.issubdtype(raw.dtype, np.integer) or np.issubdtype(raw.dtype, np.floating):
        arr = raw.astype(float, copy=False)
    else:
        raise TypeError(f"Parameter '{name}' must contain real numbers, got dtype {raw.dtype}.")
    if not np.all(np.isfinite(arr)):
        raise ValueError(f"Parameter '{name}' must contain only finite numbers.")
    return arr


def _validate_coin_state(coin_state: Any) -> np.ndarray:
    """Validate a 2-component unit-normalized complex coin state vector."""
    if coin_state is None:
        return np.array([INV_SQRT2, 1.0j * INV_SQRT2], dtype=np.complex128)
    if isinstance(coin_state, (str, bytes, dict, bool)) or not isinstance(
        coin_state, (list, tuple, np.ndarray)
    ):
        raise TypeError(
            f"Parameter 'coin_state' must be a 2-element sequence/ndarray or None, "
            f"got {type(coin_state).__name__}."
        )
    if isinstance(coin_state, (list, tuple)):
        for item in coin_state:
            if isinstance(item, bool) or not isinstance(
                item,
                (int, float, complex, np.integer, np.floating, np.complexfloating),
            ):
                raise TypeError(
                    f"Parameter 'coin_state' elements must be numeric (not bool), got {item!r}."
                )
    raw = np.asarray(coin_state)
    if raw.dtype == np.bool_:
        raise TypeError("Parameter 'coin_state' must contain numeric amplitudes, not booleans.")
    if raw.dtype == object:
        items = raw.tolist()
        if not isinstance(items, list):
            raise TypeError("Parameter 'coin_state' must be a 1D 2-element sequence.")
        for item in items:
            if isinstance(item, bool) or not isinstance(
                item,
                (int, float, complex, np.integer, np.floating, np.complexfloating),
            ):
                raise TypeError(
                    f"Parameter 'coin_state' elements must be numeric (not bool), got {item!r}."
                )
    elif not np.issubdtype(raw.dtype, np.number):
        raise TypeError(f"Parameter 'coin_state' must contain numeric amplitudes, got dtype {raw.dtype}.")
    if raw.shape != (2,):
        raise ValueError(f"Parameter 'coin_state' must have shape (2,), got {raw.shape}.")
    arr = raw.astype(np.complex128, copy=True)
    if not (np.all(np.isfinite(arr.real)) and np.all(np.isfinite(arr.imag))):
        raise ValueError("Parameter 'coin_state' amplitudes must be finite.")
    norm = float(np.linalg.norm(arr))
    if abs(norm - 1.0) > 1e-12:
        raise ValueError(
            f"Parameter 'coin_state' must be unit-normalized (|c0|^2 + |c1|^2 = 1), got norm {norm:.12g}."
        )
    # Project accepted floating-point input (within 1e-12 of unit norm) onto exact unit length once at init
    return arr / norm


def _validate_output_dir(output_dir: Any) -> Path:
    if output_dir is None:
        return DEFAULT_ASSETS_DIR
    if isinstance(output_dir, (str, Path)):
        return Path(output_dir)
    raise TypeError(
        f"Parameter 'output_dir' must be a str, Path, or None, got {type(output_dir).__name__}."
    )


def _validate_save_path(save_path: Any) -> Path | None:
    if save_path is None:
        return None
    if isinstance(save_path, (str, Path)):
        return Path(save_path)
    raise TypeError(
        f"Parameter 'save_path' must be a str, Path, or None, got {type(save_path).__name__}."
    )


def _validate_result_dict(name: str, result: Any, required_keys: tuple[str, ...]) -> dict[str, Any]:
    if not isinstance(result, dict):
        raise TypeError(f"Parameter '{name}' must be a result dict, got {type(result).__name__}.")
    missing = [key for key in required_keys if key not in result]
    if missing:
        raise ValueError(f"Parameter '{name}' is missing required keys: {', '.join(missing)}.")
    return result


def _compute_spatial_moments(
    history: np.ndarray,
    sites: np.ndarray,
    dx: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Compute mean_x, variance, and sigma in dimensionless site units before scaling by dx."""
    sites_f = sites.astype(float)
    site_mean = history @ sites_f
    site_second = history @ (sites_f * sites_f)
    site_var = np.maximum(site_second - site_mean * site_mean, 0.0)
    site_sigma = np.sqrt(site_var)

    mean_x = site_mean * dx
    sigma = site_sigma * dx
    dx_sq = dx * dx
    if math.isfinite(dx_sq) and dx_sq > 0.0:
        variance = site_var * dx_sq
    else:
        with np.errstate(over="ignore"):
            variance = sigma * sigma
    return mean_x, variance, sigma


def _fmt_compact(val: float, fixed_decimals: int = 2, sig_figs: int = 3) -> str:
    """Format positive/zero physical quantities clearly across both unit and small SI scales."""
    if val == 0.0 or abs(val) >= 10.0 ** (-fixed_decimals + 1):
        return f"{val:.{fixed_decimals}f}"
    return f"{val:.{sig_figs}g}"


def _get_pyplot():
    """Lazily import matplotlib.pyplot, configuring headless Agg when no GUI backend is active."""
    import matplotlib

    if "matplotlib.pyplot" not in sys.modules:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    return plt


def simulate_heat_diffusion_1d(
    n_steps: int = 40,
    alpha: float = 0.25,
    dt: float = 1.0,
    dx: float = 1.0,
    n_half: int | None = None,
    boundary: str = "neumann",
) -> dict[str, Any]:
    """Simulate 1D explicit FTCS heat diffusion dT/dt = alpha * d^2T/dx^2 from a center impulse.

    Solves the discrete update:
        T_j^{n+1} = r * T_{j-1}^n + (1 - 2*r) * T_j^n + r * T_{j+1}^n
    with Fourier / CFL stability number r = alpha * dt / dx^2 <= 0.5 on a symmetric odd
    lattice x_j = j * dx for j in [-n_half, ..., +n_half].

    Boundary Conditions:
        - "neumann" (default): Zero-flux (adiabatic insulated rod ends, dT/dx = 0),
          conserving total thermal energy sum_j T_j = 1.0 to machine precision (~1e-15).
        - "periodic": Circular ring topology, also conserving sum_j T_j = 1.0 exactly.
        When n_half >= n_steps + 1 (automatic default n_half = max(n_steps + 2, 1)),
        boundary sites remain identically zero for all steps 0..n_steps, so both boundary
        conditions reproduce the exact unbounded discrete heat kernel with variance
        sigma^2(t) = 2 * alpha * t = 2 * r * step * dx^2 identically.

    Args:
        n_steps: Number of discrete time steps (>= 0).
        alpha: Thermal diffusivity (>= 0.0).
        dt: Time step size (> 0.0).
        dx: Spatial grid spacing (> 0.0).
        n_half: Half-width of symmetric lattice (total sites = 2 * n_half + 1).
            If None, defaults to max(n_steps + 2, 1) so boundary mass is identically 0.
        boundary: Boundary condition ("neumann" or "periodic").

    Returns:
        Dictionary with lattice coordinates, full step history, conservation totals,
        mean position, variance, RMS width sigma(t), analytical reference variance/sigma,
        and boundary mass diagnostics.
    """
    n_steps = _validate_int("n_steps", n_steps, minimum=0)
    alpha = _validate_real_scalar("alpha", alpha)
    dt = _validate_real_scalar("dt", dt)
    dx = _validate_real_scalar("dx", dx)

    if alpha < 0.0:
        raise ValueError(f"Thermal diffusivity 'alpha' must be non-negative, got {alpha}.")
    if dt <= 0.0:
        raise ValueError(f"Time step 'dt' must be strictly positive, got {dt}.")
    if dx <= 0.0:
        raise ValueError(f"Grid spacing 'dx' must be strictly positive, got {dx}.")

    if alpha == 0.0:
        r = 0.0
    else:
        r = (alpha / dx) * (dt / dx)
        if not math.isfinite(r) or r == 0.0:
            log_r = math.log(alpha) + math.log(dt) - 2.0 * math.log(dx)
            if log_r > math.log(0.5):
                raise ValueError(
                    "Explicit FTCS CFL stability violated: r = alpha * dt / dx^2 > 0.5 "
                    f"(log(r) = {log_r:.3f}). Reduce dt or alpha, or increase dx so that r <= 0.5."
                )
            r = math.exp(log_r)
    if not math.isfinite(r) or r > 0.5:
        raise ValueError(
            f"Explicit FTCS CFL stability violated: r = alpha * dt / dx^2 = {r:.6g} > 0.5. "
            "Reduce dt or alpha, or increase dx so that r <= 0.5."
        )

    if n_half is None:
        n_half_val = max(n_steps + 2, 1)
    else:
        n_half_val = _validate_int("n_half", n_half, minimum=1)

    if not isinstance(boundary, str):
        raise TypeError(f"Parameter 'boundary' must be a str, got {type(boundary).__name__}.")
    if boundary not in ("neumann", "periodic"):
        raise ValueError(f"Parameter 'boundary' must be 'neumann' or 'periodic', got {boundary!r}.")

    sites = np.arange(-n_half_val, n_half_val + 1, dtype=int)
    x = sites.astype(float) * dx
    n_sites = sites.size
    steps = np.arange(0, n_steps + 1, dtype=int)
    t = steps.astype(float) * dt

    history = np.zeros((n_steps + 1, n_sites), dtype=float)
    temp = np.zeros(n_sites, dtype=float)
    temp[n_half_val] = 1.0
    history[0] = temp

    for step_idx in range(1, n_steps + 1):
        if boundary == "neumann":
            temp_next = np.empty_like(temp)
            temp_next[0] = (1.0 - r) * temp[0] + r * temp[1]
            temp_next[1:-1] = r * temp[:-2] + (1.0 - 2.0 * r) * temp[1:-1] + r * temp[2:]
            temp_next[-1] = r * temp[-2] + (1.0 - r) * temp[-1]
        else:
            temp_next = r * np.roll(temp, 1) + (1.0 - 2.0 * r) * temp + r * np.roll(temp, -1)
        temp = temp_next
        history[step_idx] = temp

    total_mass = np.sum(history, axis=1)
    mean_x, variance, sigma = _compute_spatial_moments(history, sites, dx)

    analytical_site_var = 2.0 * r * steps.astype(float)
    analytical_sigma = np.sqrt(analytical_site_var) * dx
    dx_sq = dx * dx
    if math.isfinite(dx_sq) and dx_sq > 0.0:
        analytical_variance = analytical_site_var * dx_sq
    else:
        with np.errstate(over="ignore"):
            analytical_variance = analytical_sigma * analytical_sigma
    boundary_mass = history[:, 0] + history[:, -1]
    max_mass_drift = float(np.max(np.abs(total_mass - 1.0)))
    with np.errstate(invalid="ignore"):
        var_diff = np.where(
            variance == analytical_variance,
            0.0,
            np.abs(variance - analytical_variance),
        )
    max_variance_drift = float(np.max(var_diff))

    return {
        "sites": sites,
        "x": x,
        "steps": steps,
        "t": t,
        "n_steps": n_steps,
        "n_half": n_half_val,
        "alpha": alpha,
        "dt": dt,
        "dx": dx,
        "r": r,
        "boundary": boundary,
        "history": history,
        "final_profile": history[-1].copy(),
        "total_mass": total_mass,
        "mean_x": mean_x,
        "variance": variance,
        "sigma": sigma,
        "analytical_variance": analytical_variance,
        "analytical_sigma": analytical_sigma,
        "boundary_mass": boundary_mass,
        "max_mass_drift": max_mass_drift,
        "max_variance_drift": max_variance_drift,
    }


def _evolve_hadamard_ring_numpy(
    n_sites: int,
    n_steps: int,
    start_site: int,
    coin_vec: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Run exact unitary 1D Hadamard walk on a modular ring of n_sites sites.

    Uses the exact algebraic identity H * S * H = 0.5 * (sqrt(2)*H) * S * (sqrt(2)*H)
    so successive steps divide by exact IEEE-754 power-of-2 factor 0.5 every pair of
    steps rather than accumulating n_steps rounding errors from 1/sqrt(2). No artificial
    renormalization is performed.

    Returns:
        history_probs: Array of shape (n_steps + 1, n_sites) with P(site, step).
        final_psi0: Final complex amplitudes for coin |0> across sites.
        final_psi1: Final complex amplitudes for coin |1> across sites.
    """
    u0 = np.zeros(n_sites, dtype=np.complex128)
    u1 = np.zeros(n_sites, dtype=np.complex128)
    u0[start_site] = coin_vec[0]
    u1[start_site] = coin_vec[1]

    history_probs = np.zeros((n_steps + 1, n_sites), dtype=float)
    history_probs[0] = np.abs(u0) ** 2 + np.abs(u1) ** 2

    for step_idx in range(1, n_steps + 1):
        if step_idx % 2 == 1:
            c0 = u0 + u1
            c1 = u0 - u1
            u0 = np.roll(c0, 1)
            u1 = np.roll(c1, -1)
            history_probs[step_idx] = 0.5 * (np.abs(u0) ** 2 + np.abs(u1) ** 2)
        else:
            c0 = 0.5 * (u0 + u1)
            c1 = 0.5 * (u0 - u1)
            u0 = np.roll(c0, 1)
            u1 = np.roll(c1, -1)
            history_probs[step_idx] = np.abs(u0) ** 2 + np.abs(u1) ** 2

    if n_steps % 2 == 1:
        final_psi0 = u0 * INV_SQRT2
        final_psi1 = u1 * INV_SQRT2
    else:
        final_psi0 = u0.copy()
        final_psi1 = u1.copy()

    return history_probs, final_psi0, final_psi1


def simulate_quantum_walk_1d(
    n_steps: int = 40,
    n_half: int | None = None,
    dx: float = 1.0,
    coin_state: Any = None,
) -> dict[str, Any]:
    """Simulate a 1D discrete-time Hadamard quantum walk starting from center site x = 0.

    Each unitary step applies U = S * (I_pos x H_coin), where:
        - H_coin = (1 / sqrt(2)) * [[1, 1], [1, -1]] is the Hadamard coin gate.
        - S shifts |x, 0> -> |x + 1, 0> and |x, 1> -> |x - 1, 1> (modular periodic shift
          so S is strictly unitary on any finite lattice).
    Starting from |x = 0> tensor (|0> + i|1>) / sqrt(2), the left and right probability
    distributions remain exactly mirror-symmetric (<x> = 0) for all steps t >= 0.

    Args:
        n_steps: Number of discrete quantum walk steps (>= 0).
        n_half: Half-width of symmetric odd lattice (total sites = 2 * n_half + 1).
            If None, defaults to max(n_steps + 2, 1) so no amplitude wraps around.
        dx: Spatial lattice spacing (> 0.0).
        coin_state: Optional 2-element unit-normalized complex initial coin state.
            Defaults to (|0> + i|1>) / sqrt(2).

    Returns:
        Dictionary containing lattice coordinates, probability history, final complex
        amplitudes, total probability at every step, mean position, variance, and RMS
        spread sigma(t).
    """
    n_steps = _validate_int("n_steps", n_steps, minimum=0)
    dx = _validate_real_scalar("dx", dx)
    if dx <= 0.0:
        raise ValueError(f"Grid spacing 'dx' must be strictly positive, got {dx}.")
    if n_half is None:
        n_half_val = max(n_steps + 2, 1)
    else:
        n_half_val = _validate_int("n_half", n_half, minimum=1)
    coin_vec = _validate_coin_state(coin_state)

    sites = np.arange(-n_half_val, n_half_val + 1, dtype=int)
    x = sites.astype(float) * dx
    n_sites = sites.size
    steps = np.arange(0, n_steps + 1, dtype=int)

    history, final_psi0, final_psi1 = _evolve_hadamard_ring_numpy(
        n_sites=n_sites,
        n_steps=n_steps,
        start_site=n_half_val,
        coin_vec=coin_vec,
    )

    total_prob = np.sum(history, axis=1)
    max_prob_drift = float(np.max(np.abs(total_prob - 1.0)))
    if max_prob_drift > 1e-14:
        raise RuntimeError(
            f"Unitary probability conservation drift {max_prob_drift:.3e} exceeded 1e-14."
        )

    mean_x, variance, sigma = _compute_spatial_moments(history, sites, dx)

    return {
        "sites": sites,
        "x": x,
        "steps": steps,
        "n_steps": n_steps,
        "n_half": n_half_val,
        "dx": dx,
        "coin_state": coin_vec,
        "history": history,
        "final_profile": history[-1].copy(),
        "final_amplitudes": np.vstack([final_psi0, final_psi1]),
        "total_prob": total_prob,
        "max_prob_drift": max_prob_drift,
        "mean_x": mean_x,
        "variance": variance,
        "sigma": sigma,
    }


def build_quantum_walk_circuit(
    n_sites: int = 8,
    n_steps: int = 3,
    start_site: int | None = None,
    coin_state: Any = None,
) -> QuantumCircuit:
    """Build an explicit Qiskit QuantumCircuit for a 1D Hadamard walk on an n_sites ring.

    Qubit layout (Qiskit little-endian ordering):
        - Qubit 0: Coin qubit |c> (|0> shifts +1 mod n_sites, |1> shifts -1 mod n_sites).
        - Qubits 1..n_pos: Binary-encoded position register |j> (qubit 1 = LSB, qubit n_pos = MSB).
        Basis index in Statevector.data is (2 * j + c).

    Each walk step applies:
        1. Hadamard gate H on coin qubit 0.
        2. Controlled modular +1 increment on position register when coin == |0>
           (implemented via X(0), multi-controlled X cascade MSB->LSB, X(0)).
        3. Controlled modular -1 decrement on position register when coin == |1>
           (exact adjoint cascade LSB->MSB).

    Args:
        n_sites: Lattice size (must be a power of 2 >= 2, default 8 -> 3 position qubits).
        n_steps: Number of discrete walk steps (>= 0, default 3).
        start_site: Initial position index in [0, n_sites - 1]. Defaults to n_sites // 2.
        coin_state: Optional 2-element unit-normalized initial coin state.
            Defaults to (|0> + i|1>) / sqrt(2) prepared with exact H and S gates.

    Returns:
        Qiskit QuantumCircuit on (log2(n_sites) + 1) qubits.
    """
    n_sites = _validate_power_of_two("n_sites", n_sites, minimum=2)
    if n_sites > MAX_QISKIT_STATEVECTOR_SITES:
        raise ValueError(
            f"Parameter 'n_sites' ({n_sites}) exceeds exact Statevector safety limit "
            f"{MAX_QISKIT_STATEVECTOR_SITES} (15 total qubits)."
        )
    n_steps = _validate_int("n_steps", n_steps, minimum=0)
    n_pos = n_sites.bit_length() - 1

    if start_site is None:
        start_idx = n_sites // 2
    else:
        start_idx = _validate_int("start_site", start_site, minimum=0)
        if start_idx >= n_sites:
            raise ValueError(
                f"Parameter 'start_site' must satisfy 0 <= start_site < n_sites ({n_sites}), "
                f"got {start_idx}."
            )

    coin_vec = _validate_coin_state(coin_state)

    qc = QuantumCircuit(n_pos + 1, name=f"hadamard_qwalk_{n_sites}sites_{n_steps}steps")

    # Initialize coin qubit 0 (exact elementary gates preserving complex global phase)
    if coin_state is None:
        qc.h(0)
        qc.s(0)
    else:
        abs_c0 = abs(coin_vec[0])
        abs_c1 = abs(coin_vec[1])
        if abs_c0 == 0.0:
            qc.x(0)
            gamma = float(np.angle(coin_vec[1]))
            if gamma != 0.0:
                qc.global_phase += gamma
        else:
            theta = 2.0 * math.atan2(abs_c1, abs_c0)
            gamma = float(np.angle(coin_vec[0]))
            if theta != 0.0:
                qc.ry(theta, 0)
            if abs_c1 > 0.0:
                rel_phase = float(np.angle(coin_vec[1])) - gamma
                if rel_phase != 0.0:
                    qc.p(rel_phase, 0)
            if gamma != 0.0:
                qc.global_phase += gamma

    # Initialize position register |start_idx> on qubits 1..n_pos
    for bit_idx in range(n_pos):
        if (start_idx >> bit_idx) & 1:
            qc.x(1 + bit_idx)

    # Apply n_steps unitary coin + conditional shift steps
    for _ in range(n_steps):
        qc.h(0)

        # Controlled +1 modular increment when coin qubit 0 == |0>
        qc.x(0)
        for k in range(n_pos - 1, -1, -1):
            controls = [0] + [1 + b for b in range(k)]
            target = 1 + k
            if len(controls) == 1:
                qc.cx(controls[0], target)
            elif len(controls) == 2:
                qc.ccx(controls[0], controls[1], target)
            else:
                qc.mcx(controls, target)
        qc.x(0)

        # Controlled -1 modular decrement when coin qubit 0 == |1> (inverse of increment)
        for k in range(n_pos):
            controls = [0] + [1 + b for b in range(k)]
            target = 1 + k
            if len(controls) == 1:
                qc.cx(controls[0], target)
            elif len(controls) == 2:
                qc.ccx(controls[0], controls[1], target)
            else:
                qc.mcx(controls, target)

    return qc


def verify_quantum_walk_against_qiskit(
    n_sites: int = 8,
    n_steps: int = 3,
    start_site: int | None = None,
    coin_state: Any = None,
    tol: float = 1e-12,
) -> dict[str, Any]:
    """Cross-check the NumPy unitary quantum walk against an explicit Qiskit Statevector circuit.

    Default configuration uses n_sites = 8 (3 position qubits + 1 coin qubit = 4 qubits total)
    and n_steps = 3 starting from start_site = 4, asserting that the maximum site-probability
    difference between Qiskit Statevector and NumPy is strictly below tol (default 1e-12).

    Args:
        n_sites: Power-of-2 lattice size >= 2 (default 8).
        n_steps: Number of walk steps >= 0 (default 3).
        start_site: Starting site in [0, n_sites - 1] (default n_sites // 2).
        coin_state: Optional unit-normalized 2-component coin initial state.
        tol: Strict upper bound on max |P_qiskit - P_numpy| (> 0.0, default 1e-12).

    Returns:
        Dictionary containing the circuit, Qiskit & NumPy statevectors and site probabilities,
        and exact max probability and complex amplitude residuals.

    Raises:
        AssertionError: If max |P_qiskit - P_numpy| >= tol.
    """
    n_sites = _validate_power_of_two("n_sites", n_sites, minimum=2)
    if n_sites > MAX_QISKIT_STATEVECTOR_SITES:
        raise ValueError(
            f"Parameter 'n_sites' ({n_sites}) exceeds exact Statevector safety limit "
            f"{MAX_QISKIT_STATEVECTOR_SITES} (15 total qubits)."
        )
    n_steps = _validate_int("n_steps", n_steps, minimum=0)
    tol = _validate_real_scalar("tol", tol)
    if tol <= 0.0:
        raise ValueError(f"Tolerance 'tol' must be strictly positive, got {tol}.")

    n_pos = n_sites.bit_length() - 1
    if start_site is None:
        start_idx = n_sites // 2
    else:
        start_idx = _validate_int("start_site", start_site, minimum=0)
        if start_idx >= n_sites:
            raise ValueError(
                f"Parameter 'start_site' must satisfy 0 <= start_site < n_sites ({n_sites}), "
                f"got {start_idx}."
            )

    coin_vec = _validate_coin_state(coin_state)

    qc = build_quantum_walk_circuit(
        n_sites=n_sites,
        n_steps=n_steps,
        start_site=start_idx,
        coin_state=coin_state,
    )
    sv = Statevector.from_instruction(qc)
    qiskit_sv = np.asarray(sv.data, dtype=np.complex128)
    qiskit_probs = np.asarray(sv.probabilities(qargs=list(range(1, n_pos + 1))), dtype=float)

    history_np, final_psi0, final_psi1 = _evolve_hadamard_ring_numpy(
        n_sites=n_sites,
        n_steps=n_steps,
        start_site=start_idx,
        coin_vec=coin_vec,
    )
    numpy_probs = history_np[-1]
    numpy_sv = np.empty(2 * n_sites, dtype=np.complex128)
    numpy_sv[0::2] = final_psi0
    numpy_sv[1::2] = final_psi1

    max_prob_diff = float(np.max(np.abs(qiskit_probs - numpy_probs)))
    max_amplitude_diff = float(np.max(np.abs(qiskit_sv - numpy_sv)))
    qiskit_total_prob = float(np.sum(qiskit_probs))
    numpy_total_prob = float(np.sum(numpy_probs))

    if max_prob_diff >= tol:
        raise AssertionError(
            f"Qiskit vs. NumPy quantum walk mismatch: max_prob_diff = {max_prob_diff:.3e} >= {tol:.3e}."
        )

    return {
        "n_sites": n_sites,
        "n_pos_qubits": n_pos,
        "n_total_qubits": n_pos + 1,
        "n_steps": n_steps,
        "start_site": start_idx,
        "sites": np.arange(n_sites, dtype=int),
        "sites_centered": np.arange(n_sites, dtype=int) - start_idx,
        "circuit": qc,
        "qiskit_statevector": qiskit_sv,
        "numpy_statevector": numpy_sv,
        "qiskit_probs": qiskit_probs,
        "numpy_probs": numpy_probs,
        "qiskit_total_prob": qiskit_total_prob,
        "numpy_total_prob": numpy_total_prob,
        "max_prob_diff": max_prob_diff,
        "max_amplitude_diff": max_amplitude_diff,
    }


def fit_spreading_exponent(
    steps: np.ndarray,
    sigma: np.ndarray,
    t_min: int = 4,
    t_max: int | None = None,
) -> dict[str, Any]:
    """Fit power-law spreading sigma(t) ~ A * t^gamma in log-log coordinates over [t_min, t_max]."""
    steps_arr = _validate_real_1d_array("steps", steps)
    sigma_arr = _validate_real_1d_array("sigma", sigma)
    if steps_arr.size != sigma_arr.size:
        raise ValueError(
            f"'steps' and 'sigma' must have identical lengths, got {steps_arr.size} and {sigma_arr.size}."
        )
    if steps_arr.size < 2:
        raise ValueError("At least 2 data points are required to fit a spreading exponent.")
    if np.any(steps_arr < 0.0):
        raise ValueError("Parameter 'steps' must contain non-negative step values.")
    if np.any(sigma_arr < 0.0):
        raise ValueError("Parameter 'sigma' must contain non-negative RMS spread values.")

    t_min_val = _validate_int("t_min", t_min, minimum=1)
    if t_max is None:
        t_max_val = float(np.max(steps_arr))
    else:
        t_max_val = float(_validate_int("t_max", t_max, minimum=t_min_val + 1))

    mask = (steps_arr >= float(t_min_val)) & (steps_arr <= t_max_val) & (sigma_arr > 0.0)
    if int(np.sum(mask)) < 2:
        raise ValueError(
            f"Fewer than 2 positive sigma points found in step window [{t_min_val}, {t_max_val}]."
        )

    t_fit = steps_arr[mask]
    s_fit = sigma_arr[mask]
    if np.unique(t_fit).size < 2:
        raise ValueError(
            "At least 2 distinct step values with positive sigma are required to fit a slope."
        )
    log_t = np.log(t_fit)
    log_s = np.log(s_fit)

    slope, intercept = np.polyfit(log_t, log_s, 1)
    log_pred = slope * log_t + intercept
    ss_res = float(np.sum((log_s - log_pred) ** 2))
    ss_tot = float(np.sum((log_s - np.mean(log_s)) ** 2))
    r_squared = 1.0 - ss_res / ss_tot if ss_tot > 0.0 else 1.0
    prefactor = math.exp(float(intercept))

    return {
        "slope": float(slope),
        "prefactor": prefactor,
        "r_squared": float(r_squared),
        "t_min": t_min_val,
        "t_max": float(np.max(t_fit)),
        "t_fit": t_fit,
        "sigma_fit": prefactor * (t_fit ** float(slope)),
    }


def plot_profiles(
    heat_results: dict[str, Any],
    qw_results: dict[str, Any],
    step: int | None = None,
    save_path: str | Path | None = None,
    dpi: int = 180,
):
    """Plot spatial distribution P(x) comparing classical heat diffusion vs. Hadamard quantum walk."""
    heat_results = _validate_result_dict(
        "heat_results", heat_results, ("n_steps", "x", "history", "sigma", "r", "dx")
    )
    qw_results = _validate_result_dict(
        "qw_results", qw_results, ("n_steps", "x", "sites", "history", "sigma", "dx")
    )
    out_path = _validate_save_path(save_path)
    dpi = _validate_int("dpi", dpi, minimum=50)

    max_common_step = min(
        _validate_int("heat_results['n_steps']", heat_results["n_steps"], minimum=0),
        _validate_int("qw_results['n_steps']", qw_results["n_steps"], minimum=0),
    )
    if step is None:
        step_idx = max_common_step
    else:
        step_idx = _validate_int("step", step, minimum=0)
        if step_idx > max_common_step:
            raise ValueError(
                f"Requested step {step_idx} exceeds available simulation steps ({max_common_step})."
            )

    x_heat = np.asarray(heat_results["x"], dtype=float)
    p_heat = np.asarray(heat_results["history"][step_idx], dtype=float)
    sigma_heat = float(heat_results["sigma"][step_idx])
    r_val = float(heat_results["r"])
    dx_heat = float(heat_results["dx"])

    x_qw = np.asarray(qw_results["x"], dtype=float)
    sites_qw = np.asarray(qw_results["sites"], dtype=int)
    p_qw = np.asarray(qw_results["history"][step_idx], dtype=float)
    sigma_qw = float(qw_results["sigma"][step_idx])
    dx_qw = float(qw_results["dx"])

    # Before wrap-around on an odd lattice, opposite-parity sites have P(x) = 0 identically;
    # if wrap-around populates opposite-parity sites, plot all sites to avoid discarding probability.
    parity_mask = (sites_qw % 2) == (step_idx % 2)
    opp_max = float(np.max(p_qw[~parity_mask])) if np.any(~parity_mask) else 0.0
    if opp_max <= 1e-14:
        x_qw_plot = x_qw[parity_mask]
        p_qw_plot = p_qw[parity_mask]
        qw_sites_label = "even sites" if step_idx % 2 == 0 else "odd sites"
    else:
        x_qw_plot = x_qw
        p_qw_plot = p_qw
        qw_sites_label = "all sites, periodic ring"

    dx_display = max(dx_heat, dx_qw)
    max_grid_x = max(
        float(np.max(np.abs(x_heat))) if x_heat.size else 0.0,
        float(np.max(np.abs(x_qw))) if x_qw.size else 0.0,
    )
    x_lim = min(
        max(step_idx * dx_display + 2.0 * dx_display, 4.0 * dx_display),
        max(max_grid_x + 2.0 * dx_display, 4.0 * dx_display),
    )
    y_max = max(float(np.max(p_heat)), float(np.max(p_qw)), 0.05)

    plt = _get_pyplot()
    fig, ax = plt.subplots(figsize=(10.5, 5.8), constrained_layout=True)

    # Classical heat diffusion smooth bell curve
    ax.fill_between(x_heat, 0.0, p_heat, color="#0f4c81", alpha=0.16, zorder=1)
    ax.plot(
        x_heat,
        p_heat,
        color="#0f4c81",
        lw=2.4,
        label=(
            f"1D Heat Diffusion (FTCS, $r={r_val:.2f}$): "
            f"$\\sigma_{{\\mathrm{{heat}}}} = {_fmt_compact(sigma_heat)}$"
        ),
        zorder=3,
    )

    # Hadamard quantum walk interference fringes
    ax.plot(
        x_qw_plot,
        p_qw_plot,
        "-o",
        color="#059669",
        lw=2.0,
        ms=4.2,
        markerfacecolor="#ffffff",
        markeredgewidth=1.5,
        label=(
            f"1D Hadamard Quantum Walk ({qw_sites_label}): "
            f"$\\sigma_{{\\mathrm{{QW}}}} = {_fmt_compact(sigma_qw)}$"
        ),
        zorder=4,
    )

    # Theoretical ballistic wavefront caustic markers +/- t * dx / sqrt(2) (only when within plotted domain)
    if step_idx >= 4:
        caustic = step_idx * dx_qw * INV_SQRT2
        if caustic <= x_lim:
            if math.isclose(dx_qw, 1.0, rel_tol=1e-12, abs_tol=1e-12):
                caustic_label = rf"Ballistic caustic $\pm t/\sqrt{{2}} \approx \pm {caustic:.1f}$"
            else:
                caustic_label = (
                    rf"Ballistic caustic $\pm t\,\Delta x/\sqrt{{2}} \approx \pm {_fmt_compact(caustic, 2, 3)}$"
                )
            ax.axvline(
                -caustic,
                color="#d97706",
                ls="--",
                lw=1.3,
                alpha=0.85,
                label=caustic_label,
                zorder=2,
            )
            ax.axvline(caustic, color="#d97706", ls="--", lw=1.3, alpha=0.85, zorder=2)

    # Non-overlapping physical annotations placed in clean whitespace
    if step_idx >= 10:
        peak_heat_idx = int(np.argmax(p_heat))
        peak_heat_x = float(x_heat[peak_heat_idx])
        peak_heat = float(p_heat[peak_heat_idx])
        if peak_heat <= 0.78 * y_max:
            heat_xytext = (peak_heat_x, peak_heat + 0.24 * y_max)
            heat_va = "bottom"
        else:
            heat_xytext = (-0.42 * x_lim, min(peak_heat * 0.90, 0.96 * y_max))
            heat_va = "center"
        ax.annotate(
            "Classical Gaussian Peak\n(diffusive, centered at $x=0$)",
            xy=(peak_heat_x, peak_heat),
            xytext=heat_xytext,
            ha="center",
            va=heat_va,
            fontsize=9.2,
            color="#0f4c81",
            bbox={"boxstyle": "round,pad=0.28", "facecolor": "#f0f7ff", "edgecolor": "#0f4c81", "alpha": 0.92},
            arrowprops={"arrowstyle": "->", "color": "#0f4c81", "lw": 1.2},
            zorder=5,
        )

        # Locate right-hand ballistic peak for clean callout
        right_mask = x_qw_plot > 0.0
        if np.any(right_mask):
            rx = x_qw_plot[right_mask]
            rp = p_qw_plot[right_mask]
            r_peak_idx = int(np.argmax(rp))
            pk_x = float(rx[r_peak_idx])
            pk_y = float(rp[r_peak_idx])
            ax.annotate(
                "Twin Ballistic\nInterference Peaks",
                xy=(pk_x, pk_y),
                xytext=(min(pk_x + 0.225 * x_lim, 0.85 * x_lim), pk_y * 0.86),
                ha="center",
                va="center",
                fontsize=9.1,
                color="#047857",
                bbox={"boxstyle": "round,pad=0.28", "facecolor": "#ecfdf5", "edgecolor": "#059669", "alpha": 0.94},
                arrowprops={"arrowstyle": "->", "color": "#059669", "lw": 1.2},
                zorder=5,
            )

    ax.set_xlim(-x_lim, x_lim)
    ax.set_ylim(-0.004 * y_max / 0.1, y_max * 1.44)
    ax.set_xlabel("Lattice Position $x$")
    ax.set_ylabel("Normalized Distribution $T(x, t)$ / Probability $P(x, t)$")
    ax.set_title(
        f"Spatial Profile at $t = {step_idx}$ Steps: Classical 1D Heat Diffusion vs. Hadamard Quantum Walk",
        fontsize=12.0,
        pad=10,
    )
    ax.legend(loc="upper center", ncol=2, frameon=True, framealpha=0.94, fontsize=9.3)
    ax.grid(True, alpha=0.28)

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=dpi)

    return fig


def plot_spreading_scaling(
    heat_results: dict[str, Any],
    qw_results: dict[str, Any],
    t_min: int = 4,
    t_max: int | None = None,
    save_path: str | Path | None = None,
    dpi: int = 180,
):
    """Plot log-log RMS width sigma(t) vs. t comparing diffusive (t^0.5) and ballistic (t^1.0) scaling."""
    heat_results = _validate_result_dict(
        "heat_results", heat_results, ("n_steps", "steps", "sigma", "r", "dx")
    )
    qw_results = _validate_result_dict(
        "qw_results", qw_results, ("n_steps", "steps", "sigma", "dx")
    )
    out_path = _validate_save_path(save_path)
    dpi = _validate_int("dpi", dpi, minimum=50)
    t_min_val = _validate_int("t_min", t_min, minimum=1)

    max_common = min(
        _validate_int("heat_results['n_steps']", heat_results["n_steps"], minimum=0),
        _validate_int("qw_results['n_steps']", qw_results["n_steps"], minimum=0),
    )
    t_max_val = (
        max_common if t_max is None else _validate_int("t_max", t_max, minimum=t_min_val + 1)
    )
    if t_max_val <= t_min_val:
        raise ValueError(
            f"Requested t_min={t_min_val} leaves fewer than 2 steps up to available max step ({max_common})."
        )
    if t_max_val > max_common:
        raise ValueError(f"Requested t_max={t_max_val} exceeds available steps ({max_common}).")

    steps_h = np.asarray(heat_results["steps"], dtype=float)
    sigma_h = np.asarray(heat_results["sigma"], dtype=float)
    steps_q = np.asarray(qw_results["steps"], dtype=float)
    sigma_q = np.asarray(qw_results["sigma"], dtype=float)

    heat_fit = fit_spreading_exponent(steps_h, sigma_h, t_min=t_min_val, t_max=t_max_val)
    qw_fit = fit_spreading_exponent(steps_q, sigma_q, t_min=t_min_val, t_max=t_max_val)

    mask_h = (steps_h >= float(t_min_val)) & (steps_h <= float(t_max_val)) & (sigma_h > 0.0)
    mask_q = (steps_q >= float(t_min_val)) & (steps_q <= float(t_max_val)) & (sigma_q > 0.0)
    t_fit_h = heat_fit["t_fit"]
    t_fit_q = qw_fit["t_fit"]
    s_heat = sigma_h[mask_h]
    s_qw = sigma_q[mask_q]

    dx_heat = float(heat_results["dx"])
    dx_qw = float(qw_results["dx"])
    unit_dx_heat = math.isclose(dx_heat, 1.0, rel_tol=1e-12, abs_tol=1e-12)
    unit_dx_qw = math.isclose(dx_qw, 1.0, rel_tol=1e-12, abs_tol=1e-12)

    plt = _get_pyplot()
    fig, ax = plt.subplots(figsize=(9.8, 5.8), constrained_layout=True)

    # Quantum walk numerical RMS + power-law fit
    ax.loglog(
        t_fit_q,
        s_qw,
        "o",
        ms=4.5,
        color="#059669",
        alpha=0.88,
        label=f"Hadamard Quantum Walk (NumPy, fitted slope = {qw_fit['slope']:.3f})",
        zorder=4,
    )
    ax.loglog(
        t_fit_q,
        qw_fit["sigma_fit"],
        "-",
        lw=2.1,
        color="#047857",
        label=(
            rf"Ballistic fit: $\sigma \approx {_fmt_compact(qw_fit['prefactor'], 3, 3)}\,"
            rf"t^{{{qw_fit['slope']:.3f}}}$"
        ),
        zorder=3,
    )
    asymp_speed = ASYMPTOTIC_HADAMARD_SPEED * dx_qw
    if unit_dx_qw:
        asymp_label = rf"Asymptotic Hadamard limit $\sqrt{{1 - 1/\sqrt{{2}}}}\,t \approx {asymp_speed:.3f}\,t$"
    else:
        asymp_label = (
            rf"Asymptotic Hadamard limit $\sqrt{{1 - 1/\sqrt{{2}}}}\,\Delta x\,t \approx "
            rf"{_fmt_compact(asymp_speed, 3, 3)}\,t$"
        )
    ax.loglog(
        t_fit_q,
        asymp_speed * t_fit_q,
        ":",
        lw=1.6,
        color="#d97706",
        label=asymp_label,
        zorder=2,
    )

    # Classical heat diffusion numerical RMS + power-law fit / analytical law
    ax.loglog(
        t_fit_h,
        s_heat,
        "s",
        ms=4.2,
        color="#0f4c81",
        alpha=0.88,
        label=f"1D Heat Diffusion ($r={heat_results['r']:.2f}$, fitted slope = {heat_fit['slope']:.3f})",
        zorder=4,
    )
    is_unbounded_diffusive = abs(heat_fit["slope"] - 0.5) < 0.02 and heat_fit["r_squared"] > 0.99
    heat_pref = _fmt_compact(heat_fit["prefactor"], 3, 3)
    if is_unbounded_diffusive and unit_dx_heat:
        heat_fit_label = (
            rf"Analytical diffusive law: $\sigma = \sqrt{{2 r t}} = {heat_pref}\,t^{{{heat_fit['slope']:.3f}}}$"
        )
    elif is_unbounded_diffusive:
        heat_fit_label = (
            rf"Analytical diffusive law: $\sigma = \sqrt{{2 r t}}\,\Delta x = {heat_pref}\,t^{{{heat_fit['slope']:.3f}}}$"
        )
    else:
        heat_fit_label = (
            rf"Heat power-law fit (finite grid): $\sigma \approx {heat_pref}\,t^{{{heat_fit['slope']:.3f}}}$"
        )
    ax.loglog(
        t_fit_h,
        heat_fit["sigma_fit"],
        "--",
        lw=2.0,
        color="#1d4ed8",
        label=heat_fit_label,
        zorder=3,
    )

    # Clean slope callout boxes placed in open regions away from lines and legend
    mid_q_idx = min(int(len(t_fit_q) * 0.72), len(t_fit_q) - 1)
    ax.annotate(
        f"Ballistic regime\n$\\sigma_{{\\mathrm{{QW}}}} \\propto t^{{{qw_fit['slope']:.2f}}}$",
        xy=(float(t_fit_q[mid_q_idx]), float(s_qw[mid_q_idx])),
        xytext=(float(t_fit_q[mid_q_idx]) * 0.52, float(s_qw[mid_q_idx]) * 1.48),
        ha="center",
        va="center",
        fontsize=9.6,
        color="#047857",
        bbox={"boxstyle": "round,pad=0.30", "facecolor": "#ecfdf5", "edgecolor": "#059669", "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": "#059669", "lw": 1.3},
        zorder=5,
    )

    mid_h_idx = min(int(len(t_fit_h) * 0.65), len(t_fit_h) - 1)
    ax.annotate(
        f"Diffusive regime\n$\\sigma_{{\\mathrm{{heat}}}} \\propto t^{{{heat_fit['slope']:.2f}}}$",
        xy=(float(t_fit_h[mid_h_idx]), float(s_heat[mid_h_idx])),
        xytext=(float(t_fit_h[mid_h_idx]) * 0.62, float(s_heat[mid_h_idx]) * 0.50),
        ha="center",
        va="center",
        fontsize=9.6,
        color="#0f4c81",
        bbox={"boxstyle": "round,pad=0.30", "facecolor": "#f0f7ff", "edgecolor": "#0f4c81", "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": "#0f4c81", "lw": 1.3},
        zorder=5,
    )

    y_low = min(float(np.min(s_heat)), float(np.min(s_qw))) * 0.65
    y_high = max(float(np.max(s_heat)), float(np.max(s_qw))) * 2.5
    ax.set_xlim(float(t_min_val) * 0.88, float(t_max_val) * 1.15)
    ax.set_ylim(y_low, y_high)

    # Provide explicit readable ticks within the plotted log range
    x_candidates = [
        t_val for t_val in (4, 6, 10, 15, 20, 30, 40, 60, 100, 200) if t_min_val <= t_val <= t_max_val
    ]
    if len(x_candidates) >= 2:
        ax.set_xticks(x_candidates)
        ax.set_xticklabels([str(v) for v in x_candidates])
    y_candidates = [y_val for y_val in (1, 2, 5, 10, 20, 40, 80, 160) if y_low <= y_val <= y_high]
    if len(y_candidates) >= 2:
        ax.set_yticks(y_candidates)
        ax.set_yticklabels([str(v) for v in y_candidates])

    ax.set_xlabel("Time Step $t$ (log scale)")
    ax.set_ylabel(r"RMS Width $\sigma(t)$ (log scale)")
    ax.set_title(
        f"Log-Log Spreading Scaling ($t \\in [{t_min_val}, {t_max_val}]$): Ballistic Quantum Walk vs. Diffusive Heat Conduction",
        fontsize=11.6,
        pad=10,
    )
    ax.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=8.8)
    ax.grid(True, which="both", alpha=0.25)

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=dpi)

    return fig


def generate_project_02_plots(
    output_dir: str | Path | None = None,
    profile_steps: int = 40,
    scaling_max_steps: int = 60,
    scaling_min_steps: int = 4,
    heat_r: float = 0.25,
    dpi: int = 180,
) -> dict[str, Any]:
    """Run Project 2 simulations, save both high-DPI PNG figures, and return verification metrics.

    Saves:
        - <output_dir>/project_02_heat_vs_qwalk_profiles.png
        - <output_dir>/project_02_spreading_scaling.png
    Defaults to `<repo>/web/assets/`.
    """
    out_dir = _validate_output_dir(output_dir)
    profile_steps = _validate_int("profile_steps", profile_steps, minimum=1)
    scaling_min_steps = _validate_int("scaling_min_steps", scaling_min_steps, minimum=1)
    scaling_max_steps = _validate_int(
        "scaling_max_steps", scaling_max_steps, minimum=scaling_min_steps + 1
    )
    heat_r = _validate_real_scalar("heat_r", heat_r)
    if heat_r <= 0.0 or heat_r > 0.5:
        raise ValueError(f"Parameter 'heat_r' must satisfy 0 < heat_r <= 0.5, got {heat_r}.")
    dpi = _validate_int("dpi", dpi, minimum=50)

    max_steps = max(profile_steps, scaling_max_steps)
    heat_res = simulate_heat_diffusion_1d(
        n_steps=max_steps,
        alpha=heat_r,
        dt=1.0,
        dx=1.0,
        boundary="neumann",
    )
    qw_res = simulate_quantum_walk_1d(n_steps=max_steps, dx=1.0)
    qiskit_check = verify_quantum_walk_against_qiskit(n_sites=8, n_steps=3)

    heat_fit = fit_spreading_exponent(
        heat_res["steps"], heat_res["sigma"], t_min=scaling_min_steps, t_max=scaling_max_steps
    )
    qw_fit = fit_spreading_exponent(
        qw_res["steps"], qw_res["sigma"], t_min=scaling_min_steps, t_max=scaling_max_steps
    )

    out_dir.mkdir(parents=True, exist_ok=True)
    profiles_path = out_dir / "project_02_heat_vs_qwalk_profiles.png"
    scaling_path = out_dir / "project_02_spreading_scaling.png"

    plt = _get_pyplot()
    fig_profiles = plot_profiles(
        heat_res, qw_res, step=profile_steps, save_path=profiles_path, dpi=dpi
    )
    plt.close(fig_profiles)

    fig_scaling = plot_spreading_scaling(
        heat_res,
        qw_res,
        t_min=scaling_min_steps,
        t_max=scaling_max_steps,
        save_path=scaling_path,
        dpi=dpi,
    )
    plt.close(fig_scaling)

    return {
        "profiles_path": profiles_path,
        "scaling_path": scaling_path,
        "heat_results": heat_res,
        "qw_results": qw_res,
        "heat_fit": heat_fit,
        "qw_fit": qw_fit,
        "qiskit_check": qiskit_check,
        "summary": {
            "profile_steps": profile_steps,
            "scaling_window": (scaling_min_steps, scaling_max_steps),
            "heat_r": heat_r,
            "heat_sigma_at_profile": float(heat_res["sigma"][profile_steps]),
            "heat_analytical_sigma_at_profile": float(heat_res["analytical_sigma"][profile_steps]),
            "qw_sigma_at_profile": float(qw_res["sigma"][profile_steps]),
            "heat_max_mass_drift": heat_res["max_mass_drift"],
            "heat_max_variance_drift": heat_res["max_variance_drift"],
            "heat_max_mean_abs": float(np.max(np.abs(heat_res["mean_x"]))),
            "qw_max_prob_drift": qw_res["max_prob_drift"],
            "qw_max_mean_abs": float(np.max(np.abs(qw_res["mean_x"]))),
            "heat_slope": heat_fit["slope"],
            "qw_slope": qw_fit["slope"],
            "qiskit_max_prob_diff": qiskit_check["max_prob_diff"],
            "qiskit_max_amplitude_diff": qiskit_check["max_amplitude_diff"],
        },
    }


def main() -> None:
    """CLI entry point: run simulations, verify Qiskit agreement, and generate Project 2 plots."""
    result = generate_project_02_plots()
    s = result["summary"]
    qk = result["qiskit_check"]
    max_steps = int(result["heat_results"]["n_steps"])

    print("=== Project 2: Discrete-Time Quantum Walk vs. 1D Heat Diffusion ===")
    print(f"Heat diffusion (r = {s['heat_r']:.2f}) at t = {s['profile_steps']} steps:")
    print(f"  RMS spread sigma_heat                 : {s['heat_sigma_at_profile']:.6f} (exact sqrt(2rt) = {s['heat_analytical_sigma_at_profile']:.6f})")
    print(f"  Max |sum(T) - 1| (0..{max_steps} steps)        : {s['heat_max_mass_drift']:.3e}")
    print(f"  Max |var_heat - 2rt| (0..{max_steps} steps)    : {s['heat_max_variance_drift']:.3e}")
    print(f"  Max |mean_x_heat| (symmetry)          : {s['heat_max_mean_abs']:.3e}")
    print(f"Hadamard Quantum Walk at t = {s['profile_steps']} steps:")
    print(f"  RMS spread sigma_QW                   : {s['qw_sigma_at_profile']:.6f}")
    print(f"  Max |sum(P) - 1| (0..{max_steps} steps)        : {s['qw_max_prob_drift']:.3e}")
    print(f"  Max |mean_x_QW| (symmetry)            : {s['qw_max_mean_abs']:.3e}")
    print(f"Power-law scaling fits over t in [{s['scaling_window'][0]}, {s['scaling_window'][1]}]:")
    print(f"  Heat diffusion log-log slope          : {s['heat_slope']:.6f} (theory = 0.500)")
    print(f"  Quantum walk log-log slope            : {s['qw_slope']:.6f} (theory -> 1.000)")
    print(
        f"Qiskit {qk['n_total_qubits']}-qubit cross-check "
        f"(n_sites={qk['n_sites']}, n_steps={qk['n_steps']}):"
    )
    print(f"  Max |P_Qiskit - P_NumPy|              : {s['qiskit_max_prob_diff']:.3e}")
    print(f"  Max |psi_Qiskit - psi_NumPy|          : {s['qiskit_max_amplitude_diff']:.3e}")
    print("Saved plots:")
    print(f"  {result['profiles_path']}")
    print(f"  {result['scaling_path']}")


if __name__ == "__main__":
    main()
