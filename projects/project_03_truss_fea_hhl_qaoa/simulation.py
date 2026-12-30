"""Project 3: Toy 2-Bar Truss FEA via HHL/VQE/VQLS & Discrete Sizing via QAOA.

Clean-room textbook mechanical engineering simulations bridging continuum static
structural analysis (K * u = f, Minimum Total Potential Energy Pi(u), and discrete
catalog bar cross-section sizing) to three quantum algorithms implemented in Qiskit:

1. Part A — Exact 4-Qubit HHL Linear Solver (K * u = f):
   Solves the canonical 2-DOF truss stiffness matrix K = [[3, -1], [-1, 3]]
   (eigenvalues lambda_1 = 2, lambda_2 = 4, condition number kappa = 2) under
   load f = [1, 0]^T using 1 system qubit, 2 QPE clock qubits tuned with
   t_0 = pi / 4 so lambda_1 = 2 and lambda_2 = 4 resolve cleanly onto |01> and |10>,
   and 1 ancilla qubit rotated by R_Y(2 * arcsin(C / lambda_j)) with C = 2,
   followed by uncomputed QPE. Verifies post-selected ancilla |1> probability
   P_succ = 0.625 (62.5%), normalized solution state |u> = [3, 1]^T / sqrt(10)
   (P(0) = 0.90, P(1) = 0.10, fidelity > 0.9999), StatevectorSampler shot
   convergence, and O(1 / kappa^2) condition-number post-selection scaling.

2. Part B — Exact Qiskit VQE & VQLS Potential Energy Minimization:
   Decomposes K = 3*I - X as a SparsePauliOp, evaluates the Rayleigh quotient
   E(theta) = <psi(theta)|K|psi(theta)> = 3 - sin(theta) on |psi(theta)> = R_Y(theta)|0>
   via both Qiskit Statevector and Hadamard-rotated Pauli-X readout, and optimizes
   theta* = pi / 2 (|+>, lambda_min = 2.0). Extends to explicit VQLS scalar-norm
   minimization of Pi(theta, s) = 0.5 * s^2 * <psi|K|psi> - s * <f_vec|psi>,
   recovering u* = [0.375, 0.125]^T and Pi(u*) = -0.1875.

3. Part C — QAOA Discrete 2-Bar Truss Sizing vs. Classical Exact Enumeration:
   Minimizes C(x_1, x_2) = x_1 + 2*x_2 + 4*(x_1 + x_2 - 1)^2 = 4 - 3*x_1 - 2*x_2 + 8*x_1*x_2
   over binary bar selections x_1, x_2 in {0, 1} (exact costs: 00->4, 10->1,
   01->2, 11->7; unique optimum |10>). Maps to exact Ising Hamiltonian
   H_C = 3.5*I - 0.5*Z_1 - 1.0*Z_2 + 2.0*Z_1*Z_2 (diagonal [4, 2, 1, 7]) and
   runs Qiskit QAOA circuits at depth p = 1 and p = 2, comparing optimal design
   probability P(|10>) against the 25% uniform random baseline and exact shots.

Physics Integrity Note:
All outputs from this module are exact numerical simulations (NumPy, SciPy, and
Qiskit Statevector / StatevectorSampler), distinct from conceptual Google Flow
clips. On NISQ hardware, HHL faces QRAM input-loading, O(kappa^2) post-selection,
and full-vector readout bottlenecks, while VQE/QAOA face O(1/epsilon^2) shot
noise and connectivity/barren-plateau limits relative to classical sparse AMG-PCG
and Branch-and-Bound MILP solvers.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any

import numpy as np
from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister
from qiskit.circuit.library import RYGate, StatePreparation, UnitaryGate
from qiskit.primitives import StatevectorSampler
from qiskit.quantum_info import SparsePauliOp, Statevector, state_fidelity
from scipy.linalg import eigh, expm
from scipy.optimize import minimize

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_ASSETS_DIR = REPO_ROOT / "web" / "assets"
DEFAULT_HHL_VQE_PLOT_NAME = "project_03_hhl_vqe_truss.png"
DEFAULT_QAOA_PLOT_NAME = "project_03_qaoa_truss_sizing.png"

CANONICAL_K = np.array([[3.0, -1.0], [-1.0, 3.0]], dtype=float)
CANONICAL_F = np.array([1.0, 0.0], dtype=float)


def _validate_real_scalar(name: str, val: Any) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float, np.integer, np.floating)):
        raise TypeError(f"Parameter '{name}' must be a real number, got {val!r}.")
    fval = float(val)
    if not math.isfinite(fval):
        raise ValueError(f"Parameter '{name}' must be finite, got {val}.")
    return fval


def _validate_int(name: str, val: Any, minimum: int = 1) -> int:
    if isinstance(val, bool) or not isinstance(val, (int, np.integer)):
        raise TypeError(f"Parameter '{name}' must be an integer >= {minimum}, got {val!r}.")
    ival = int(val)
    if ival < minimum:
        raise ValueError(f"Parameter '{name}' must be >= {minimum}, got {ival}.")
    return ival


def _validate_binary_bit(name: str, val: Any) -> int:
    if isinstance(val, bool) or not isinstance(val, (int, np.integer)):
        raise TypeError(f"Binary design variable '{name}' must be integer 0 or 1, got {val!r}.")
    ival = int(val)
    if ival not in (0, 1):
        raise ValueError(f"Binary design variable '{name}' must be 0 or 1, got {ival}.")
    return ival


def _validate_output_dir(output_dir: Any) -> Path:
    if output_dir is None:
        return DEFAULT_ASSETS_DIR
    if isinstance(output_dir, (str, Path)):
        return Path(output_dir)
    raise TypeError(
        f"Parameter 'output_dir' must be a str, Path, or None, got {type(output_dir).__name__}."
    )


def _validate_nested_real_sequences(name: str, obj: Any) -> None:
    """Recursively reject booleans and non-numeric items inside Python lists/tuples before np.asarray."""
    if isinstance(obj, (list, tuple)):
        for item in obj:
            _validate_nested_real_sequences(name, item)
    elif isinstance(obj, np.ndarray):
        if obj.dtype == np.bool_:
            raise TypeError(f"Parameter '{name}' must contain real numbers, not booleans.")
    else:
        _validate_real_scalar(name, obj)


def _validate_real_sequence(name: str, values: Any, minimum_len: int = 1) -> np.ndarray:
    if isinstance(values, (str, bytes, dict, bool)):
        raise TypeError(
            f"Parameter '{name}' must be a 1D sequence of real numbers, got {type(values).__name__}."
        )
    if not isinstance(values, (list, tuple, np.ndarray)):
        raise TypeError(
            f"Parameter '{name}' must be a list, tuple, or ndarray, got {type(values).__name__}."
        )
    if isinstance(values, (list, tuple)):
        _validate_nested_real_sequences(name, values)
    raw = np.asarray(values)
    if raw.ndim != 1:
        raise ValueError(f"Parameter '{name}' must be 1D, got shape {raw.shape}.")
    if raw.size < minimum_len:
        raise ValueError(
            f"Parameter '{name}' must contain at least {minimum_len} element(s), got {raw.size}."
        )
    if raw.dtype == np.bool_:
        raise TypeError(f"Parameter '{name}' must contain real numbers, not booleans.")
    if raw.dtype == object:
        arr = np.array([_validate_real_scalar(f"{name}[]", item) for item in raw.tolist()], dtype=float)
    elif np.issubdtype(raw.dtype, np.integer) or np.issubdtype(raw.dtype, np.floating):
        arr = raw.astype(float, copy=True)
    else:
        raise TypeError(f"Parameter '{name}' must contain real numbers, got dtype {raw.dtype}.")
    if not np.all(np.isfinite(arr)):
        raise ValueError(f"Parameter '{name}' must contain only finite numbers.")
    return arr


def _validate_int_sequence(name: str, values: Any, minimum_val: int = 1, minimum_len: int = 1) -> list[int]:
    if isinstance(values, (str, bytes, dict, bool)):
        raise TypeError(
            f"Parameter '{name}' must be a 1D sequence of integers, got {type(values).__name__}."
        )
    if not isinstance(values, (list, tuple, np.ndarray)):
        raise TypeError(
            f"Parameter '{name}' must be a list, tuple, or ndarray, got {type(values).__name__}."
        )
    if isinstance(values, np.ndarray):
        if values.ndim != 1:
            raise ValueError(f"Parameter '{name}' must be 1D, got shape {values.shape}.")
        if values.dtype == np.bool_:
            raise TypeError(f"Parameter '{name}' must contain integers, not booleans.")
        items = values.tolist()
    else:
        items = list(values)
        if any(isinstance(item, (list, tuple, np.ndarray)) for item in items):
            raise ValueError(f"Parameter '{name}' must be 1D, got nested sequence.")
    if len(items) < minimum_len:
        raise ValueError(
            f"Parameter '{name}' must contain at least {minimum_len} element(s), got {len(items)}."
        )
    return [_validate_int(f"{name}[{idx}]", item, minimum=minimum_val) for idx, item in enumerate(items)]


def _validate_stiffness_matrix(stiffness_matrix: Any) -> np.ndarray:
    """Validate a 2x2 real symmetric positive-definite stiffness matrix."""
    if stiffness_matrix is None:
        return CANONICAL_K.copy()
    if isinstance(stiffness_matrix, (str, bytes, dict, bool)) or not isinstance(
        stiffness_matrix, (list, tuple, np.ndarray)
    ):
        raise TypeError(
            f"Parameter 'stiffness_matrix' must be a 2x2 numeric array-like or None, "
            f"got {type(stiffness_matrix).__name__}."
        )
    if isinstance(stiffness_matrix, (list, tuple)):
        _validate_nested_real_sequences("stiffness_matrix", stiffness_matrix)
    raw = np.asarray(stiffness_matrix)
    if raw.dtype == np.bool_:
        raise TypeError("Parameter 'stiffness_matrix' must contain real numbers, not booleans.")
    if raw.ndim != 2 or raw.shape != (2, 2):
        raise ValueError(
            f"Parameter 'stiffness_matrix' must have shape (2, 2), got {raw.shape}."
        )
    if raw.dtype == object:
        rows = [
            [_validate_real_scalar("stiffness_matrix[][]", item) for item in row]
            for row in raw.tolist()
        ]
        mat = np.array(rows, dtype=float)
    elif np.issubdtype(raw.dtype, np.integer) or np.issubdtype(raw.dtype, np.floating):
        mat = raw.astype(float, copy=True)
    else:
        raise TypeError(
            f"Parameter 'stiffness_matrix' must contain real numbers, got dtype {raw.dtype}."
        )
    if not np.all(np.isfinite(mat)):
        raise ValueError("Parameter 'stiffness_matrix' must contain only finite entries.")
    if not np.allclose(mat, mat.T, atol=1e-12):
        raise ValueError("Parameter 'stiffness_matrix' must be symmetric (K == K^T).")
    mat = 0.5 * (mat + mat.T)
    eigvals = np.linalg.eigvalsh(mat)
    if float(eigvals[0]) <= 0.0:
        raise ValueError(
            f"Parameter 'stiffness_matrix' must be strictly positive-definite (lambda_min > 0), "
            f"got eigenvalues {eigvals.tolist()}."
        )
    return mat


def _validate_load_vector(load_vector: Any) -> np.ndarray:
    """Validate a 2-element real finite non-zero load vector."""
    if load_vector is None:
        return CANONICAL_F.copy()
    arr = _validate_real_sequence("load_vector", load_vector, minimum_len=2)
    if arr.shape != (2,):
        raise ValueError(f"Parameter 'load_vector' must have shape (2,), got {arr.shape}.")
    if float(np.linalg.norm(arr)) <= 0.0:
        raise ValueError("Parameter 'load_vector' must be non-zero (||f|| > 0).")
    return arr


def _get_pyplot():
    """Lazily import matplotlib.pyplot, configuring headless Agg when no GUI backend is active."""
    import matplotlib

    if "matplotlib.pyplot" not in sys.modules:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    return plt


def _canonicalize_eigenvector_signs(evecs: np.ndarray) -> np.ndarray:
    """Fix deterministic sign convention for orthonormal eigenvector columns."""
    fixed = evecs.copy()
    for col in range(fixed.shape[1]):
        for row in range(fixed.shape[0]):
            if abs(fixed[row, col]) > 1e-12:
                if fixed[row, col] < 0.0:
                    fixed[:, col] *= -1.0
                break
    return fixed


# ==============================================================================
# Canonical Classical Truss FEA Baseline
# ==============================================================================


def solve_truss_fea_classical(
    stiffness_matrix: Any = None,
    load_vector: Any = None,
) -> dict[str, Any]:
    """Solve static 2-DOF truss equilibrium K * u = f and modal spectrum exactly.

    Default system:
        K = [[3, -1], [-1, 3]],  f = [1, 0]^T
        lambda_1 = 2, v_1 = [1, 1]^T / sqrt(2)
        lambda_2 = 4, v_2 = [1, -1]^T / sqrt(2)
        kappa = 2.0, u* = [3/8, 1/8]^T = [0.375, 0.125]^T
        Pi(u*) = 0.5 * u*^T K u* - f^T u* = -3/16 = -0.1875
        |u> = u* / ||u*|| = [3, 1]^T / sqrt(10), P(0) = 0.90, P(1) = 0.10.
    """
    k_mat = _validate_stiffness_matrix(stiffness_matrix)
    f_vec = _validate_load_vector(load_vector)

    eigvals, eigvecs = eigh(k_mat)
    eigvecs = _canonicalize_eigenvector_signs(eigvecs)
    kappa = float(eigvals[-1] / eigvals[0])

    u_exact = np.linalg.solve(k_mat, f_vec)
    u_norm = float(np.linalg.norm(u_exact))
    u_state = u_exact / u_norm
    probs = u_state**2

    strain_energy = 0.5 * float(u_exact @ k_mat @ u_exact)
    external_work = -float(f_vec @ u_exact)
    potential_energy = strain_energy + external_work
    residual_norm = float(np.linalg.norm(k_mat @ u_exact - f_vec))

    return {
        "stiffness_matrix": k_mat,
        "load_vector": f_vec,
        "eigenvalues": eigvals,
        "eigenvectors": eigvecs,
        "condition_number": kappa,
        "displacement": u_exact,
        "displacement_norm": u_norm,
        "normalized_state": u_state.astype(np.complex128),
        "state_probabilities": probs,
        "strain_energy": strain_energy,
        "external_work": external_work,
        "potential_energy": potential_energy,
        "residual_norm": residual_norm,
    }


# ==============================================================================
# Part A: Exact 4-Qubit Qiskit HHL Solver + Shot & Kappa Scaling
# ==============================================================================


def build_hhl_2dof_circuit(
    stiffness_matrix: Any = None,
    load_vector: Any = None,
    constant_c: float | None = None,
    evolution_time: float | None = None,
    include_measurements: bool = False,
) -> QuantumCircuit:
    """Build the 4-qubit Qiskit HHL circuit for a 2-DOF truss stiffness matrix.

    Register layout (4 qubits total):
        - sys (1 qubit): encodes nodal displacement components |0>, |1>.
        - clock (2 qubits): QPE phase register [c0, c1] resolving eigenvalues
          lambda_1 = 2 -> |01> and lambda_2 = 4 -> |10> when t_0 = pi / 4.
        - anc (1 qubit): inversion ancilla rotated by R_Y(2 * arcsin(C / lambda_j)).

    After QPE uncomputation, post-selecting on anc == |1> projects the system
    register onto |u> proportional to K^{-1} |f>.
    """
    if not isinstance(include_measurements, bool):
        raise TypeError(
            f"Parameter 'include_measurements' must be a bool, got {include_measurements!r}."
        )
    k_mat = _validate_stiffness_matrix(stiffness_matrix)
    f_vec = _validate_load_vector(load_vector)
    eigvals = np.linalg.eigvalsh(k_mat)
    lambda_min = float(eigvals[0])
    lambda_max = float(eigvals[-1])

    if constant_c is None:
        c_val = lambda_min
    else:
        c_val = _validate_real_scalar("constant_c", constant_c)
        if c_val <= 0.0 or c_val > lambda_min + 1e-12:
            raise ValueError(
                f"HHL constant_c must satisfy 0 < C <= lambda_min ({lambda_min:.6g}), got {c_val}."
            )
        c_val = min(c_val, lambda_min)

    if evolution_time is None:
        t0 = math.pi / (2.0 * lambda_min)
    else:
        t0 = _validate_real_scalar("evolution_time", evolution_time)
        if t0 <= 0.0:
            raise ValueError(f"Parameter 'evolution_time' must be strictly positive, got {t0}.")

    sys_reg = QuantumRegister(1, "sys")
    clock_reg = QuantumRegister(2, "clock")
    anc_reg = QuantumRegister(1, "anc")
    qc = QuantumCircuit(sys_reg, clock_reg, anc_reg, name="HHL_2DOF_Truss")

    # 1. Load normalized force state |f> onto system qubit
    f_norm = f_vec / float(np.linalg.norm(f_vec))
    if abs(f_norm[1]) > 1e-14:
        prep = StatePreparation(f_norm.astype(np.complex128))
        qc.append(prep, [sys_reg[0]])
    elif f_norm[0] < 0.0:
        # Preserve explicit -|0> sign when f points along -e_0 (StatePreparation drops global pi)
        qc.ry(2.0 * math.pi, sys_reg[0])

    # 2. Stage 1 — Quantum Phase Estimation (QPE)
    qc.h(clock_reg)
    u1 = UnitaryGate(expm(1j * k_mat * t0), label="exp(iKt)")
    u2 = UnitaryGate(expm(1j * k_mat * 2.0 * t0), label="exp(iK2t)")
    qc.append(u1.control(1), [clock_reg[0], sys_reg[0]])
    qc.append(u2.control(1), [clock_reg[1], sys_reg[0]])

    # 2-qubit inverse QFT mapping 4 * phi = 1 -> |01>, 4 * phi = 2 -> |10>
    qc.swap(clock_reg[0], clock_reg[1])
    qc.h(clock_reg[0])
    qc.cp(-0.5 * math.pi, clock_reg[0], clock_reg[1])
    qc.h(clock_reg[1])

    # 3. Stage 2 — Controlled Ancilla Rotation by 2 * arcsin(C / lambda_j)
    # Clock bitstring in [clock[1], clock[0]]: k = 1 -> '01', k = 2 -> '10', k = 3 -> '11'
    clock_states = [("01", 1), ("10", 2)]
    if not np.isclose(lambda_max / lambda_min, 2.0, atol=1e-9):
        clock_states.append(("11", 3))

    for ctrl_bits, k_idx in clock_states:
        lambda_est = (2.0 * math.pi * k_idx) / (4.0 * t0)
        ratio = min(1.0, c_val / lambda_est)
        theta_rot = 2.0 * math.asin(ratio)
        qc.append(
            RYGate(theta_rot).control(2, ctrl_state=ctrl_bits),
            [clock_reg[0], clock_reg[1], anc_reg[0]],
        )

    # 4. Stage 3 — Uncompute QPE cleanly back to |00>_clock
    qc.h(clock_reg[1])
    qc.cp(0.5 * math.pi, clock_reg[0], clock_reg[1])
    qc.h(clock_reg[0])
    qc.swap(clock_reg[0], clock_reg[1])

    u1_inv = UnitaryGate(expm(-1j * k_mat * t0), label="exp(-iKt)")
    u2_inv = UnitaryGate(expm(-1j * k_mat * 2.0 * t0), label="exp(-iK2t)")
    qc.append(u2_inv.control(1), [clock_reg[1], sys_reg[0]])
    qc.append(u1_inv.control(1), [clock_reg[0], sys_reg[0]])
    qc.h(clock_reg)

    if include_measurements:
        c_sys = ClassicalRegister(1, "c_sys")
        c_anc = ClassicalRegister(1, "c_anc")
        qc.add_register(c_sys, c_anc)
        qc.measure(sys_reg[0], c_sys[0])
        qc.measure(anc_reg[0], c_anc[0])

    return qc


def solve_truss_hhl(
    stiffness_matrix: Any = None,
    load_vector: Any = None,
    constant_c: float | None = None,
    shots: int = 20000,
    seed: int = 42,
) -> dict[str, Any]:
    """Run exact Qiskit Statevector & StatevectorSampler verification of 4-qubit HHL."""
    shots_val = _validate_int("shots", shots, minimum=1)
    seed_val = _validate_int("seed", seed, minimum=0)

    classical = solve_truss_fea_classical(stiffness_matrix, load_vector)
    k_mat = classical["stiffness_matrix"]
    f_vec = classical["load_vector"]
    lambda_min = float(classical["eigenvalues"][0])
    c_val = lambda_min if constant_c is None else _validate_real_scalar("constant_c", constant_c)

    qc_sv = build_hhl_2dof_circuit(
        stiffness_matrix=k_mat,
        load_vector=f_vec,
        constant_c=c_val,
        include_measurements=False,
    )
    qc_meas = build_hhl_2dof_circuit(
        stiffness_matrix=k_mat,
        load_vector=f_vec,
        constant_c=c_val,
        include_measurements=True,
    )
    c_val = min(c_val, lambda_min)

    sv = Statevector.from_instruction(qc_sv)
    # Qiskit qubit order in bitstring: anc (idx 3), clock[1] (idx 2), clock[0] (idx 1), sys (idx 0)
    post_unnorm = np.zeros(2, dtype=np.complex128)
    clock_uncompute_leakage = 0.0
    for idx, amp in enumerate(sv.data):
        bits = format(idx, "04b")
        anc_bit = bits[0]
        clock_bits = bits[1:3]
        sys_bit = int(bits[3])
        if anc_bit == "1":
            if clock_bits == "00":
                post_unnorm[sys_bit] = amp
            else:
                clock_uncompute_leakage += abs(amp) ** 2

    p_success = float(np.sum(np.abs(post_unnorm) ** 2))
    if p_success <= 0.0:
        raise RuntimeError("HHL post-selected ancilla |1> branch has zero probability.")

    hhl_statevector = post_unnorm / math.sqrt(p_success)
    statevector_probs = np.abs(hhl_statevector) ** 2
    fidelity = float(state_fidelity(hhl_statevector, classical["normalized_state"]))

    # Scale recovered physical displacement vector: |1>_anc branch encodes (C / ||f||) * u*
    f_norm_val = float(np.linalg.norm(f_vec))
    displacement_recovered = np.real(post_unnorm) * (f_norm_val / c_val)
    displacement_error = float(np.linalg.norm(displacement_recovered - classical["displacement"]))

    # Analytical modal post-selection probability for verification
    evecs = classical["eigenvectors"]
    eigvals = classical["eigenvalues"]
    beta = evecs.T @ (f_vec / f_norm_val)
    analytical_p_success = float(np.sum((beta**2) * ((c_val / eigvals) ** 2)))

    # Qiskit StatevectorSampler finite-shot run
    sampler = StatevectorSampler(seed=seed_val)
    pub_res = sampler.run([qc_meas], shots=shots_val).result()[0]
    anc_bits_list = pub_res.data.c_anc.get_bitstrings()
    sys_bits_list = pub_res.data.c_sys.get_bitstrings()

    n_succ = 0
    n_sys0_succ = 0
    n_sys1_succ = 0
    for a_bit, s_bit in zip(anc_bits_list, sys_bits_list):
        if a_bit == "1":
            n_succ += 1
            if s_bit == "0":
                n_sys0_succ += 1
            else:
                n_sys1_succ += 1

    sampler_p_success = n_succ / shots_val
    sampler_probs = (
        np.array([n_sys0_succ / n_succ, n_sys1_succ / n_succ], dtype=float)
        if n_succ > 0
        else np.array([math.nan, math.nan], dtype=float)
    )

    return {
        "circuit": qc_sv,
        "measured_circuit": qc_meas,
        "classical": classical,
        "constant_c": c_val,
        "statevector": sv,
        "post_selected_unnorm": post_unnorm,
        "hhl_statevector": hhl_statevector,
        "statevector_probs": statevector_probs,
        "p_success": p_success,
        "analytical_p_success": analytical_p_success,
        "clock_uncompute_leakage": float(clock_uncompute_leakage),
        "fidelity": fidelity,
        "displacement_recovered": displacement_recovered,
        "displacement_error": displacement_error,
        "shots": shots_val,
        "seed": seed_val,
        "sampler_n_success": n_succ,
        "sampler_p_success": sampler_p_success,
        "sampler_probs": sampler_probs,
    }


def simulate_hhl_shot_convergence(
    shot_counts: Any = (200, 1000, 4000, 16000, 64000),
    stiffness_matrix: Any = None,
    load_vector: Any = None,
    constant_c: float | None = None,
    seed: int = 42,
) -> dict[str, Any]:
    """Measure Qiskit StatevectorSampler HHL convergence across increasing shot counts."""
    counts_list = _validate_int_sequence("shot_counts", shot_counts, minimum_val=1, minimum_len=1)
    seed_val = _validate_int("seed", seed, minimum=0)

    classical = solve_truss_fea_classical(stiffness_matrix, load_vector)
    exact_probs = classical["state_probabilities"]

    qc_meas = build_hhl_2dof_circuit(
        stiffness_matrix=classical["stiffness_matrix"],
        load_vector=classical["load_vector"],
        constant_c=constant_c,
        include_measurements=True,
    )

    p0_ests: list[float] = []
    p1_ests: list[float] = []
    p_succ_ests: list[float] = []
    p0_abs_errors: list[float] = []
    p0_std_errs: list[float] = []

    for idx, n_shots in enumerate(counts_list):
        sampler = StatevectorSampler(seed=seed_val + idx)
        pub_res = sampler.run([qc_meas], shots=n_shots).result()[0]
        anc_bits = pub_res.data.c_anc.get_bitstrings()
        sys_bits = pub_res.data.c_sys.get_bitstrings()

        n_succ = sum(1 for a in anc_bits if a == "1")
        n_0 = sum(1 for a, s in zip(anc_bits, sys_bits) if a == "1" and s == "0")
        p_succ = n_succ / n_shots
        if n_succ > 0:
            p0 = n_0 / n_succ
            p1 = 1.0 - p0
            std_err = math.sqrt(max(p0 * (1.0 - p0), 0.0) / n_succ)
        else:
            p0 = math.nan
            p1 = math.nan
            std_err = math.nan

        p_succ_ests.append(p_succ)
        p0_ests.append(p0)
        p1_ests.append(p1)
        p0_abs_errors.append(abs(p0 - float(exact_probs[0])) if math.isfinite(p0) else math.nan)
        p0_std_errs.append(std_err)

    return {
        "shot_counts": np.array(counts_list, dtype=int),
        "exact_probs": exact_probs,
        "p_succ_est": np.array(p_succ_ests, dtype=float),
        "p0_est": np.array(p0_ests, dtype=float),
        "p1_est": np.array(p1_ests, dtype=float),
        "p0_abs_error": np.array(p0_abs_errors, dtype=float),
        "p0_std_err": np.array(p0_std_errs, dtype=float),
    }


def analyze_hhl_condition_number_scaling(
    kappa_values: Any = (2.0, 5.0, 10.0, 25.0, 50.0, 100.0, 500.0, 1000.0, 10000.0),
    target_epsilon: float = 0.01,
) -> dict[str, Any]:
    """Quantify O(1 / kappa^2) HHL post-selection suppression and O(kappa^2) shot overhead.

    Constructs the 2-DOF truss stiffness spectrum lambda_1 = 2, lambda_2 = 2 * kappa
    (identical to canonical K at kappa = 2) with HHL constant C = lambda_1 = 2:
        - Worst-case stiff-mode load (f = v_2): P_succ(kappa) = (C / lambda_2)^2 = 1 / kappa^2.
        - Equal-modal load (f = [1, 0]^T): P_succ_equal(kappa) = 0.5 * (1 + 1 / kappa^2),
          yet stiff-mode component weight still decays as 1 / kappa^2.
        - Required total shots for worst-case readout precision epsilon:
          N_shots(kappa) = kappa^2 / epsilon^2.
    """
    kappas = _validate_real_sequence("kappa_values", kappa_values, minimum_len=2)
    if np.any(kappas < 1.0):
        raise ValueError("All condition numbers in 'kappa_values' must satisfy kappa >= 1.0.")
    if float(np.ptp(kappas)) <= 0.0:
        raise ValueError(
            "Parameter 'kappa_values' must contain at least two distinct condition numbers."
        )
    eps = _validate_real_scalar("target_epsilon", target_epsilon)
    if eps <= 0.0 or eps >= 1.0:
        raise ValueError(f"Parameter 'target_epsilon' must lie in (0, 1), got {eps}.")

    p_succ_worst = 1.0 / (kappas**2)
    p_succ_equal = 0.5 * (1.0 + 1.0 / (kappas**2))
    expected_repeats_worst = kappas**2
    required_shots_worst = (kappas**2) / (eps**2)

    log_k = np.log10(kappas)
    log_p = np.log10(p_succ_worst)
    slope, intercept = np.polyfit(log_k, log_p, 1)

    return {
        "kappa_values": kappas,
        "target_epsilon": eps,
        "p_succ_worst": p_succ_worst,
        "p_succ_equal_modal": p_succ_equal,
        "expected_repeats_worst": expected_repeats_worst,
        "required_shots_worst": required_shots_worst,
        "log_log_slope": float(slope),
        "log_log_intercept": float(intercept),
    }


# ==============================================================================
# Part B: Exact Qiskit VQE & VQLS Potential Energy Minimization
# ==============================================================================


def build_stiffness_pauli_operator(
    stiffness_matrix: Any = None,
) -> tuple[SparsePauliOp, dict[str, float]]:
    """Decompose a 2x2 real symmetric stiffness matrix K into {I, X, Z} Pauli operators.

    For canonical K = [[3, -1], [-1, 3]]: K = 3.0 * I - 1.0 * X.
    """
    k_mat = _validate_stiffness_matrix(stiffness_matrix)
    c_i = 0.5 * float(k_mat[0, 0] + k_mat[1, 1])
    c_z = 0.5 * float(k_mat[0, 0] - k_mat[1, 1])
    c_x = float(k_mat[0, 1])

    labels: list[str] = []
    coeffs: list[float] = []
    for label, coeff in (("I", c_i), ("X", c_x), ("Z", c_z)):
        if abs(coeff) > 1e-15 or label in ("I", "X"):
            labels.append(label)
            coeffs.append(coeff)

    pauli_op = SparsePauliOp(labels, coeffs).simplify()
    if not np.allclose(np.real(pauli_op.to_matrix()), k_mat, atol=1e-13):
        raise RuntimeError("Pauli decomposition failed matrix reconstruction check.")

    return pauli_op, {"I": c_i, "X": c_x, "Z": c_z}


def evaluate_vqe_energy(
    theta: float,
    stiffness_matrix: Any = None,
    shots: int | None = None,
    seed: int = 42,
) -> dict[str, Any]:
    """Evaluate E(theta) = <psi(theta)|K|psi(theta)> on |psi(theta)> = R_Y(theta)|0>.

    Cross-checks Qiskit Statevector expectation against explicit Hadamard-rotated
    Pauli-X readout (<X> = P_H(0) - P_H(1)) and optional finite-shot StatevectorSampler.
    """
    theta_val = _validate_real_scalar("theta", theta)
    seed_val = _validate_int("seed", seed, minimum=0)
    shots_val = None if shots is None else _validate_int("shots", shots, minimum=1)

    k_mat = _validate_stiffness_matrix(stiffness_matrix)
    pauli_op, coeffs = build_stiffness_pauli_operator(k_mat)

    # Ansatz circuit |psi(theta)> = R_Y(theta)|0>
    qc_ansatz = QuantumCircuit(1, name="VQE_Ansatz")
    qc_ansatz.ry(theta_val, 0)
    sv = Statevector.from_instruction(qc_ansatz)
    energy_sv = float(np.real(sv.expectation_value(pauli_op)))

    # Explicit Pauli-X readout via Hadamard rotation (and Z readout directly)
    qc_x = QuantumCircuit(1, name="VQE_PauliX_Readout")
    qc_x.ry(theta_val, 0)
    qc_x.h(0)
    sv_x = Statevector.from_instruction(qc_x)
    probs_x = sv_x.probabilities()
    exp_x_readout = float(probs_x[0] - probs_x[1])

    probs_z = sv.probabilities()
    exp_z_readout = float(probs_z[0] - probs_z[1])

    energy_readout = coeffs["I"] + coeffs["X"] * exp_x_readout + coeffs["Z"] * exp_z_readout
    energy_analytic = coeffs["I"] + coeffs["X"] * math.sin(theta_val) + coeffs["Z"] * math.cos(theta_val)

    sampler_energy = None
    sampler_exp_x = None
    if shots_val is not None:
        sampler = StatevectorSampler(seed=seed_val)
        qc_x_meas = qc_x.copy()
        qc_x_meas.measure_all()
        counts_x = sampler.run([qc_x_meas], shots=shots_val).result()[0].data.meas.get_counts()
        sampler_exp_x = (counts_x.get("0", 0) - counts_x.get("1", 0)) / shots_val

        if abs(coeffs["Z"]) > 1e-15:
            qc_z_meas = qc_ansatz.copy()
            qc_z_meas.measure_all()
            counts_z = (
                StatevectorSampler(seed=seed_val + 1)
                .run([qc_z_meas], shots=shots_val)
                .result()[0]
                .data.meas.get_counts()
            )
            sampler_exp_z = (counts_z.get("0", 0) - counts_z.get("1", 0)) / shots_val
        else:
            sampler_exp_z = 0.0

        sampler_energy = coeffs["I"] + coeffs["X"] * sampler_exp_x + coeffs["Z"] * sampler_exp_z

    return {
        "theta": theta_val,
        "statevector": sv.data,
        "energy_statevector": energy_sv,
        "energy_h_readout": energy_readout,
        "energy_analytic": energy_analytic,
        "exp_x_readout": exp_x_readout,
        "sampler_energy": sampler_energy,
        "sampler_exp_x": sampler_exp_x,
        "pauli_coeffs": coeffs,
    }


def solve_truss_vqe(
    stiffness_matrix: Any = None,
    theta_init: float = 0.0,
    n_sweep: int = 181,
    shots: int | None = 10000,
    seed: int = 42,
) -> dict[str, Any]:
    """Minimize Rayleigh quotient E(theta) = <psi(theta)|K|psi(theta)> via Qiskit + BFGS."""
    theta0 = _validate_real_scalar("theta_init", theta_init)
    n_sweep_val = _validate_int("n_sweep", n_sweep, minimum=3)
    shots_val = None if shots is None else _validate_int("shots", shots, minimum=1)
    seed_val = _validate_int("seed", seed, minimum=0)

    k_mat = _validate_stiffness_matrix(stiffness_matrix)
    pauli_op, coeffs = build_stiffness_pauli_operator(k_mat)
    eigvals, eigvecs = eigh(k_mat)
    eigvecs = _canonicalize_eigenvector_signs(eigvecs)

    sweep_thetas = np.linspace(0.0, 2.0 * math.pi, n_sweep_val)
    sweep_energies_sv = np.array(
        [evaluate_vqe_energy(float(th), stiffness_matrix=k_mat)["energy_statevector"] for th in sweep_thetas],
        dtype=float,
    )
    sweep_energies_readout = np.array(
        [evaluate_vqe_energy(float(th), stiffness_matrix=k_mat)["energy_h_readout"] for th in sweep_thetas],
        dtype=float,
    )

    def _obj(x: np.ndarray) -> float:
        qc = QuantumCircuit(1)
        qc.ry(float(x[0]), 0)
        sv = Statevector.from_instruction(qc)
        return float(np.real(sv.expectation_value(pauli_op)))

    theta_history = [theta0]
    energy_history = [_obj(np.array([theta0]))]

    def _cb(xk: np.ndarray) -> None:
        theta_history.append(float(xk[0]))
        energy_history.append(_obj(xk))

    opt_res = minimize(_obj, np.array([theta0]), method="BFGS", callback=_cb, options={"gtol": 1e-10})
    sweep_min_idx = int(np.argmin(sweep_energies_sv))
    if float(opt_res.fun) > float(sweep_energies_sv[sweep_min_idx]) + 1e-9:
        warm_theta = float(sweep_thetas[sweep_min_idx])
        theta_history.append(warm_theta)
        energy_history.append(_obj(np.array([warm_theta])))
        opt_res = minimize(
            _obj, np.array([warm_theta]), method="BFGS", callback=_cb, options={"gtol": 1e-10}
        )
    theta_opt = float(opt_res.x[0] % (2.0 * math.pi))

    eval_opt = evaluate_vqe_energy(
        theta_opt,
        stiffness_matrix=k_mat,
        shots=shots_val,
        seed=seed_val,
    )

    return {
        "pauli_operator": pauli_op,
        "pauli_coeffs": coeffs,
        "lambda_min_exact": float(eigvals[0]),
        "ground_mode_exact": eigvecs[:, 0],
        "sweep_thetas": sweep_thetas,
        "sweep_energies_sv": sweep_energies_sv,
        "sweep_energies_readout": sweep_energies_readout,
        "theta_history": np.array(theta_history, dtype=float),
        "energy_history": np.array(energy_history, dtype=float),
        "theta_opt": theta_opt,
        "energy_opt": eval_opt["energy_statevector"],
        "energy_opt_h_readout": eval_opt["energy_h_readout"],
        "sampler_energy_opt": eval_opt["sampler_energy"],
        "statevector_opt": eval_opt["statevector"],
        "ground_fidelity": float(state_fidelity(eval_opt["statevector"], eigvecs[:, 0])),
        "n_iterations": len(theta_history) - 1,
    }


def solve_truss_vqls(
    stiffness_matrix: Any = None,
    load_vector: Any = None,
    theta_init: float = 0.0,
    scale_init: float = 0.2,
) -> dict[str, Any]:
    """Minimize VQLS potential energy Pi(theta, s) = 0.5*s^2*<psi|K|psi> - s*<f|psi>.

    Uses Qiskit Statevector expectations for <psi(theta)|K|psi(theta)> and
    inner product <f_vec|psi(theta)>, optimizing over (theta, s) via BFGS to
    recover exact physical displacement u* = s* |psi(theta*)> and Pi(u*).
    """
    theta0 = _validate_real_scalar("theta_init", theta_init)
    s0 = _validate_real_scalar("scale_init", scale_init)
    if s0 == 0.0:
        raise ValueError("Parameter 'scale_init' must be non-zero to avoid zero-gradient saddle.")

    classical = solve_truss_fea_classical(stiffness_matrix, load_vector)
    k_mat = classical["stiffness_matrix"]
    f_vec = classical["load_vector"]
    f_norm = float(np.linalg.norm(f_vec))
    f_state = Statevector((f_vec / f_norm).astype(np.complex128))
    pauli_op, _ = build_stiffness_pauli_operator(k_mat)

    def _vqls_pi(params: np.ndarray) -> float:
        th = float(params[0])
        s_val = float(params[1])
        qc = QuantumCircuit(1)
        qc.ry(th, 0)
        sv = Statevector.from_instruction(qc)
        exp_k = float(np.real(sv.expectation_value(pauli_op)))
        overlap = float(np.real(sv.inner(f_state))) * f_norm
        return 0.5 * (s_val**2) * exp_k - s_val * overlap

    theta_hist = [theta0]
    scale_hist = [s0]
    pi_hist = [_vqls_pi(np.array([theta0, s0]))]

    def _cb(xk: np.ndarray) -> None:
        theta_hist.append(float(xk[0]))
        scale_hist.append(float(xk[1]))
        pi_hist.append(_vqls_pi(xk))

    res = minimize(
        _vqls_pi,
        np.array([theta0, s0]),
        method="BFGS",
        callback=_cb,
        options={"gtol": 1e-11},
    )

    th_opt = float(res.x[0])
    s_opt = float(res.x[1])
    qc_opt = QuantumCircuit(1)
    qc_opt.ry(th_opt, 0)
    sv_opt = Statevector.from_instruction(qc_opt)
    u_vqls = np.real(sv_opt.data) * s_opt
    pi_opt = float(res.fun)

    # Canonicalize overall sign if optimizer flipped both s and |psi>
    if s_opt < 0.0:
        s_opt = -s_opt
        sv_opt = Statevector(-sv_opt.data)

    return {
        "classical": classical,
        "theta_opt": th_opt,
        "scale_opt": s_opt,
        "statevector_opt": sv_opt.data,
        "displacement_vqls": u_vqls,
        "potential_energy_vqls": pi_opt,
        "displacement_error": float(np.linalg.norm(u_vqls - classical["displacement"])),
        "potential_energy_error": abs(pi_opt - classical["potential_energy"]),
        "state_fidelity": float(state_fidelity(sv_opt.data, classical["normalized_state"])),
        "theta_history": np.array(theta_hist, dtype=float),
        "scale_history": np.array(scale_hist, dtype=float),
        "potential_energy_history": np.array(pi_hist, dtype=float),
        "steps": np.arange(len(pi_hist), dtype=int),
    }


# ==============================================================================
# Part C: QAOA Discrete 2-Bar Truss Sizing vs. Classical Exact Enumeration
# ==============================================================================


def evaluate_truss_qubo_cost(x1: int, x2: int) -> float:
    """Evaluate discrete 2-bar truss QUBO objective C(x1, x2) = x1 + 2*x2 + 4*(x1 + x2 - 1)^2."""
    b1 = _validate_binary_bit("x1", x1)
    b2 = _validate_binary_bit("x2", x2)
    return float(b1 + 2 * b2 + 4 * ((b1 + b2 - 1) ** 2))


def solve_truss_sizing_classical_enumeration() -> dict[str, Any]:
    """Exhaustively enumerate all 2^2 = 4 discrete 2-bar truss catalog combinations."""
    bitstrings = ("00", "01", "10", "11")
    costs_by_bitstring: dict[str, float] = {}
    for bits in bitstrings:
        x1, x2 = int(bits[0]), int(bits[1])
        costs_by_bitstring[bits] = evaluate_truss_qubo_cost(x1, x2)

    optimal_bitstring = min(bitstrings, key=lambda b: costs_by_bitstring[b])
    optimal_design = (int(optimal_bitstring[0]), int(optimal_bitstring[1]))
    return {
        "bitstrings": bitstrings,
        "costs_by_bitstring": costs_by_bitstring,
        "cost_diagonal": np.array([costs_by_bitstring[b] for b in bitstrings], dtype=float),
        "optimal_bitstring": optimal_bitstring,
        "optimal_design": optimal_design,
        "optimal_cost": costs_by_bitstring[optimal_bitstring],
        "max_cost": max(costs_by_bitstring.values()),
        "random_baseline_prob": 0.25,
    }


def build_truss_ising_hamiltonian() -> SparsePauliOp:
    """Build exact 2-qubit Ising operator H_C = 3.5*I - 0.5*Z_1 - 1.0*Z_2 + 2.0*Z_1*Z_2.

    Qubit ordering matches computational bitstring |x1 x2>:
        - q1 (left Pauli character) encodes x1
        - q0 (right Pauli character) encodes x2
    Diagonal in [|00>, |01>, |10>, |11>] order is strictly [4.0, 2.0, 1.0, 7.0].
    """
    return SparsePauliOp(["II", "ZI", "IZ", "ZZ"], [3.5, -0.5, -1.0, 2.0])


def build_qaoa_truss_circuit(
    gammas: Any,
    betas: Any,
    include_measurements: bool = False,
) -> QuantumCircuit:
    """Construct a p-layer QAOA QuantumCircuit for the 2-bar discrete truss Ising problem."""
    if not isinstance(include_measurements, bool):
        raise TypeError(
            f"Parameter 'include_measurements' must be a bool, got {include_measurements!r}."
        )
    gamma_arr = _validate_real_sequence("gammas", gammas, minimum_len=1)
    beta_arr = _validate_real_sequence("betas", betas, minimum_len=1)
    if gamma_arr.size != beta_arr.size:
        raise ValueError(
            f"Parameters 'gammas' (len {gamma_arr.size}) and 'betas' (len {beta_arr.size}) "
            "must have equal length p."
        )

    qc = QuantumCircuit(2, name=f"QAOA_Truss_p{gamma_arr.size}")
    qc.h([0, 1])

    for gamma, beta in zip(gamma_arr, beta_arr):
        # Cost phase separator U_C(gamma) = exp(-i * gamma * (-0.5*Z1 - 1.0*Z2 + 2.0*Z1*Z2))
        qc.rz(-1.0 * float(gamma), 1)
        qc.rz(-2.0 * float(gamma), 0)
        qc.rzz(4.0 * float(gamma), 0, 1)
        # Transverse mixer U_M(beta) = exp(-i * beta * (X1 + X2))
        qc.rx(2.0 * float(beta), 0)
        qc.rx(2.0 * float(beta), 1)

    if include_measurements:
        qc.measure_all()

    return qc


def solve_truss_qaoa(
    p: int = 1,
    shots: int = 10000,
    seed: int = 42,
    n_restarts: int = 16,
) -> dict[str, Any]:
    """Optimize QAOA parameters at depth p and benchmark against exact truss enumeration."""
    p_val = _validate_int("p", p, minimum=1)
    shots_val = _validate_int("shots", shots, minimum=1)
    seed_val = _validate_int("seed", seed, minimum=0)
    restarts_val = _validate_int("n_restarts", n_restarts, minimum=1)

    classical = solve_truss_sizing_classical_enumeration()
    h_c = build_truss_ising_hamiltonian()

    def _expectation(params: np.ndarray) -> float:
        qc = build_qaoa_truss_circuit(params[:p_val], params[p_val:], include_measurements=False)
        sv = Statevector.from_instruction(qc)
        return float(np.real(sv.expectation_value(h_c)))

    rng = np.random.default_rng(seed_val)
    starts: list[np.ndarray] = [
        np.concatenate([np.full(p_val, 0.42), np.full(p_val, 0.38)])
    ]
    for _ in range(restarts_val - 1):
        starts.append(rng.uniform(0.0, math.pi, size=2 * p_val))

    best_opt = None
    for x0 in starts:
        res = minimize(_expectation, x0, method="BFGS", options={"gtol": 1e-10})
        if best_opt is None or float(res.fun) < float(best_opt.fun):
            best_opt = res

    assert best_opt is not None
    opt_gammas = best_opt.x[:p_val]
    opt_betas = best_opt.x[p_val:]

    qc_opt = build_qaoa_truss_circuit(opt_gammas, opt_betas, include_measurements=False)
    sv_opt = Statevector.from_instruction(qc_opt)
    raw_probs = sv_opt.probabilities_dict()
    sv_probs = {bits: float(raw_probs.get(bits, 0.0)) for bits in classical["bitstrings"]}

    qc_meas = build_qaoa_truss_circuit(opt_gammas, opt_betas, include_measurements=True)
    sampler = StatevectorSampler(seed=seed_val)
    counts = sampler.run([qc_meas], shots=shots_val).result()[0].data.meas.get_counts()
    sampler_counts = {bits: int(counts.get(bits, 0)) for bits in classical["bitstrings"]}
    sampler_probs = {bits: sampler_counts[bits] / shots_val for bits in classical["bitstrings"]}

    opt_bits = classical["optimal_bitstring"]
    e_opt = float(best_opt.fun)
    e_min = float(classical["optimal_cost"])
    e_max = float(classical["max_cost"])
    approx_ratio = (e_max - e_opt) / (e_max - e_min)

    return {
        "p": p_val,
        "shots": shots_val,
        "seed": seed_val,
        "hamiltonian": h_c,
        "classical": classical,
        "circuit": qc_opt,
        "measured_circuit": qc_meas,
        "gammas": opt_gammas,
        "betas": opt_betas,
        "expected_cost": e_opt,
        "approximation_ratio": approx_ratio,
        "statevector_probs": sv_probs,
        "optimal_design_prob": sv_probs[opt_bits],
        "sampler_counts": sampler_counts,
        "sampler_probs": sampler_probs,
        "sampler_optimal_prob": sampler_probs[opt_bits],
    }


# ==============================================================================
# Publication-Quality Headless Plotting
# ==============================================================================


def plot_hhl_and_vqe_truss(
    hhl_res: dict[str, Any],
    vqe_res: dict[str, Any],
    vqls_res: dict[str, Any],
    save_path: str | Path | None = None,
    dpi: int = 180,
):
    """Create 2-panel figure: HHL post-selected readout (left) and VQE/VQLS minimization (right)."""
    plt = _get_pyplot()
    dpi_val = _validate_int("dpi", dpi, minimum=50)

    fig, (ax_l, ax_r) = plt.subplots(1, 2, figsize=(13.6, 5.4), constrained_layout=True)

    # --- Left Panel: HHL Post-Selected Probabilities vs Classical |u> ---
    classical = hhl_res["classical"]
    exact_p = classical["state_probabilities"]
    hhl_sv_p = hhl_res["statevector_probs"]
    hhl_shot_p = hhl_res["sampler_probs"]
    n_succ = hhl_res["sampler_n_success"]
    shot_err = 1.96 * np.sqrt(np.maximum(hhl_shot_p * (1.0 - hhl_shot_p), 0.0) / max(n_succ, 1))

    x_idx = np.arange(2, dtype=float)
    width = 0.25
    bars_exact = ax_l.bar(
        x_idx - width,
        exact_p,
        width=width,
        color="#1e3a8a",
        label=r"Exact FEA $\vert u\rangle = \mathbf{u}^*/\|\mathbf{u}^*\|$",
        zorder=3,
    )
    bars_sv = ax_l.bar(
        x_idx,
        hhl_sv_p,
        width=width,
        color="#059669",
        label="HHL Qiskit Statevector ($\\mathrm{anc}=\\vert 1\\rangle$)",
        zorder=3,
    )
    bars_shots = ax_l.bar(
        x_idx + width,
        hhl_shot_p,
        width=width,
        yerr=shot_err,
        capsize=4,
        color="#d97706",
        label=f"StatevectorSampler ({hhl_res['shots']:,} shots)",
        zorder=3,
    )

    for bars in (bars_exact, bars_sv, bars_shots):
        for bar in bars:
            h_val = float(bar.get_height())
            ax_l.text(
                bar.get_x() + bar.get_width() * 0.5,
                h_val + 0.025,
                f"{h_val:.3f}",
                ha="center",
                va="bottom",
                fontsize=8.6,
                fontweight="bold",
            )

    ax_l.set_xticks(x_idx)
    ax_l.set_xticklabels([r"DOF 0 ($\vert 0\rangle$, $u_1 = 3/8$)", r"DOF 1 ($\vert 1\rangle$, $u_2 = 1/8$)"])
    ax_l.set_ylim(0.0, 1.18)
    ax_l.set_ylabel("Normalized Probability $P(i)$")
    ax_l.set_title("Part A: 4-Qubit HHL Post-Selected Solution vs. Exact Truss", fontsize=11.3, pad=10)
    ax_l.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=8.5)
    ax_l.grid(True, axis="y", alpha=0.28)

    u_rec = hhl_res["displacement_recovered"]
    info_box = (
        f"Ancilla $P_{{\\mathrm{{succ}}}} = {hhl_res['p_success']:.3f}$ (exact $5/8 = 0.625$)\n"
        f"Sampler $P_{{\\mathrm{{succ}}}} = {hhl_res['sampler_p_success']:.3f}$ ($n_{{\\mathrm{{succ}}}}={n_succ:,}$)\n"
        f"Fidelity $\\mathcal{{F}}(\\vert u_{{\\mathrm{{HHL}}}}\\rangle, \\vert u\\rangle) = {hhl_res['fidelity']:.6f}$\n"
        f"Recovered $\\mathbf{{u}} = [{u_rec[0]:.3f},\\; {u_rec[1]:.3f}]^T$"
    )
    ax_l.text(
        0.56,
        0.54,
        info_box,
        transform=ax_l.transAxes,
        ha="left",
        va="center",
        fontsize=8.6,
        bbox={"boxstyle": "round,pad=0.38", "facecolor": "#f0fdf4", "edgecolor": "#059669", "alpha": 0.95},
    )

    # --- Right Panel: VQE E(theta) = 3 - sin(theta) + VQLS Pi(u) Inset ---
    th_grid = vqe_res["sweep_thetas"]
    e_grid = vqe_res["sweep_energies_sv"]
    ax_r.plot(
        th_grid,
        e_grid,
        "-",
        lw=2.3,
        color="#1d4ed8",
        label=r"VQE Landscape $E(\theta) = \langle\psi(\theta)\vert\mathbf{K}\vert\psi(\theta)\rangle = 3 - \sin\theta$",
        zorder=3,
    )
    ax_r.axhline(
        vqe_res["lambda_min_exact"],
        color="#64748b",
        ls="--",
        lw=1.3,
        label=rf"Exact $\lambda_{{\min}} = {vqe_res['lambda_min_exact']:.2f}$ ($\vert +\rangle$ mode)",
        zorder=2,
    )
    ax_r.plot(
        vqe_res["theta_history"],
        vqe_res["energy_history"],
        "o--",
        ms=5.8,
        lw=1.4,
        color="#dc2626",
        label="BFGS Optimizer Trajectory",
        zorder=4,
    )
    ax_r.scatter(
        [vqe_res["theta_opt"]],
        [vqe_res["energy_opt"]],
        s=95,
        color="#059669",
        edgecolors="#064e3b",
        linewidths=1.4,
        zorder=5,
        label=rf"VQE Optimum ($\theta^* = \pi/2$, $E = {vqe_res['energy_opt']:.3f}$)",
    )

    ax_r.set_xlim(0.0, 2.0 * math.pi)
    ax_r.set_xticks([0.0, 0.5 * math.pi, math.pi, 1.5 * math.pi, 2.0 * math.pi])
    ax_r.set_xticklabels(["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
    ax_r.set_ylim(1.75, 4.95)
    ax_r.set_xlabel(r"Ansatz Angle $\theta$ (rad) for $\vert\psi(\theta)\rangle = R_Y(\theta)\vert 0\rangle$")
    ax_r.set_ylabel(r"Rayleigh Quotient $E(\theta)$")
    ax_r.set_title("Part B: VQE Ground-Mode Search & VQLS Potential Energy $\\Pi(\\mathbf{u})$", fontsize=11.3, pad=10)
    ax_r.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=8.0)
    ax_r.grid(True, alpha=0.28)

    # Inset showing VQLS potential energy Pi(theta, s) convergence to -0.1875
    ax_in = ax_r.inset_axes([0.11, 0.57, 0.35, 0.34])
    ax_in.plot(
        vqls_res["steps"],
        vqls_res["potential_energy_history"],
        "s-",
        ms=4.2,
        lw=1.7,
        color="#7c3aed",
        label=r"VQLS $\Pi(\theta, s)$",
    )
    ax_in.axhline(
        vqls_res["classical"]["potential_energy"],
        color="#059669",
        ls="--",
        lw=1.3,
        label=r"Exact $-3/16 = -0.1875$",
    )
    ax_in.set_title(
        rf"VQLS $\min\,\Pi(\mathbf{{u}})$ ($\mathbf{{u}}^*=[{vqls_res['displacement_vqls'][0]:.3f}, {vqls_res['displacement_vqls'][1]:.3f}]^T$)",
        fontsize=8.2,
        pad=4,
    )
    ax_in.set_xlabel("BFGS Step", fontsize=7.8)
    ax_in.set_ylabel(r"$\Pi$", fontsize=8.0)
    ax_in.tick_params(labelsize=7.5)
    ax_in.grid(True, alpha=0.25)
    ax_in.legend(loc="upper right", fontsize=7.2, frameon=True, framealpha=0.92)

    if save_path is not None:
        out_path = Path(save_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=dpi_val)

    return fig


def plot_qaoa_truss_sizing(
    qaoa_p1: dict[str, Any],
    qaoa_p2: dict[str, Any],
    kappa_scaling: dict[str, Any],
    save_path: str | Path | None = None,
    dpi: int = 180,
):
    """Create 2-panel figure: QAOA truss sizing probabilities (left) and kappa^2 NISQ caveat (right)."""
    plt = _get_pyplot()
    dpi_val = _validate_int("dpi", dpi, minimum=50)

    fig, (ax_l, ax_r) = plt.subplots(1, 2, figsize=(13.6, 5.4), constrained_layout=True)

    # --- Left Panel: QUBO Costs vs QAOA p=1, 2 Probabilities ---
    classical = qaoa_p1["classical"]
    designs = ("00", "10", "01", "11")  # Ordered neatly with optimal |10> highlighted
    costs = [classical["costs_by_bitstring"][b] for b in designs]
    p_rand = [0.25] * 4
    p_1 = [qaoa_p1["statevector_probs"][b] for b in designs]
    p_2 = [qaoa_p2["statevector_probs"][b] for b in designs]
    p_2_shots = [qaoa_p2["sampler_probs"][b] for b in designs]

    x_pos = np.arange(len(designs), dtype=float)
    w = 0.25

    ax_l.bar(x_pos - w, p_rand, width=w, color="#94a3b8", label="Uniform Random Baseline (25%)", zorder=3)
    b_p1 = ax_l.bar(
        x_pos,
        p_1,
        width=w,
        color="#2563eb",
        label=f"QAOA $p=1$ ($P(\\vert 10\\rangle)={qaoa_p1['optimal_design_prob']:.3f}$)",
        zorder=3,
    )
    b_p2 = ax_l.bar(
        x_pos + w,
        p_2,
        width=w,
        color="#059669",
        label=f"QAOA $p=2$ ($P(\\vert 10\\rangle)={qaoa_p2['optimal_design_prob']:.3f}$)",
        zorder=3,
    )
    ax_l.plot(
        x_pos + w,
        p_2_shots,
        "o",
        ms=5.8,
        color="#f59e0b",
        markeredgecolor="#78350f",
        label=f"QAOA $p=2$ Sampler ({qaoa_p2['shots']:,} shots)",
        zorder=5,
    )

    for idx, (bar1, bar2, cost_val, b_str) in enumerate(zip(b_p1, b_p2, costs, designs)):
        peak = max(float(bar1.get_height()), float(bar2.get_height()), 0.25)
        tag = f"Cost = {cost_val:.0f}" + (" (Optimum)" if b_str == "10" else "")
        face = "#dcfce7" if b_str == "10" else "#f8fafc"
        edge = "#059669" if b_str == "10" else "#cbd5e1"
        ax_l.text(
            x_pos[idx],
            peak + 0.045,
            tag,
            ha="center",
            va="bottom",
            fontsize=8.3,
            fontweight="bold" if b_str == "10" else "normal",
            bbox={"boxstyle": "round,pad=0.22", "facecolor": face, "edgecolor": edge, "alpha": 0.94},
        )

    ax_l.axhline(0.25, color="#64748b", ls=":", lw=1.2, zorder=2)
    ax_l.set_xticks(x_pos)
    ax_l.set_xticklabels([f"$\\vert {b}\\rangle$" for b in designs], fontsize=10.0)
    ax_l.set_ylim(0.0, 1.24)
    ax_l.set_xlabel("Candidate 2-Bar Catalog Design $(x_1, x_2)$")
    ax_l.set_ylabel("Measurement Probability $P(x_1, x_2)$")
    ax_l.set_title("Part C: QAOA Discrete Truss Sizing vs. Exact QUBO Costs", fontsize=11.3, pad=10)
    ax_l.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=8.3)
    ax_l.grid(True, axis="y", alpha=0.28)

    # --- Right Panel: Honest NISQ Caveat — Condition Number kappa Crushing HHL P_succ ---
    kappas = kappa_scaling["kappa_values"]
    p_worst = kappa_scaling["p_succ_worst"]
    p_equal = kappa_scaling["p_succ_equal_modal"]

    ax_r.loglog(
        kappas,
        p_worst,
        "o-",
        lw=2.2,
        ms=5.2,
        color="#dc2626",
        label=r"Worst-Case Stiff Mode $P_{\mathrm{succ}}(\kappa) = 1/\kappa^2$",
        zorder=4,
    )
    ax_r.loglog(
        kappas,
        p_equal,
        "s--",
        lw=1.8,
        ms=4.5,
        color="#0284c7",
        label=r"Equal-Modal Load $\frac{1}{2}(1 + 1/\kappa^2)$ (stiff weight $\propto \kappa^{-2}$)",
        zorder=3,
    )

    # Annotate canonical Project 3 truss (kappa = 2) and industrial FEA mesh (kappa = 1e4)
    ax_r.scatter([2.0], [0.625], s=90, color="#059669", edgecolors="#064e3b", zorder=6)
    ax_r.annotate(
        "Project 3 Truss\n$\\kappa = 2$, $P_{\\mathrm{succ}} = 62.5$%",
        xy=(2.0, 0.625),
        xytext=(5.0, 0.12),
        fontsize=8.6,
        color="#065f46",
        bbox={"boxstyle": "round,pad=0.28", "facecolor": "#ecfdf5", "edgecolor": "#059669", "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": "#059669", "lw": 1.3},
        zorder=6,
    )

    ax_r.annotate(
        f"Ill-conditioned FEA mesh\n$\\kappa = 10^4 \\Rightarrow P_{{\\mathrm{{succ}}}} = 10^{{-8}}$\n"
        f"($\\approx 10^{{12}}$ shots for $\\epsilon = {kappa_scaling['target_epsilon']}$)",
        xy=(1e4, 1e-8),
        xytext=(35.0, 8e-7),
        fontsize=8.5,
        color="#991b1b",
        bbox={"boxstyle": "round,pad=0.30", "facecolor": "#fef2f2", "edgecolor": "#dc2626", "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": "#dc2626", "lw": 1.3},
        zorder=6,
    )

    ax_r.set_xlim(1.5, 1.5e4)
    ax_r.set_ylim(3e-9, 2.5)
    ax_r.set_xlabel(r"Stiffness Matrix Condition Number $\kappa = \lambda_{\max} / \lambda_{\min}$ (log scale)")
    ax_r.set_ylabel(r"HHL Ancilla Success Probability $P_{\mathrm{succ}}$ (log scale)")
    ax_r.set_title(
        rf"NISQ Caveat: Condition Number $\kappa$ Suppression (Slope = ${kappa_scaling['log_log_slope']:.2f}$)",
        fontsize=11.3,
        pad=10,
    )
    ax_r.legend(loc="lower left", frameon=True, framealpha=0.94, fontsize=8.4)
    ax_r.grid(True, which="both", alpha=0.25)

    if save_path is not None:
        out_path = Path(save_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=dpi_val)

    return fig


def generate_project_03_plots(
    output_dir: str | Path | None = None,
    hhl_shots: int = 20000,
    qaoa_shots: int = 10000,
    seed: int = 42,
    dpi: int = 180,
) -> dict[str, Any]:
    """Run all Project 3 solvers, save both PNG figures to output_dir, and return metrics."""
    out_dir = _validate_output_dir(output_dir)
    hhl_shots_val = _validate_int("hhl_shots", hhl_shots, minimum=1)
    qaoa_shots_val = _validate_int("qaoa_shots", qaoa_shots, minimum=1)
    seed_val = _validate_int("seed", seed, minimum=0)
    dpi_val = _validate_int("dpi", dpi, minimum=50)

    hhl_res = solve_truss_hhl(shots=hhl_shots_val, seed=seed_val)
    hhl_conv = simulate_hhl_shot_convergence(seed=seed_val)
    kappa_scaling = analyze_hhl_condition_number_scaling()
    vqe_res = solve_truss_vqe(shots=qaoa_shots_val, seed=seed_val)
    vqls_res = solve_truss_vqls()
    qaoa_p1 = solve_truss_qaoa(p=1, shots=qaoa_shots_val, seed=seed_val)
    qaoa_p2 = solve_truss_qaoa(p=2, shots=qaoa_shots_val, seed=seed_val)

    out_dir.mkdir(parents=True, exist_ok=True)
    hhl_vqe_path = out_dir / DEFAULT_HHL_VQE_PLOT_NAME
    qaoa_path = out_dir / DEFAULT_QAOA_PLOT_NAME

    plt = _get_pyplot()
    fig_1 = plot_hhl_and_vqe_truss(
        hhl_res, vqe_res, vqls_res, save_path=hhl_vqe_path, dpi=dpi_val
    )
    plt.close(fig_1)

    fig_2 = plot_qaoa_truss_sizing(
        qaoa_p1, qaoa_p2, kappa_scaling, save_path=qaoa_path, dpi=dpi_val
    )
    plt.close(fig_2)

    return {
        "hhl_vqe_path": hhl_vqe_path,
        "qaoa_path": qaoa_path,
        "hhl_results": hhl_res,
        "hhl_convergence": hhl_conv,
        "kappa_scaling": kappa_scaling,
        "vqe_results": vqe_res,
        "vqls_results": vqls_res,
        "qaoa_p1_results": qaoa_p1,
        "qaoa_p2_results": qaoa_p2,
    }


def main() -> None:
    """CLI entry point: run all Project 3 solvers, verify metrics, and generate PNG plots."""
    res = generate_project_03_plots()
    hhl = res["hhl_results"]
    cl = hhl["classical"]
    vqe = res["vqe_results"]
    vqls = res["vqls_results"]
    q1 = res["qaoa_p1_results"]
    q2 = res["qaoa_p2_results"]
    ks = res["kappa_scaling"]

    print("=== Project 3: Toy 2-Bar Truss FEA via HHL, VQE/VQLS & QAOA ===")
    print(f"Classical exact u*                      : {cl['displacement']}")
    print(f"Classical exact Pi(u*)                  : {cl['potential_energy']:.6f}")
    print(f"Part A (HHL 4-qubit) P_succ             : {hhl['p_success']:.6f} (exact 0.625)")
    print(f"Part A (HHL 4-qubit) P(0), P(1)         : {hhl['statevector_probs']}")
    print(f"Part A (HHL 4-qubit) fidelity with |u>  : {hhl['fidelity']:.8f}")
    print(f"Part A (HHL kappa scaling) log slope    : {ks['log_log_slope']:.6f} (theory -2.0)")
    print(f"Part B (VQE) theta_opt, E_opt           : {vqe['theta_opt']:.6f} rad, {vqe['energy_opt']:.6f}")
    print(f"Part B (VQLS) u_vqls, Pi_vqls           : {vqls['displacement_vqls']}, {vqls['potential_energy_vqls']:.6f}")
    print(f"Part C (QAOA p=1) P(|10>), E            : {q1['optimal_design_prob']:.6f}, {q1['expected_cost']:.6f}")
    print(f"Part C (QAOA p=2) P(|10>), E            : {q2['optimal_design_prob']:.6f}, {q2['expected_cost']:.6f}")
    print("Saved plots:")
    print(f"  {res['hhl_vqe_path']}")
    print(f"  {res['qaoa_path']}")


if __name__ == "__main__":
    main()
