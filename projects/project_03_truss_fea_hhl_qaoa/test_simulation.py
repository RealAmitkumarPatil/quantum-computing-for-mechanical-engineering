"""Pytest verification suite for Project 3 (Toy 2-Bar Truss FEA via HHL, VQE/VQLS & QAOA)."""

from __future__ import annotations

import math
import re
from pathlib import Path

import matplotlib
import nbformat
import numpy as np
import pytest
from qiskit.quantum_info import Operator
from scipy.linalg import expm

from projects.project_03_truss_fea_hhl_qaoa.simulation import (
    analyze_hhl_condition_number_scaling,
    build_hhl_2dof_circuit,
    build_qaoa_truss_circuit,
    build_stiffness_pauli_operator,
    build_truss_ising_hamiltonian,
    evaluate_truss_qubo_cost,
    evaluate_vqe_energy,
    generate_project_03_plots,
    plot_hhl_and_vqe_truss,
    plot_qaoa_truss_sizing,
    simulate_hhl_shot_convergence,
    solve_truss_fea_classical,
    solve_truss_hhl,
    solve_truss_qaoa,
    solve_truss_sizing_classical_enumeration,
    solve_truss_vqe,
    solve_truss_vqls,
)

matplotlib.use("Agg")


def test_classical_canonical_truss_baseline() -> None:
    res = solve_truss_fea_classical()
    np.testing.assert_allclose(res["eigenvalues"], [2.0, 4.0], atol=1e-13)
    np.testing.assert_allclose(res["eigenvectors"][:, 0], [1.0 / math.sqrt(2.0), 1.0 / math.sqrt(2.0)], atol=1e-13)
    np.testing.assert_allclose(res["eigenvectors"][:, 1], [1.0 / math.sqrt(2.0), -1.0 / math.sqrt(2.0)], atol=1e-13)
    assert res["condition_number"] == pytest.approx(2.0, abs=1e-13)

    np.testing.assert_allclose(res["displacement"], [0.375, 0.125], atol=1e-14)
    assert res["displacement_norm"] == pytest.approx(math.sqrt(10.0) / 8.0, abs=1e-14)
    np.testing.assert_allclose(res["normalized_state"], [3.0 / math.sqrt(10.0), 1.0 / math.sqrt(10.0)], atol=1e-14)
    np.testing.assert_allclose(res["state_probabilities"], [0.90, 0.10], atol=1e-14)

    assert res["strain_energy"] == pytest.approx(3.0 / 16.0, abs=1e-14)
    assert res["external_work"] == pytest.approx(-3.0 / 8.0, abs=1e-14)
    assert res["potential_energy"] == pytest.approx(-0.1875, abs=1e-14)
    assert res["residual_norm"] < 1e-14


def test_part_a_hhl_4qubit_exact_statevector_and_shots() -> None:
    res = solve_truss_hhl(shots=20000, seed=42)
    assert res["circuit"].num_qubits == 4
    assert res["measured_circuit"].num_qubits == 4

    # Exact post-selected ancilla |1> branch probability and clock uncomputation
    assert res["p_success"] == pytest.approx(0.625, abs=1e-12)
    assert res["analytical_p_success"] == pytest.approx(0.625, abs=1e-12)
    assert res["clock_uncompute_leakage"] < 1e-12

    # Exact normalized solution probabilities P(0) = 0.90, P(1) = 0.10 and fidelity > 0.9999
    np.testing.assert_allclose(res["statevector_probs"], [0.90, 0.10], atol=1e-12)
    assert res["fidelity"] > 0.9999
    assert res["fidelity"] == pytest.approx(1.0, abs=1e-12)
    np.testing.assert_allclose(res["displacement_recovered"], [0.375, 0.125], atol=1e-12)
    assert res["displacement_error"] < 1e-12

    # Finite-shot StatevectorSampler agreement within Monte Carlo tolerance
    assert res["sampler_p_success"] == pytest.approx(0.625, abs=0.02)
    np.testing.assert_allclose(res["sampler_probs"], [0.90, 0.10], atol=0.02)


def test_part_a_hhl_custom_load_constant_c_shot_convergence_and_kappa_scaling() -> None:
    # Custom load vector and C < lambda_min
    custom_f = [0.6, 0.8]
    res_custom = solve_truss_hhl(load_vector=custom_f, constant_c=1.0, shots=10000, seed=7)
    assert res_custom["fidelity"] > 0.9999
    assert res_custom["displacement_error"] < 1e-12
    assert res_custom["p_success"] == pytest.approx(res_custom["analytical_p_success"], abs=1e-12)

    # Custom load vector along -e_0 preserves global negative sign in physical u*
    res_neg = solve_truss_hhl(load_vector=[-1.0, 0.0], shots=5000, seed=11)
    assert res_neg["fidelity"] > 0.9999
    assert res_neg["displacement_error"] < 1e-12
    np.testing.assert_allclose(res_neg["displacement_recovered"], [-0.375, -0.125], atol=1e-12)

    # Custom scaled stiffness matrix K with eigenvalues [3, 6] (kappa = 2) and [2, 6] (kappa = 3)
    res_scaled = solve_truss_hhl(stiffness_matrix=[[4.5, -1.5], [-1.5, 4.5]], load_vector=[1.0, 0.0], shots=5000, seed=9)
    assert res_scaled["fidelity"] > 0.9999
    assert res_scaled["displacement_error"] < 1e-12
    res_kappa3 = solve_truss_hhl(stiffness_matrix=[[4.0, -2.0], [-2.0, 4.0]], load_vector=[1.0, 0.0], shots=5000, seed=13)
    assert res_kappa3["fidelity"] > 0.9999
    assert res_kappa3["clock_uncompute_leakage"] < 1e-12
    assert res_kappa3["displacement_error"] < 1e-12

    # Shot convergence across increasing shot budgets
    conv = simulate_hhl_shot_convergence(shot_counts=[200, 2000, 20000], seed=42)
    assert conv["shot_counts"].tolist() == [200, 2000, 20000]
    assert conv["p0_abs_error"][-1] < 0.015
    assert conv["p0_std_err"][-1] < conv["p0_std_err"][0]

    # Condition number scaling helper O(1 / kappa^2)
    ks = analyze_hhl_condition_number_scaling(kappa_values=[2.0, 10.0, 100.0, 1000.0, 10000.0], target_epsilon=0.01)
    assert ks["log_log_slope"] == pytest.approx(-2.0, abs=1e-12)
    assert ks["p_succ_worst"][-1] == pytest.approx(1e-8, abs=1e-16)
    assert ks["required_shots_worst"][-1] == pytest.approx(1e12, rel=1e-12)


def test_part_b_vqe_pauli_readout_and_vqls_potential_energy() -> None:
    pauli_op, coeffs = build_stiffness_pauli_operator()
    assert coeffs["I"] == pytest.approx(3.0, abs=1e-14)
    assert coeffs["X"] == pytest.approx(-1.0, abs=1e-14)
    assert coeffs["Z"] == pytest.approx(0.0, abs=1e-14)
    np.testing.assert_allclose(np.real(pauli_op.to_matrix()), [[3.0, -1.0], [-1.0, 3.0]], atol=1e-14)

    # Verify E(theta) = 3 - sin(theta) at key landmark angles via Statevector, H-readout, and Sampler
    for theta in (0.0, math.pi / 6.0, math.pi / 2.0, math.pi, 1.5 * math.pi):
        ev = evaluate_vqe_energy(theta, shots=20000, seed=123)
        expected = 3.0 - math.sin(theta)
        assert ev["energy_statevector"] == pytest.approx(expected, abs=1e-13)
        assert ev["energy_h_readout"] == pytest.approx(expected, abs=1e-13)
        assert ev["energy_analytic"] == pytest.approx(expected, abs=1e-13)
        assert ev["sampler_energy"] == pytest.approx(expected, abs=0.025)

    # VQE optimization finds exact ground eigenvalue lambda_min = 2.0 at theta* = pi / 2 (|+>)
    vqe = solve_truss_vqe(theta_init=0.0, n_sweep=91, shots=20000, seed=42)
    assert vqe["theta_opt"] == pytest.approx(0.5 * math.pi, abs=1e-6)
    assert vqe["energy_opt"] == pytest.approx(2.0, abs=1e-12)
    assert vqe["energy_opt_h_readout"] == pytest.approx(2.0, abs=1e-12)
    assert vqe["ground_fidelity"] > 0.999999
    assert vqe["sampler_energy_opt"] == pytest.approx(2.0, abs=0.02)

    # VQE escapes stationary maximum start (theta_init = 0 on diagonal K with K_00 > K_11)
    vqe_diag = solve_truss_vqe(stiffness_matrix=[[4.0, 0.0], [0.0, 2.0]], theta_init=0.0, n_sweep=91, shots=None)
    assert vqe_diag["energy_opt"] == pytest.approx(2.0, abs=1e-12)
    assert vqe_diag["ground_fidelity"] > 0.999999

    # VQLS explicit scalar-norm optimization recovers u* = [0.375, 0.125]^T and Pi(u*) = -0.1875
    vqls = solve_truss_vqls()
    np.testing.assert_allclose(vqls["displacement_vqls"], [0.375, 0.125], atol=1e-7)
    assert vqls["potential_energy_vqls"] == pytest.approx(-0.1875, abs=1e-11)
    assert vqls["scale_opt"] == pytest.approx(math.sqrt(10.0) / 8.0, abs=1e-7)
    assert vqls["state_fidelity"] > 0.999999


def test_part_c_qaoa_truss_sizing_vs_classical_enumeration() -> None:
    # Exact classical QUBO enumeration
    cl = solve_truss_sizing_classical_enumeration()
    assert cl["costs_by_bitstring"] == {"00": 4.0, "01": 2.0, "10": 1.0, "11": 7.0}
    assert evaluate_truss_qubo_cost(1, 0) == 1.0
    assert cl["optimal_bitstring"] == "10"
    assert cl["optimal_design"] == (1, 0)
    assert cl["optimal_cost"] == 1.0

    # Exact Ising operator diagonal matches [4, 2, 1, 7]
    h_c = build_truss_ising_hamiltonian()
    diag = np.real(np.diag(h_c.to_matrix()))
    np.testing.assert_allclose(diag, [4.0, 2.0, 1.0, 7.0], atol=1e-14)

    # Check QAOA phase separator unitary (beta=0) matches exp(-i * gamma * H_C) up to global phase
    gamma_test = 0.37
    qc_phase = build_qaoa_truss_circuit([gamma_test], [0.0], include_measurements=False)
    # Remove initial H layer check: compare U_phase|++> against exp(-i*gamma*H_C)|++>
    u_circ = Operator(qc_phase).data
    # Since qc_phase = U_phase @ (H \otimes H), strip (H \otimes H) on the right
    h2 = np.kron(np.array([[1, 1], [1, -1]]) / math.sqrt(2), np.array([[1, 1], [1, -1]]) / math.sqrt(2))
    u_phase_circ = u_circ @ h2
    u_phase_exact = expm(-1j * gamma_test * h_c.to_matrix())
    overlap_phase = abs(np.trace(u_phase_circ.conj().T @ u_phase_exact)) / 4.0
    assert overlap_phase == pytest.approx(1.0, abs=1e-13)

    # QAOA p = 1 and p = 2 outperform 25% uniform random baseline cleanly
    q1 = solve_truss_qaoa(p=1, shots=10000, seed=42)
    q2 = solve_truss_qaoa(p=2, shots=10000, seed=42)

    assert q1["optimal_design_prob"] > 0.75
    assert q1["sampler_optimal_prob"] > 0.72
    assert q2["optimal_design_prob"] > 0.99
    assert q2["sampler_optimal_prob"] > 0.98
    assert q2["expected_cost"] < q1["expected_cost"]
    assert q2["expected_cost"] == pytest.approx(1.0, abs=0.02)
    assert math.isclose(sum(q2["statevector_probs"].values()), 1.0, abs_tol=1e-12)
    assert sum(q2["sampler_counts"].values()) == 10000


def test_boolean_and_type_rejection_across_all_apis() -> None:
    for bad_k in (True, "K", 123, [[True, 0], [0, 1]], np.array([[True, False], [False, True]])):
        with pytest.raises(TypeError):
            solve_truss_fea_classical(stiffness_matrix=bad_k)
        with pytest.raises(TypeError):
            build_stiffness_pauli_operator(stiffness_matrix=bad_k)

    for bad_f in (True, "f", [True, False], np.array([True, False])):
        with pytest.raises(TypeError):
            solve_truss_fea_classical(load_vector=bad_f)

    for bad_kwargs in (
        {"constant_c": True},
        {"evolution_time": False},
        {"include_measurements": 1},
    ):
        with pytest.raises(TypeError):
            build_hhl_2dof_circuit(**bad_kwargs)  # type: ignore[arg-type]

    for bad_kwargs in ({"shots": True}, {"shots": 100.5}, {"seed": False}, {"constant_c": "2"}):
        with pytest.raises(TypeError):
            solve_truss_hhl(**bad_kwargs)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        simulate_hhl_shot_convergence(shot_counts=[100, True])  # type: ignore[list-item]
    with pytest.raises(TypeError):
        analyze_hhl_condition_number_scaling(kappa_values=[2.0, True])  # type: ignore[list-item]
    with pytest.raises(TypeError):
        analyze_hhl_condition_number_scaling(target_epsilon=False)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        evaluate_vqe_energy(True)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        solve_truss_vqe(theta_init=False)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        solve_truss_vqe(n_sweep=True)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        solve_truss_vqls(scale_init=True)  # type: ignore[arg-type]

    for bad_bit in (True, False, 1.0, "1"):
        with pytest.raises(TypeError):
            evaluate_truss_qubo_cost(bad_bit, 0)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            evaluate_truss_qubo_cost(0, bad_bit)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        build_qaoa_truss_circuit([True], [0.5])  # type: ignore[list-item]
    with pytest.raises(TypeError):
        build_qaoa_truss_circuit([0.5], [0.5], include_measurements=1)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        solve_truss_qaoa(p=True)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        generate_project_03_plots(output_dir=123)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        generate_project_03_plots(dpi=True)  # type: ignore[arg-type]


def test_invalid_parameter_values_raise_value_error() -> None:
    # Invalid stiffness matrices (asymmetric, indefinite, singular, wrong shape, non-finite)
    for bad_k in (
        [[3.0, -1.0], [0.0, 3.0]],  # asymmetric
        [[1.0, 2.0], [2.0, 1.0]],  # indefinite (lambda_min = -1)
        [[1.0, -1.0], [-1.0, 1.0]],  # singular (lambda_min = 0)
        [[3.0, -1.0, 0.0], [-1.0, 3.0, 0.0]],
        [[float("nan"), 0.0], [0.0, 1.0]],
    ):
        with pytest.raises(ValueError):
            solve_truss_fea_classical(stiffness_matrix=bad_k)

    # Invalid load vectors
    for bad_f in ([0.0, 0.0], [1.0], [1.0, 0.0, 0.0], [float("inf"), 0.0]):
        with pytest.raises(ValueError):
            solve_truss_fea_classical(load_vector=bad_f)

    # Invalid HHL C and evolution time
    with pytest.raises(ValueError):
        build_hhl_2dof_circuit(constant_c=0.0)
    with pytest.raises(ValueError):
        build_hhl_2dof_circuit(constant_c=2.5)  # > lambda_min = 2.0
    with pytest.raises(ValueError):
        build_hhl_2dof_circuit(evolution_time=0.0)
    with pytest.raises(ValueError):
        solve_truss_hhl(shots=0)
    with pytest.raises(ValueError):
        solve_truss_hhl(seed=-1)

    # Invalid scaling / VQE / QAOA params
    with pytest.raises(ValueError):
        analyze_hhl_condition_number_scaling(kappa_values=[0.5, 2.0])
    with pytest.raises(ValueError):
        analyze_hhl_condition_number_scaling(kappa_values=[2.0])
    with pytest.raises(ValueError):
        analyze_hhl_condition_number_scaling(kappa_values=[2.0, 2.0])
    with pytest.raises(ValueError):
        analyze_hhl_condition_number_scaling(target_epsilon=1.0)
    with pytest.raises(ValueError):
        simulate_hhl_shot_convergence(shot_counts=np.array([[200, 2000]]))
    with pytest.raises(ValueError):
        simulate_hhl_shot_convergence(shot_counts=[[200, 2000]])  # type: ignore[list-item]
    with pytest.raises(ValueError):
        evaluate_vqe_energy(float("nan"))
    with pytest.raises(ValueError):
        solve_truss_vqls(scale_init=0.0)
    with pytest.raises(ValueError):
        evaluate_truss_qubo_cost(2, 0)
    with pytest.raises(ValueError):
        evaluate_truss_qubo_cost(0, -1)
    with pytest.raises(ValueError):
        build_qaoa_truss_circuit([], [])
    with pytest.raises(ValueError):
        build_qaoa_truss_circuit([0.4, 0.5], [0.3])
    with pytest.raises(ValueError):
        solve_truss_qaoa(p=0)


def test_numpy_scalar_inputs_accepted_cleanly() -> None:
    ev = evaluate_vqe_energy(np.float64(0.5 * math.pi), shots=np.int64(1000), seed=np.int64(42))  # type: ignore[arg-type]
    assert ev["energy_statevector"] == pytest.approx(2.0, abs=1e-12)
    assert evaluate_truss_qubo_cost(np.int64(1), np.int64(0)) == 1.0  # type: ignore[arg-type]
    q1 = solve_truss_qaoa(p=np.int64(1), shots=np.int64(1000), seed=np.int64(42))  # type: ignore[arg-type]
    assert q1["optimal_design_prob"] > 0.75


def test_headless_end_to_end_plot_generation(tmp_path: Path) -> None:
    import matplotlib.pyplot as plt

    res = generate_project_03_plots(output_dir=tmp_path)
    p1 = res["hhl_vqe_path"]
    p2 = res["qaoa_path"]

    assert p1 == tmp_path / "project_03_hhl_vqe_truss.png"
    assert p2 == tmp_path / "project_03_qaoa_truss_sizing.png"
    for png_path in (p1, p2):
        assert png_path.exists()
        assert png_path.stat().st_size > 20_000
        assert png_path.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"

    # Also test direct plot helper functions
    fig1 = plot_hhl_and_vqe_truss(res["hhl_results"], res["vqe_results"], res["vqls_results"])
    plt.close(fig1)
    fig2 = plot_qaoa_truss_sizing(res["qaoa_p1_results"], res["qaoa_p2_results"], res["kappa_scaling"])
    plt.close(fig2)


def test_project_03_notebook_readme_and_compliance_validity() -> None:
    project_dir = Path(__file__).resolve().parent
    nb_path = project_dir / "notebook.ipynb"
    readme_path = project_dir / "README.md"

    assert nb_path.exists()
    assert readme_path.exists()

    nb = nbformat.read(nb_path, as_version=4)
    nbformat.validate(nb)
    code_cells = [c for c in nb.cells if c.cell_type == "code"]
    assert len(code_cells) >= 4
    img_outputs = 0
    for idx, cell in enumerate(code_cells):
        assert cell.execution_count is not None, f"Code cell {idx} was not executed."
        for output in cell.outputs:
            assert output.get("output_type") != "error", (
                f"Code cell {idx} recorded an error: {output.get('ename')}: {output.get('evalue')}"
            )
            if output.get("output_type") == "display_data" and "image/png" in output.get("data", {}):
                img_outputs += 1
    assert img_outputs >= 2, f"Expected >= 2 embedded PNG plots in notebook, found {img_outputs}."

    # Verify zero escaped pipe '\\|' inside Markdown table inline math in README.md and notebook
    inline_math_re = re.compile(r"\$([^$\n]+)\$")
    md_sources = [("README.md", readme_path.read_text(encoding="utf-8"))]
    for idx, cell in enumerate(nb.cells):
        if cell.cell_type == "markdown":
            md_sources.append((f"notebook.ipynb:cell[{idx}]", cell.source))

    for label, text in md_sources:
        for lineno, line in enumerate(text.splitlines(), start=1):
            if line.lstrip().startswith("|"):
                for math_expr in inline_math_re.findall(line):
                    assert r"\|" not in math_expr, (
                        f"Found '\\|' inside Markdown table math in {label}:{lineno}: ${math_expr}$"
                    )
