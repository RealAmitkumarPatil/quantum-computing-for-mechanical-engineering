"""Project 3B: Hamiltonian Simulation (Lie-Trotter vs Strang-Suzuki), LCU Block Encoding & QSVT.

Provides exact NumPy/SciPy and Qiskit Statevector verification for Module 5 Lessons 5.1 & 5.3.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector
from scipy.linalg import expm

matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO_ROOT = Path(__file__).resolve().parents[2]
WEB_ASSETS_DIR = REPO_ROOT / "web" / "assets"


def _validate_positive_int(name: str, val: int, minimum: int = 1, maximum: int = 10_000) -> int:
    if isinstance(val, bool) or not isinstance(val, (int, np.integer)):
        raise TypeError(f"{name} must be an integer, got {type(val).__name__}.")
    iv = int(val)
    if iv < minimum or iv > maximum:
        raise ValueError(f"{name} must be in [{minimum}, {maximum}], got {iv}.")
    return iv


def lie_trotter_unitary(
    h_a: np.ndarray,
    h_b: np.ndarray,
    total_time: float,
    steps: int,
) -> np.ndarray:
    """1st-order Lie-Trotter product formula (e^{-i H_A dt} e^{-i H_B dt})^r."""
    r = _validate_positive_int("steps", steps, minimum=1, maximum=10_000)
    dt = float(total_time) / r
    step_u = expm(-1.0j * h_a * dt) @ expm(-1.0j * h_b * dt)
    return np.linalg.matrix_power(step_u, r)


def strang_suzuki_unitary(
    h_a: np.ndarray,
    h_b: np.ndarray,
    total_time: float,
    steps: int,
) -> np.ndarray:
    """2nd-order symmetric Strang-Suzuki formula (e^{-i H_A dt/2} e^{-i H_B dt} e^{-i H_A dt/2})^r."""
    r = _validate_positive_int("steps", steps, minimum=1, maximum=10_000)
    dt = float(total_time) / r
    u_a_half = expm(-0.5j * h_a * dt)
    u_b = expm(-1.0j * h_b * dt)
    step_u = u_a_half @ u_b @ u_a_half
    return np.linalg.matrix_power(step_u, r)


def verify_trotter_qiskit_single_qubit(
    total_time: float = 1.0,
    steps: int = 4,
    alpha_z: float = 1.0,
    beta_x: float = 0.8,
) -> dict[str, object]:
    """Compare Qiskit RZ/RX Trotter circuits against exact matrix exponentials."""
    r = _validate_positive_int("steps", steps, minimum=1, maximum=2000)
    z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
    x = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
    h_a = float(alpha_z) * z
    h_b = float(beta_x) * x
    u_exact = expm(-1.0j * (h_a + h_b) * float(total_time))

    dt = float(total_time) / r
    # 1st-order Qiskit circuit
    qc1 = QuantumCircuit(1)
    for _ in range(r):
        qc1.rx(2.0 * float(beta_x) * dt, 0)
        qc1.rz(2.0 * float(alpha_z) * dt, 0)
    sv1 = Statevector.from_instruction(qc1).data
    u1_mat = lie_trotter_unitary(h_a, h_b, total_time, r)

    # 2nd-order Strang Qiskit circuit
    qc2 = QuantumCircuit(1)
    for _ in range(r):
        qc2.rz(float(alpha_z) * dt, 0)
        qc2.rx(2.0 * float(beta_x) * dt, 0)
        qc2.rz(float(alpha_z) * dt, 0)
    sv2 = Statevector.from_instruction(qc2).data
    u2_mat = strang_suzuki_unitary(h_a, h_b, total_time, r)

    psi0 = np.array([1.0, 0.0], dtype=np.complex128)
    psi_exact = u_exact @ psi0
    return {
        "psi_exact": psi_exact,
        "sv1_diff_vs_matrix": float(np.max(np.abs(sv1 - u1_mat @ psi0))),
        "sv2_diff_vs_matrix": float(np.max(np.abs(sv2 - u2_mat @ psi0))),
        "err1": float(np.linalg.norm(u1_mat - u_exact, ord=2)),
        "err2": float(np.linalg.norm(u2_mat - u_exact, ord=2)),
        "qiskit_err1": float(np.linalg.norm(sv1 - psi_exact)),
        "qiskit_err2": float(np.linalg.norm(sv2 - psi_exact)),
    }


def benchmark_trotter_convergence(
    total_time: float = 1.0,
    steps_list: tuple[int, ...] = (2, 4, 8, 16, 32, 64),
) -> dict[str, np.ndarray | float]:
    """Measure operator spectral-norm errors and log-log convergence slopes for S1 vs S2."""
    z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
    x = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
    h_a = 1.0 * z
    h_b = 0.8 * x
    u_exact = expm(-1.0j * (h_a + h_b) * float(total_time))

    r_arr = np.asarray(steps_list, dtype=float)
    dt_arr = float(total_time) / r_arr
    err1 = np.zeros_like(dt_arr)
    err2 = np.zeros_like(dt_arr)
    for idx, r in enumerate(steps_list):
        u1 = lie_trotter_unitary(h_a, h_b, total_time, int(r))
        u2 = strang_suzuki_unitary(h_a, h_b, total_time, int(r))
        err1[idx] = float(np.linalg.norm(u1 - u_exact, ord=2))
        err2[idx] = float(np.linalg.norm(u2 - u_exact, ord=2))

    slope1 = float(np.polyfit(np.log(dt_arr), np.log(err1), 1)[0])
    slope2 = float(np.polyfit(np.log(dt_arr), np.log(err2), 1)[0])
    return {
        "steps": r_arr,
        "dt": dt_arr,
        "err1": err1,
        "err2": err2,
        "slope1": slope1,
        "slope2": slope2,
    }


def build_truss_lcu_block_encoding_circuit() -> QuantumCircuit:
    """Explicit 2-qubit LCU block encoding of K/alpha = (3I - X)/4 (alpha = 4).

    Qubit 1 (MSB in Qiskit) = ancilla |a>, Qubit 0 (LSB) = system |s>.
    PREPARE: |0>_a -> (sqrt(3)/2)|0>_a + (1/2)|1>_a via Ry(pi/3) on qubit 1.
    SELECT: apply I on system if |a>=0; apply -X on system if |a>=1.
    PREPARE^dag: Ry(-pi/3) on qubit 1.
    Top-left block (<0|_a x I) U (|0>_a x I) = (3I - X)/4 = [[3/4, -1/4], [-1/4, 3/4]].
    """
    qc = QuantumCircuit(2, name="LCU_Truss_BE")
    theta = 2.0 * math.acos(math.sqrt(3.0) / 2.0)  # pi / 3
    qc.ry(theta, 1)
    # SELECT: controlled -X = CX(1, 0) with Z(1) phase for minus sign on |1>_a
    qc.cx(1, 0)
    qc.z(1)
    qc.ry(-theta, 1)
    return qc


def verify_truss_block_encoding() -> dict[str, object]:
    """Verify Qiskit LCU block encoding unitary and test solving Ku=f via post-selection."""
    qc = build_truss_lcu_block_encoding_circuit()
    u_full = Operator(qc).data  # Qiskit index = 2 * q1 + q0, so top-left 2x2 is q1=0 -> indices 0,1
    top_left = u_full[:2, :2]
    expected_block = np.array([[0.75, -0.25], [-0.25, 0.75]], dtype=np.complex128)
    max_block_err = float(np.max(np.abs(top_left - expected_block)))
    unitary_err = float(np.max(np.abs(u_full.conj().T @ u_full - np.eye(4))))

    # Apply to |0>_a |+>_s -> top-left acts as (K/4)|+> = (2/4)|+> = (1/2)|+> (P(anc=0) = 0.25)
    qc_test = QuantumCircuit(2)
    qc_test.h(0)
    qc_test.compose(qc, inplace=True)
    sv = Statevector.from_instruction(qc_test).data
    p_anc0 = float(abs(sv[0]) ** 2 + abs(sv[1]) ** 2)
    return {
        "u_full": u_full,
        "top_left": top_left,
        "expected_block": expected_block,
        "max_block_err": max_block_err,
        "unitary_err": unitary_err,
        "plus_anc0_prob": p_anc0,
    }


def qsvt_chebyshev_inverse_fit(
    kappa: float = 4.0,
    degree: int = 11,
) -> dict[str, object]:
    """Construct odd polynomial approximation P_d(x) ~ (c_scale / x) on [-1, -1/k] U [1/k, 1]."""
    d = _validate_positive_int("degree", degree, minimum=1, maximum=99)
    if d % 2 == 0:
        raise ValueError("Matrix inversion polynomial degree must be odd.")
    if isinstance(kappa, bool) or float(kappa) < 1.0:
        raise ValueError("kappa must be >= 1.0.")
    kap = float(kappa)

    # Fit odd Chebyshev sum sum_{j=0}^{(d-1)/2} c_j T_{2j+1}(x) on weighted grid in [1/kappa, 1]
    x_pos = np.linspace(1.0 / kap, 1.0, 200)
    x_pts = np.concatenate((-x_pos[::-1], x_pos))
    odd_orders = [2 * j + 1 for j in range((d + 1) // 2)]
    vander = np.column_stack([np.cos(deg_k * np.arccos(x_pts)) for deg_k in odd_orders])
    target = (1.0 / kap) / x_pts  # normalized so max |target| = 1 at x = 1/kappa
    coeffs, _, _, _ = np.linalg.lstsq(vander, target, rcond=None)

    def eval_poly(xv: np.ndarray) -> np.ndarray:
        vals = np.zeros_like(xv, dtype=float)
        ax = np.arccos(np.clip(xv, -1.0, 1.0))
        for c, deg_k in zip(coeffs, odd_orders):
            vals = vals + c * np.cos(deg_k * ax)
        return vals

    x_eval = np.linspace(1.0 / kap, 1.0, 400)
    p_eval = eval_poly(x_eval)
    exact_eval = (1.0 / kap) / x_eval
    max_err = float(np.max(np.abs(p_eval - exact_eval)))

    # Normalize P_d(x) strictly below 1 on [-1, 1] for QSP unitarity, and apply to truss K/4
    x_full = np.linspace(-1.0, 1.0, 600)
    max_on_unit = float(np.max(np.abs(eval_poly(x_full))))
    scale_factor = 0.9 / max(1.0, max_on_unit)
    k_norm = np.array([[0.75, -0.25], [-0.25, 0.75]], dtype=float)
    evals, evecs = np.linalg.eigh(k_norm)  # eigenvalues 0.5 and 1.0 (kappa = 2)
    p_evals = scale_factor * eval_poly(evals)
    k_inv_qsvt = evecs @ np.diag(p_evals) @ evecs.T
    # Rescale by (kap / scale_factor) * (1/4) to recover K^{-1} = [[3/8, 1/8], [1/8, 3/8]]
    k_inv_recovered = k_inv_qsvt * (kap / scale_factor) / 4.0
    k_inv_exact = np.array([[0.375, 0.125], [0.125, 0.375]], dtype=float)
    inv_err = float(np.max(np.abs(k_inv_recovered - k_inv_exact)))

    return {
        "kappa": kap,
        "degree": d,
        "x_grid": x_eval,
        "exact_curve": exact_eval,
        "poly_curve": p_eval,
        "max_approx_error": max_err,
        "max_poly_on_unit": max_on_unit,
        "truss_k_inv_recovered": k_inv_recovered,
        "truss_k_inv_err": inv_err,
    }


def generate_project_03b_plots(output_dir: Path = WEB_ASSETS_DIR) -> list[Path]:
    """Generate publication-quality SciPy/Qiskit plots for Project 3B & Module 5."""
    output_dir.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []

    # Plot 1: Lie-Trotter vs Strang-Suzuki trajectory (P(|+>)) + Log-Log Error Slopes
    # Note: Because H_A = Z is diagonal, U_2 = A_{-1/2} U_1 A_{1/2} gives identical P(|0>) as U_1,
    # so we evolve |+> = (|0> + |1>)/sqrt(2) where Strang's O(dt^2) phase accuracy shines visually!
    bench = benchmark_trotter_convergence(total_time=1.0, steps_list=(2, 4, 8, 16, 32, 64))
    t_grid = np.linspace(0.0, 2.5, 101)
    z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
    x = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
    h_a, h_b = 1.0 * z, 0.8 * x
    psi_plus = np.array([1.0, 1.0], dtype=np.complex128) / math.sqrt(2.0)
    p_ex, p_lt, p_ss = [], [], []
    for t in t_grid:
        if t == 0.0:
            p_ex.append(1.0); p_lt.append(1.0); p_ss.append(1.0)
        else:
            u_e = expm(-1.0j * (h_a + h_b) * t)
            u_1 = lie_trotter_unitary(h_a, h_b, t, 4)
            u_2 = strang_suzuki_unitary(h_a, h_b, t, 4)
            p_ex.append(float(abs(np.vdot(psi_plus, u_e @ psi_plus)) ** 2))
            p_lt.append(float(abs(np.vdot(psi_plus, u_1 @ psi_plus)) ** 2))
            p_ss.append(float(abs(np.vdot(psi_plus, u_2 @ psi_plus)) ** 2))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=160)
    ax1.plot(t_grid, p_ex, color="#0f4c81", lw=2.5, label="Exact Matrix Exp (expm)")
    ax1.plot(t_grid, p_lt, "--", color="#b91c1c", lw=1.9, label="1st-Order Lie-Trotter (r=4)")
    ax1.plot(t_grid, p_ss, ":", color="#047857", lw=2.4, label="2nd-Order Strang-Suzuki (r=4)")
    ax1.set_title("Superposition Survival Under H = Z + 0.8 X (r = 4)")
    ax1.set_xlabel("Dimensionless Simulation Time t")
    ax1.set_ylabel(r"Superposition Survival $P(|+\rangle)$")
    ax1.legend(frameon=True, fontsize=8.3)
    ax1.grid(alpha=0.25)

    ax2.loglog(bench["dt"], bench["err1"], "o-", color="#b91c1c", lw=2.2, label=f"Lie-Trotter (slope = {bench['slope1']:.2f})")
    ax2.loglog(bench["dt"], bench["err2"], "s-", color="#047857", lw=2.2, label=f"Strang-Suzuki (slope = {bench['slope2']:.2f})")
    ax2.set_title("Global Trotter Splitting Error vs. Step Size dt")
    ax2.set_xlabel("Time Step dt = t / r (log scale)")
    ax2.set_ylabel("Spectral Norm Error ||U_approx - U_exact||")
    ax2.legend(frameon=True, fontsize=8.5)
    ax2.grid(True, which="both", alpha=0.25)
    fig.tight_layout()
    p1 = output_dir / "project_03b_trotter_convergence.png"
    fig.savefig(p1)
    plt.close(fig)
    saved.append(p1)

    # Plot 2: QSVT Odd Chebyshev Inverse vs Exact & HHL vs QSVT Condition Scaling
    fit5 = qsvt_chebyshev_inverse_fit(kappa=4.0, degree=5)
    fit13 = qsvt_chebyshev_inverse_fit(kappa=4.0, degree=13)
    kappas = np.linspace(2.0, 40.0, 80)
    eps = 1e-3
    hhl_cost = (kappas**2) / eps
    qsvt_cost = kappas * math.log(1.0 / eps)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=160)
    ax1.plot(fit13["x_grid"], fit13["exact_curve"], color="#0f4c81", lw=2.6, label=r"Exact $(1/\kappa)/x$ on $[1/4, 1]$")
    ax1.plot(fit5["x_grid"], fit5["poly_curve"], "--", color="#b45309", lw=2.0, label=f"QSVT Poly d=5 (err={fit5['max_approx_error']:.3f})")
    ax1.plot(fit13["x_grid"], fit13["poly_curve"], ":", color="#047857", lw=2.5, label=f"QSVT Poly d=13 (err={fit13['max_approx_error']:.4f})")
    ax1.set_title("QSVT Odd Chebyshev Matrix Inversion Polynomial (kappa=4)")
    ax1.set_xlabel(r"Normalized Singular Value $x = \sigma / \alpha$")
    ax1.set_ylabel("Filter Polynomial P_d(x)")
    ax1.legend(frameon=True, fontsize=8.2)
    ax1.grid(alpha=0.25)

    ax2.semilogy(kappas, hhl_cost, color="#b91c1c", lw=2.4, label=r"HHL Scaling $O(\kappa^2 / \epsilon)$")
    ax2.semilogy(kappas, qsvt_cost, color="#047857", lw=2.4, label=r"Leading degree scale $\kappa \ln(1/\epsilon)$")
    ax2.set_title(r"Query Complexity vs. Condition Number ($\epsilon = 10^{-3}$)")
    ax2.set_xlabel(r"Stiffness Matrix Condition Number $\kappa$")
    ax2.set_ylabel("Relative Matrix-Access Calls (log scale)")
    ax2.legend(frameon=True, fontsize=8.4)
    ax2.grid(True, which="both", alpha=0.25)
    fig.tight_layout()
    p2 = output_dir / "project_03b_block_encoding_qsvt.png"
    fig.savefig(p2)
    plt.close(fig)
    saved.append(p2)

    return saved


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Project 3B Scientific Computing verification.")
    parser.add_argument("--plots", action="store_true", help="Generate web/assets PNG plots.")
    args = parser.parse_args()

    bench = benchmark_trotter_convergence()
    qk = verify_trotter_qiskit_single_qubit(total_time=1.0, steps=4)
    be = verify_truss_block_encoding()
    qsvt9 = qsvt_chebyshev_inverse_fit(kappa=4.0, degree=9)
    qsvt15 = qsvt_chebyshev_inverse_fit(kappa=4.0, degree=15)
    print(f"Trotter slopes: S1={bench['slope1']:.4f}, S2={bench['slope2']:.4f}")
    print(f"Trotter r=4 t=1 Qiskit vs Matrix err: S1={qk['sv1_diff_vs_matrix']:.2e}, err1={qk['err1']:.5f}, err2={qk['err2']:.5f}")
    print(f"Truss LCU block err={be['max_block_err']:.2e}, unitary err={be['unitary_err']:.2e}, P(anc=0|+)={be['plus_anc0_prob']:.4f}")
    print(f"QSVT d=9 max_err={qsvt9['max_approx_error']:.5f}, d=15 max_err={qsvt15['max_approx_error']:.6f}, K^-1 err={qsvt15['truss_k_inv_err']:.6f}")
    if args.plots:
        paths = generate_project_03b_plots()
        print("Saved:", [p.name for p in paths])


if __name__ == "__main__":
    main()
