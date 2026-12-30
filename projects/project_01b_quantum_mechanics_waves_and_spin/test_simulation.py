"""Pytest verification suite for Project 1B (Wavefunctions, Spin-1/2 & Tunneling)."""

from __future__ import annotations

import math
import re
from pathlib import Path

import matplotlib
import nbformat
import numpy as np
import pytest

from projects.project_01b_quantum_mechanics_waves_and_spin.simulation import (
    double_slit_probability_profile,
    exact_rectangular_barrier_transmission,
    generate_project_01b_plots,
    main,
    photoelectric_kinetic_energy_ev,
    simulate_larmor_precession,
    simulate_sequential_stern_gerlach,
    simulate_tdse_tunneling_crank_nicolson,
    solve_1d_tise_fd,
    transmon_cosine_well_levels,
    verify_larmor_qiskit_statevector,
    verify_stern_gerlach_qiskit_statevector,
)
from projects.project_01b_quantum_mechanics_waves_and_spin.university_extensions import (
    coherent_state_poisson_probs,
    evaluate_trine_povm,
    generate_wave_a_plots,
    hydrogen_energy_ev,
    hydrogen_radial_probability_density,
    kronig_penney_bloch_bands,
    perturbation_2nd_order_infinite_well_step,
    trine_povm_elements,
    two_particle_box_joint_density,
    verify_heisenberg_schrodinger_equivalence,
)

matplotlib.use("Agg")


def test_photoelectric_threshold_and_numpy_scalar_support() -> None:
    assert photoelectric_kinetic_energy_ev(0.0, 2.0) == 0.0
    assert photoelectric_kinetic_energy_ev(1.99, 2.0) == 0.0
    assert photoelectric_kinetic_energy_ev(2.0, 2.0) == pytest.approx(0.0, abs=1e-15)
    assert photoelectric_kinetic_energy_ev(3.75, 2.0) == pytest.approx(1.75, abs=1e-15)
    assert photoelectric_kinetic_energy_ev(np.float64(4.5), np.int64(2)) == pytest.approx(
        2.5, abs=1e-15
    )


@pytest.mark.parametrize(
    ("args", "exc_type"),
    [
        ((True, 2.0), TypeError),
        ((3.0, False), TypeError),
        (("3.0", 2.0), TypeError),
        ((3.0, None), TypeError),
        ((-0.1, 2.0), ValueError),
        ((3.0, 0.0), ValueError),
        ((3.0, -1.0), ValueError),
        ((float("nan"), 2.0), ValueError),
        ((float("inf"), 2.0), ValueError),
    ],
)
def test_photoelectric_invalid_inputs_rejected(
    args: tuple[object, object], exc_type: type[Exception]
) -> None:
    with pytest.raises(exc_type):
        photoelectric_kinetic_energy_ev(*args)  # type: ignore[arg-type]


def test_double_slit_coherent_fringes_vs_which_way_flat_sum() -> None:
    d = 0.25e-3
    lam = 500e-9
    dist = 1.0
    fringe_spacing = lam * dist / d  # 2.0 mm
    y = np.linspace(-2.0 * fringe_spacing, 2.0 * fringe_spacing, 4001)

    p_coh = double_slit_probability_profile(y, d, lam, dist, which_way=False)
    p_inc = double_slit_probability_profile(y, d, lam, dist, which_way=True)

    # Central maximum = 1.0, first destructive node at +/- fringe_spacing/2 = 0.0
    center_idx = len(y) // 2
    assert p_coh[center_idx] == pytest.approx(1.0, abs=1e-12)
    p_node = double_slit_probability_profile([0.5 * fringe_spacing], d, lam, dist, which_way=False)
    assert p_node[0] == pytest.approx(0.0, abs=1e-15)

    # Which-way detector destroys interference into flat 0.5 with identical mean flux
    np.testing.assert_allclose(p_inc, 0.5, atol=1e-15)
    assert float(np.trapezoid(p_coh, y)) == pytest.approx(float(np.trapezoid(p_inc, y)), abs=1e-6)

    # Empty y array edge case
    assert double_slit_probability_profile([], d, lam, dist).size == 0


def test_double_slit_invalid_inputs_rejected() -> None:
    with pytest.raises(TypeError):
        double_slit_probability_profile([0.0], 1e-3, 5e-7, 1.0, which_way=1)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        double_slit_probability_profile([True], 1e-3, 5e-7, 1.0)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        double_slit_probability_profile([True, 1.0], 1e-3, 5e-7, 1.0)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        double_slit_probability_profile((False, 0.0), 1e-3, 5e-7, 1.0)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        double_slit_probability_profile([float("nan")], 1e-3, 5e-7, 1.0)
    with pytest.raises(ValueError):
        double_slit_probability_profile([0.0], 0.0, 5e-7, 1.0)
    with pytest.raises(ValueError):
        double_slit_probability_profile([0.0], 1e-3, -5e-7, 1.0)
    with pytest.raises(ValueError):
        double_slit_probability_profile([[0.0]], 1e-3, 5e-7, 1.0)  # type: ignore[arg-type]


def test_sequential_stern_gerlach_three_stage_and_tilted_angles() -> None:
    # +Z -> +X -> -Z gives 0.5 of surviving at +X->-Z and 0.25 cumulative
    seq = simulate_sequential_stern_gerlach([(0.0, 1), (90.0, 1), (0.0, -1)])
    np.testing.assert_allclose(seq["stage_fractions"], [1.0, 0.5, 0.5], atol=1e-14)
    np.testing.assert_allclose(seq["cumulative_fractions"], [1.0, 0.5, 0.25], atol=1e-14)
    assert seq["final_fraction"] == pytest.approx(0.25, abs=1e-14)

    # Tilt theta = 60 deg from +Z gives 0.75 (+) and 0.25 (-)
    sg_plus = simulate_sequential_stern_gerlach([(np.float64(60.0), np.int64(1))])
    sg_minus = simulate_sequential_stern_gerlach([(60.0, -1)])
    assert sg_plus["final_fraction"] == pytest.approx(0.75, abs=1e-14)
    assert sg_minus["final_fraction"] == pytest.approx(0.25, abs=1e-14)

    # Arbitrary tilt angles always sum to 1.0
    for angle in (-135.0, -37.5, 0.0, 45.0, 123.4, 180.0):
        p_p = simulate_sequential_stern_gerlach([(angle, 1)])["final_fraction"]
        p_m = simulate_sequential_stern_gerlach([(angle, -1)])["final_fraction"]
        assert p_p + p_m == pytest.approx(1.0, abs=1e-14)

    # Orthogonal blocker +Z -> -Z extinguishes beam
    blocked = simulate_sequential_stern_gerlach([(0.0, 1), (0.0, -1)])
    assert blocked["final_fraction"] == pytest.approx(0.0, abs=1e-15)

    # Empty stage sequence transmits 100%
    empty = simulate_sequential_stern_gerlach([])
    assert empty["final_fraction"] == pytest.approx(1.0, abs=1e-15)
    assert empty["stage_fractions"] == []


def test_stern_gerlach_qiskit_crosscheck_and_validation() -> None:
    qk = verify_stern_gerlach_qiskit_statevector([(0.0, 1), (60.0, 1), (90.0, -1), (0.0, 1)])
    assert qk["max_prob_diff"] < 1e-12

    with pytest.raises(TypeError):
        simulate_sequential_stern_gerlach([(0.0, True)])  # type: ignore[list-item]
    with pytest.raises(TypeError):
        simulate_sequential_stern_gerlach([(0.0, 1.0)])  # type: ignore[list-item]
    with pytest.raises(ValueError):
        simulate_sequential_stern_gerlach([(0.0, 0)])
    with pytest.raises(ValueError):
        simulate_sequential_stern_gerlach([(float("nan"), 1)])
    with pytest.raises(ValueError):
        simulate_sequential_stern_gerlach([(0.0, 1)], initial_state=[1.0, 1.0])
    with pytest.raises(TypeError):
        simulate_sequential_stern_gerlach([(0.0, 1)], initial_state=[True, 0.0j])

    # Complex-valued initial_state |+i> = [1, i]/sqrt(2) -> 50% on +X
    sg_complex = simulate_sequential_stern_gerlach(
        [(90.0, 1)], initial_state=[1.0 / math.sqrt(2.0), 1.0j / math.sqrt(2.0)]
    )
    assert sg_complex["final_fraction"] == pytest.approx(0.5, abs=1e-14)


def test_larmor_precession_exact_unitary_and_qiskit_verification() -> None:
    omega0 = 3.2
    hbar = 1.5
    t = np.linspace(0.0, 2.0 * math.pi / omega0, 41)

    res = simulate_larmor_precession(t, omega0, hbar=hbar)
    np.testing.assert_allclose(res["x_expectation"], np.cos(omega0 * t), atol=1e-13)
    np.testing.assert_allclose(res["y_expectation"], np.sin(omega0 * t), atol=1e-13)
    np.testing.assert_allclose(res["z_expectation"], 0.0, atol=1e-14)
    np.testing.assert_allclose(res["sx_expectation"], 0.5 * hbar * np.cos(omega0 * t), atol=1e-13)
    np.testing.assert_allclose(res["sy_expectation"], 0.5 * hbar * np.sin(omega0 * t), atol=1e-13)
    np.testing.assert_allclose(res["norm_sq"], 1.0, atol=1e-14)

    for u_t in res["unitaries"]:
        np.testing.assert_allclose(u_t.conj().T @ u_t, np.eye(2), atol=1e-13)

    qk = verify_larmor_qiskit_statevector(t, omega0, hbar=hbar)
    assert qk["max_expectation_diff"] < 1e-12
    np.testing.assert_allclose(qk["qiskit_norm_sq"], 1.0, atol=1e-14)

    # Empty times array edge case & mixed bool+float rejection
    empty = simulate_larmor_precession([], omega0)
    assert empty["t"].size == 0
    with pytest.raises(TypeError):
        simulate_larmor_precession([False, 0.5], omega0)  # type: ignore[list-item]


def test_tise_infinite_well_ladder_normalization_and_center_probability() -> None:
    length = 2.0
    mass = 1.5
    hbar = 1.2
    res = solve_1d_tise_fd(
        0.0, length, 501, lambda x: np.zeros_like(x), n_states=4, mass=mass, hbar=hbar
    )

    x = res["x"]
    n_idx = np.arange(1, 5, dtype=float)
    expected_e = (n_idx**2) * (math.pi**2) * (hbar**2) / (2.0 * mass * (length**2))
    np.testing.assert_allclose(res["energies"], expected_e, rtol=1e-4)

    # 1:4:9 energy ladder
    ratios = res["energies"][:3] / res["energies"][0]
    np.testing.assert_allclose(ratios, [1.0, 4.0, 9.0], rtol=2e-4)

    # Normalization & orthonormality
    np.testing.assert_allclose(res["norms"], 1.0, atol=1e-12)
    for i in range(4):
        for j in range(i + 1, 4):
            overlap = float(np.trapezoid(res["psi"][i] * res["psi"][j], x))
            assert abs(overlap) < 1e-10

    # Center-half probability P(0.25L..0.75L) == 1/2 + 1/pi
    mask = (x >= 0.25 * length) & (x <= 0.75 * length)
    p_center = float(np.trapezoid(res["prob_density"][0, mask], x[mask]))
    assert p_center == pytest.approx(0.5 + 1.0 / math.pi, abs=1e-4)

    # Heisenberg uncertainty product >= hbar / 2
    assert np.all(res["uncertainty_product"] >= 0.5 * hbar - 1e-12)


def test_tise_finite_well_evanescent_penetration_and_array_input() -> None:
    a_half = 0.5
    v0 = 40.0
    x_grid = np.linspace(-3.0, 3.0, 601)
    v_arr = np.where(np.abs(x_grid) <= a_half, 0.0, v0)

    res_fn = solve_1d_tise_fd(-3.0, 3.0, 601, lambda x: np.where(np.abs(x) <= a_half, 0.0, v0), n_states=3)
    res_arr = solve_1d_tise_fd(-3.0, 3.0, 601, v_arr, n_states=3)
    np.testing.assert_allclose(res_fn["energies"], res_arr["energies"], atol=1e-13)

    inf_well = solve_1d_tise_fd(-a_half, a_half, 401, lambda x: np.zeros_like(x), n_states=1)
    assert res_fn["energies"][0] < inf_well["energies"][0]

    wall_mask = np.abs(res_fn["x"]) > a_half
    p_wall = float(np.trapezoid(res_fn["prob_density"][0, wall_mask], res_fn["x"][wall_mask]))
    assert p_wall > 0.05
    assert np.all(res_fn["uncertainty_product"] >= 0.5 - 1e-12)


def test_tise_qho_ladder_and_heisenberg_saturation() -> None:
    mass = 1.3
    omega = 2.0
    hbar = 0.8
    res = solve_1d_tise_fd(
        -8.0,
        8.0,
        601,
        lambda x: 0.5 * mass * (omega**2) * (x**2),
        n_states=5,
        mass=mass,
        hbar=hbar,
    )
    expected_e = hbar * omega * (np.arange(5, dtype=float) + 0.5)
    np.testing.assert_allclose(res["energies"], expected_e, rtol=1e-3)

    # Ground state saturates dx * dp == 0.5 * hbar
    assert res["uncertainty_product"][0] == pytest.approx(0.5 * hbar, rel=1e-5, abs=1e-6)
    expected_products = hbar * (np.arange(5, dtype=float) + 0.5)
    np.testing.assert_allclose(res["uncertainty_product"], expected_products, rtol=1e-4)
    assert np.all(res["uncertainty_product"] >= 0.5 * hbar - 1e-12)


def test_tise_invalid_inputs_rejected() -> None:
    with pytest.raises(ValueError):
        solve_1d_tise_fd(1.0, 1.0, 51, lambda x: np.zeros_like(x))
    with pytest.raises(ValueError):
        solve_1d_tise_fd(0.0, 1.0, 10, lambda x: np.zeros_like(x), n_states=9)
    with pytest.raises(TypeError):
        solve_1d_tise_fd(0.0, 1.0, True, lambda x: np.zeros_like(x))  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        solve_1d_tise_fd(0.0, 1.0, 51, np.zeros(50))
    with pytest.raises(ValueError):
        solve_1d_tise_fd(0.0, 1.0, 51, lambda x: np.full_like(x, float("nan")))
    with pytest.raises(TypeError):
        solve_1d_tise_fd(0.0, 1.0, 7, [True, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], n_states=2)  # type: ignore[list-item]
    with pytest.raises(TypeError):
        solve_1d_tise_fd(
            0.0,
            1.0,
            7,
            lambda x: [False, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],  # type: ignore[arg-type, return-value]
            n_states=2,
        )


def test_analytical_rectangular_barrier_all_regimes_and_benchmarks() -> None:
    # V0 = 2E, kappa*a = 2.0 -> T ~ 0.07065; kappa*a = 4.0 -> T ~ 0.001341
    res_2 = exact_rectangular_barrier_transmission(0.5, 1.0, 2.0)
    assert res_2["regime"] == "tunneling"
    assert res_2["T"] == pytest.approx(1.0 / (math.cosh(2.0) ** 2), abs=1e-14)
    assert res_2["T"] == pytest.approx(0.07065, abs=1e-4)
    assert res_2["R"] + res_2["T"] == pytest.approx(1.0, abs=1e-15)

    res_4 = exact_rectangular_barrier_transmission(0.5, 1.0, 4.0)
    assert res_4["T"] == pytest.approx(1.0 / (math.cosh(4.0) ** 2), abs=1e-14)
    assert res_4["T"] == pytest.approx(0.001341, abs=1e-5)

    # E == V0 limit: (1 + m * V0 * a^2 / (2 * hbar^2))^-1 and continuity across E -> V0
    v0, a, m, hbar = 3.0, 1.4, 2.0, 1.1
    expected_thresh = 1.0 / (1.0 + m * v0 * (a**2) / (2.0 * (hbar**2)))
    res_eq = exact_rectangular_barrier_transmission(v0, v0, a, mass=m, hbar=hbar)
    assert res_eq["regime"] == "threshold"
    assert res_eq["T"] == pytest.approx(expected_thresh, abs=1e-14)
    assert exact_rectangular_barrier_transmission(v0 - 1e-7, v0, a, mass=m, hbar=hbar)[
        "T"
    ] == pytest.approx(expected_thresh, abs=1e-6)
    assert exact_rectangular_barrier_transmission(v0 + 1e-7, v0, a, mass=m, hbar=hbar)[
        "T"
    ] == pytest.approx(expected_thresh, abs=1e-6)

    # Over-barrier Ramsauer-Townsend resonance: k2 * a = pi -> T == 1.0
    a_res = 1.0
    e_res = v0 + (math.pi**2) * (hbar**2) / (2.0 * m * (a_res**2))
    res_over = exact_rectangular_barrier_transmission(e_res, v0, a_res, mass=m, hbar=hbar)
    assert res_over["regime"] == "over_barrier"
    assert res_over["T"] == pytest.approx(1.0, abs=1e-13)

    # Boundary & overflow-safe extreme barrier checks
    assert exact_rectangular_barrier_transmission(0.0, 1.0, 1.0)["T"] == 0.0
    assert exact_rectangular_barrier_transmission(1.0, 0.0, 1.0)["T"] == 1.0
    assert exact_rectangular_barrier_transmission(1.0, 2.0, 0.0)["T"] == 1.0
    res_thick = exact_rectangular_barrier_transmission(0.5, 1.0, 500.0)
    assert res_thick["T"] == 0.0 and res_thick["R"] == 1.0

    # Scale invariance for very small V0 (E = 0.5 * V0 must stay in tunneling regime, not threshold)
    res_small = exact_rectangular_barrier_transmission(5e-14, 1e-13, 1e7)
    assert res_small["regime"] == "tunneling"
    assert res_small["T"] == pytest.approx(1.0 / (math.cosh(res_small["kappa_a"]) ** 2), abs=1e-12)


def test_crank_nicolson_tdse_unitarity_and_probability_partition() -> None:
    res = simulate_tdse_tunneling_crank_nicolson()

    # Norm preserved < 1e-10 at EVERY single step
    assert res["max_norm_drift"] < 1e-10
    np.testing.assert_allclose(res["norms"], 1.0, atol=1e-10)

    # Exact probability partition R + I + T == 1.0 at every step and final state
    total_hist = res["reflection_history"] + res["inside_history"] + res["transmission_history"]
    np.testing.assert_allclose(total_hist, 1.0, atol=1e-10)
    assert res["reflection_prob"] + res["inside_prob"] + res["transmission_prob"] == pytest.approx(
        1.0, abs=1e-12
    )
    assert 0.05 < res["transmission_prob"] < 0.30
    assert 0.70 < res["reflection_prob"] < 0.95


def test_crank_nicolson_tdse_free_barrier_and_zero_steps_edge_cases() -> None:
    # Free propagation (V0 = 0): packet passes cleanly past barrier region
    free_res = simulate_tdse_tunneling_crank_nicolson(barrier_height=0.0)
    assert free_res["max_norm_drift"] < 1e-10
    assert free_res["transmission_prob"] > 0.99
    assert free_res["reflection_prob"] < 1e-4

    # Zero time steps edge case
    zero_res = simulate_tdse_tunneling_crank_nicolson(n_steps=0)
    assert zero_res["norms"].size == 1
    assert zero_res["norms"][0] == pytest.approx(1.0, abs=1e-12)

    # Zero-width barrier (barrier_width=0.0) with V0 > 0 must act as free propagation
    zero_width_res = simulate_tdse_tunneling_crank_nicolson(barrier_width=0.0, barrier_height=1000.0)
    assert zero_width_res["max_norm_drift"] < 1e-10
    assert zero_width_res["transmission_prob"] > 0.99
    assert zero_width_res["reflection_prob"] < 1e-4

    # Underflowing initial wavepacket norm raises ValueError cleanly
    with pytest.raises(ValueError):
        simulate_tdse_tunneling_crank_nicolson(x0=-0.35, sigma0=1e-6, n_steps=1, n_points=51)

    with pytest.raises(ValueError):
        simulate_tdse_tunneling_crank_nicolson(x0=40.0)
    with pytest.raises(TypeError):
        simulate_tdse_tunneling_crank_nicolson(n_steps=True)  # type: ignore[arg-type]


def test_transmon_cosine_well_negative_anharmonicity_and_validation() -> None:
    tr = transmon_cosine_well_levels(e_j=15.0, e_c=0.3, n_levels=4)
    assert tr["omega_12"] < tr["omega_01"]
    assert tr["omega_01"] < tr["harmonic_spacing"]
    assert tr["anharmonicity"] < 0.0
    assert tr["anharmonicity"] == pytest.approx(-0.345, abs=0.05)

    # Phase-space wavefunctions are normalized on [-pi, pi]
    norms = np.trapezoid(tr["psi_phi"] ** 2, tr["phi"], axis=1)
    np.testing.assert_allclose(norms, 1.0, atol=1e-10)

    with pytest.raises(ValueError):
        transmon_cosine_well_levels(0.0, 0.3)
    with pytest.raises(ValueError):
        transmon_cosine_well_levels(15.0, 0.3, n_levels=2)
    with pytest.raises(TypeError):
        transmon_cosine_well_levels(True, 0.3)  # type: ignore[arg-type]

    # Extreme regimes: Cooper-pair box (EJ/EC < 1) and high level count (n_levels > 20)
    cpb = transmon_cosine_well_levels(e_j=0.1, e_c=1.0, n_levels=5)
    assert cpb["omega_12"] < cpb["omega_01"]
    assert cpb["anharmonicity"] < 0.0
    many = transmon_cosine_well_levels(e_j=15.0, e_c=0.3, n_levels=25)
    assert many["energies"].size == 25
    assert many["omega_12"] < many["omega_01"]


def test_headless_plot_generation_and_cli_entry_point(tmp_path: Path) -> None:
    res = generate_project_01b_plots(output_dir=tmp_path, dpi=100)
    assert len(res["paths"]) == 6
    for path in res["paths"]:
        assert path.exists() and path.stat().st_size > 5_000

    out_cli = tmp_path / "cli_out"
    main(["--plots", "--output-dir", str(out_cli)])
    expected_names = [
        "lesson_qm_01_double_slit_photoelectric.png",
        "lesson_qm_02_stern_gerlach_larmor.png",
        "lesson_qm_03_wells_and_modes.png",
        "lesson_qm_04_tunneling_qho_transmon.png",
        "project_01b_tdse_tunneling_wavepacket.png",
        "project_01b_qho_and_sg_verification.png",
    ]
    for name in expected_names:
        assert (out_cli / name).exists()


def test_project_01b_notebook_executed_cleanly_and_no_collision_words() -> None:
    proj_dir = Path(__file__).resolve().parent
    nb_path = proj_dir / "notebook.ipynb"
    assert nb_path.exists()
    nb = nbformat.read(nb_path, as_version=4)
    nbformat.validate(nb)

    code_cells = [c for c in nb.cells if c.cell_type == "code"]
    assert len(code_cells) >= 5
    for idx, cell in enumerate(code_cells):
        assert cell.execution_count is not None, f"Code cell {idx} was not executed."
        assert cell.outputs, f"Code cell {idx} has empty outputs."
        for output in cell.outputs:
            assert output.get("output_type") != "error", (
                f"Code cell {idx} raised an error: {output.get('ename')}: {output.get('evalue')}"
            )

    # Guard against chatbot off-topic collision words in Project 1B files
    forbidden = ("population", "cake", "keanu", "burnout", "retirement", "florida", "flask", "stripe")
    pattern = re.compile(r"\b(" + "|".join(forbidden) + r")\b", re.IGNORECASE)
    for name in ("simulation.py", "README.md", "notebook.ipynb"):
        file_path = proj_dir / name
        text = file_path.read_text(encoding="utf-8", errors="ignore")
        match = pattern.search(text)
        assert match is None, f"Collision word {match.group(0)!r} found in {file_path.name}"


def test_university_extensions_heisenberg_povm_hydrogen_perturbation_and_bloch(tmp_path: Path) -> None:
    # 1. Heisenberg vs Schrodinger expectation invariance + trine POVM completeness
    h = np.array([[0.0, 0.5], [0.5, 0.0]], dtype=np.complex128)
    z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
    times = np.linspace(0.0, 2.0 * math.pi, 41)
    eq = verify_heisenberg_schrodinger_equivalence(h, z, np.array([1.0, 0.0]), times)
    assert float(eq["max_diff"][0]) < 1e-12

    elems = trine_povm_elements()
    np.testing.assert_allclose(sum(elems), np.eye(2), atol=1e-12)
    probs = evaluate_trine_povm(np.array([1.0, 0.0]))
    assert float(np.sum(probs)) == pytest.approx(1.0, abs=1e-12)
    np.testing.assert_allclose(probs, [2.0 / 3.0, 1.0 / 6.0, 1.0 / 6.0], atol=1e-12)

    # 2. Hydrogen energies, radial probability normalizations, and fermion Pauli diagonal
    assert hydrogen_energy_ev(1) == pytest.approx(-13.6057, abs=1e-6)
    assert hydrogen_energy_ev(2) == pytest.approx(-3.401425, abs=1e-6)
    assert hydrogen_energy_ev(3) == pytest.approx(-1.511744, abs=1e-5)

    r_grid = np.linspace(0.0, 60.0, 6001)
    for n, ell in ((1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (3, 2)):
        p_r = hydrogen_radial_probability_density(n, ell, r_grid)
        assert float(np.trapezoid(p_r, r_grid)) == pytest.approx(1.0, abs=1e-4)

    x_grid = np.linspace(0.0, 1.0, 101)
    d_ferm = two_particle_box_joint_density(x_grid, x_grid, kind="fermion")
    d_bos = two_particle_box_joint_density(x_grid, x_grid, kind="boson")
    np.testing.assert_allclose(np.diag(d_ferm), 0.0, atol=1e-12)
    assert float(np.max(np.diag(d_bos))) > 1.0

    # 3. Rayleigh-Schrodinger PT, Coherent State Poisson stats & Bloch gap
    pt_small = perturbation_2nd_order_infinite_well_step(v0=0.4, n_levels=30)
    assert abs(pt_small["E1_pt2"] - pt_small["E1_exact"]) < abs(pt_small["E1_pt1"] - pt_small["E1_exact"])

    cs = coherent_state_poisson_probs(2.0 + 0.0j, n_max=30)
    assert float(np.sum(cs)) == pytest.approx(1.0, abs=1e-10)
    assert cs[4] == pytest.approx(math.exp(-4.0) * (4.0**4) / 24.0, abs=1e-12)

    bands = kronig_penney_bloch_bands(v_strength=2.5)
    assert float(np.nanmin(bands["band2_energy"])) > float(np.nanmax(bands["band1_energy"]))

    out_plots = generate_wave_a_plots(output_dir=tmp_path)
    assert len(out_plots) == 3
    for p in out_plots:
        assert p.exists() and p.stat().st_size > 10_000
