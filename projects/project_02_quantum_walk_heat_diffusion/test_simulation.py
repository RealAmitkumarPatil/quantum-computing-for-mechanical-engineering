"""Pytest verification suite for Project 2 (Discrete-Time Quantum Walk vs. 1D Heat Diffusion)."""

from __future__ import annotations

import math
import re
from pathlib import Path

import matplotlib
import nbformat
import numpy as np
import pytest

from projects.project_02_quantum_walk_heat_diffusion.simulation import (
    ASYMPTOTIC_HADAMARD_SPEED,
    MAX_QISKIT_STATEVECTOR_SITES,
    build_quantum_walk_circuit,
    fit_spreading_exponent,
    generate_project_02_plots,
    plot_profiles,
    plot_spreading_scaling,
    simulate_heat_diffusion_1d,
    simulate_quantum_walk_1d,
    verify_quantum_walk_against_qiskit,
)

matplotlib.use("Agg")  # Headless backend for automated test execution


def test_heat_diffusion_conserves_mass_symmetry_and_matches_exact_variance() -> None:
    res = simulate_heat_diffusion_1d(n_steps=60, alpha=0.25, dt=1.0, dx=1.0, boundary="neumann")

    assert res["r"] == pytest.approx(0.25, abs=1e-15)
    # Exact thermal mass conservation across all steps
    np.testing.assert_allclose(res["total_mass"], 1.0, atol=1e-14)
    assert res["max_mass_drift"] < 1e-13

    # Non-negativity and zero boundary leakage on automatic wide grid
    assert np.all(res["history"] >= 0.0)
    assert float(np.max(res["boundary_mass"])) == 0.0

    # Exact mirror symmetry and zero mean
    np.testing.assert_allclose(res["mean_x"], 0.0, atol=1e-14)
    np.testing.assert_allclose(res["final_profile"], res["final_profile"][::-1], atol=1e-15)

    # Exact discrete FTCS variance: sigma^2(t) = 2 * r * t = 2 * alpha * t
    expected_var = 2.0 * res["r"] * res["steps"]
    np.testing.assert_allclose(res["variance"], expected_var, atol=1e-12)
    np.testing.assert_allclose(res["sigma"], np.sqrt(expected_var), atol=1e-12)
    assert res["sigma"][40] == pytest.approx(math.sqrt(20.0), abs=1e-12)


def test_heat_diffusion_physical_units_and_cfl_limit_r_half() -> None:
    # Realistic SI units (e.g., aluminum thermal diffusivity alpha = 9.7e-5 m^2/s)
    alpha = 9.7e-5
    dx = 0.01
    dt = 0.25  # r = 9.7e-5 * 0.25 / 1e-4 = 0.2425 <= 0.5
    res = simulate_heat_diffusion_1d(n_steps=25, alpha=alpha, dt=dt, dx=dx)

    assert res["r"] == pytest.approx(alpha * dt / (dx**2), abs=1e-15)
    np.testing.assert_allclose(res["total_mass"], 1.0, atol=1e-14)
    np.testing.assert_allclose(res["variance"], 2.0 * alpha * res["t"], atol=1e-14)

    # Exact CFL stability limit r = 0.5 must be accepted and stay stable/conserved
    res_limit = simulate_heat_diffusion_1d(n_steps=30, alpha=0.5, dt=1.0, dx=1.0)
    assert res_limit["r"] == pytest.approx(0.5, abs=1e-15)
    np.testing.assert_allclose(res_limit["total_mass"], 1.0, atol=1e-14)
    assert np.all(res_limit["history"] >= 0.0)
    np.testing.assert_allclose(res_limit["variance"], 2.0 * 0.5 * res_limit["steps"], atol=1e-12)


@pytest.mark.parametrize("boundary", ["neumann", "periodic"])
def test_heat_diffusion_narrow_grid_still_conserves_mass_exactly(boundary: str) -> None:
    """Even after heat hits boundaries on a short rod/ring, total mass stays 1.0 to machine precision."""
    res = simulate_heat_diffusion_1d(
        n_steps=50, alpha=0.3, dt=1.0, dx=1.0, n_half=4, boundary=boundary
    )
    np.testing.assert_allclose(res["total_mass"], 1.0, atol=1e-14)
    np.testing.assert_allclose(res["mean_x"], 0.0, atol=1e-14)
    assert np.all(res["history"] >= 0.0)
    # Approaching uniform equilibrium 1 / n_sites
    expected_eq = 1.0 / (2 * 4 + 1)
    assert np.max(np.abs(res["final_profile"] - expected_eq)) < 0.02


def test_heat_diffusion_zero_steps_and_zero_diffusivity_edge_cases() -> None:
    res_zero_steps = simulate_heat_diffusion_1d(n_steps=0, alpha=0.25)
    assert res_zero_steps["history"].shape[0] == 1
    assert res_zero_steps["total_mass"][0] == pytest.approx(1.0, abs=1e-15)
    assert res_zero_steps["sigma"][0] == pytest.approx(0.0, abs=1e-15)

    res_zero_alpha = simulate_heat_diffusion_1d(n_steps=15, alpha=0.0, dt=1.0, dx=1.0)
    assert res_zero_alpha["r"] == 0.0
    np.testing.assert_allclose(res_zero_alpha["total_mass"], 1.0, atol=1e-15)
    np.testing.assert_allclose(res_zero_alpha["sigma"], 0.0, atol=1e-15)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"alpha": 0.51, "dt": 1.0, "dx": 1.0},  # r = 0.51 > 0.5
        {"alpha": 0.500001, "dt": 1.0, "dx": 1.0},  # Just above CFL boundary
        {"alpha": 0.25, "dt": 2.5, "dx": 1.0},  # r = 0.625 > 0.5
        {"alpha": 0.1, "dt": 1.0, "dx": 0.4},  # r = 0.625 > 0.5
        {"alpha": -0.1},
        {"dt": 0.0},
        {"dt": -1.0},
        {"dx": 0.0},
        {"dx": -0.5},
        {"alpha": float("nan")},
        {"alpha": float("inf")},
        {"dt": float("nan")},
        {"dx": float("inf")},
        {"n_steps": -1},
        {"n_half": 0},
        {"n_half": -3},
        {"boundary": "dirichlet"},
    ],
)
def test_heat_diffusion_cfl_and_invalid_values_raise_value_error(kwargs: dict[str, object]) -> None:
    with pytest.raises(ValueError):
        simulate_heat_diffusion_1d(**kwargs)  # type: ignore[arg-type]


def test_quantum_walk_conservation_symmetry_parity_and_analytic_step_3() -> None:
    res = simulate_quantum_walk_1d(n_steps=60)

    # Strict probability conservation across every step
    np.testing.assert_allclose(res["total_prob"], 1.0, atol=1e-14)
    assert res["max_prob_drift"] < 1e-13
    assert np.all(res["history"] >= 0.0)

    # Exact symmetry for symmetric coin (|0> + i|1>) / sqrt(2)
    np.testing.assert_allclose(res["mean_x"], 0.0, atol=1e-13)
    for step_idx in (0, 1, 2, 3, 20, 40, 60):
        prof = res["history"][step_idx]
        np.testing.assert_allclose(prof, prof[::-1], atol=1e-14)

    # Exact parity: opposite-parity lattice sites have zero probability
    sites = res["sites"]
    for step_idx in (1, 3, 10, 40):
        opp_mask = (sites % 2) != (step_idx % 2)
        np.testing.assert_allclose(res["history"][step_idx, opp_mask], 0.0, atol=1e-15)

    # Exact hand-calculated probabilities at t = 3:
    # P(-3) = 1/8, P(-1) = 3/8, P(+1) = 3/8, P(+3) = 1/8
    center = res["n_half"]
    p3 = res["history"][3]
    assert p3[center - 3] == pytest.approx(0.125, abs=1e-14)
    assert p3[center - 1] == pytest.approx(0.375, abs=1e-14)
    assert p3[center + 1] == pytest.approx(0.375, abs=1e-14)
    assert p3[center + 3] == pytest.approx(0.125, abs=1e-14)

    # Asymptotic Hadamard spreading speed approaches sqrt(1 - 1/sqrt(2)) ~ 0.5412
    assert res["sigma"][60] / 60.0 == pytest.approx(ASYMPTOTIC_HADAMARD_SPEED, rel=0.01)


def test_quantum_walk_asymmetric_coin_and_zero_step_edge_cases() -> None:
    res0 = simulate_quantum_walk_1d(n_steps=0)
    assert res0["total_prob"][0] == pytest.approx(1.0, abs=1e-15)
    assert res0["sigma"][0] == pytest.approx(0.0, abs=1e-15)

    # Coin |0> produces a known left/right-asymmetric Hadamard walk while conserving probability
    res_asym = simulate_quantum_walk_1d(n_steps=20, coin_state=[1.0, 0.0])
    np.testing.assert_allclose(res_asym["total_prob"], 1.0, atol=1e-14)
    assert abs(float(res_asym["mean_x"][-1])) > 1.0


def test_qiskit_4_qubit_exact_statevector_cross_check() -> None:
    check = verify_quantum_walk_against_qiskit(n_sites=8, n_steps=3)

    assert check["n_sites"] == 8
    assert check["n_pos_qubits"] == 3
    assert check["n_total_qubits"] == 4
    assert check["circuit"].num_qubits == 4

    # Strict probability and exact complex amplitude agreement (< 1e-12)
    assert check["max_prob_diff"] < 1e-12
    assert check["max_amplitude_diff"] < 1e-12
    assert check["qiskit_total_prob"] == pytest.approx(1.0, abs=1e-14)
    assert check["numpy_total_prob"] == pytest.approx(1.0, abs=1e-14)

    # Matches analytical t = 3 symmetric distribution centered at site 4 (no wrap-around)
    expected_probs = np.array([0.0, 0.125, 0.0, 0.375, 0.0, 0.375, 0.0, 0.125])
    np.testing.assert_allclose(check["qiskit_probs"], expected_probs, atol=1e-13)
    np.testing.assert_allclose(check["numpy_probs"], expected_probs, atol=1e-13)

    # Also matches the centered unbounded NumPy walk over sites [-3, ..., +3]
    qw_line = simulate_quantum_walk_1d(n_steps=3)
    c = qw_line["n_half"]
    np.testing.assert_allclose(check["qiskit_probs"][1:], qw_line["final_profile"][c - 3 : c + 4], atol=1e-13)


@pytest.mark.parametrize(
    ("n_sites", "n_steps", "coin_state"),
    [
        (2, 3, None),
        (4, 2, None),
        (8, 0, None),
        (8, 5, None),  # Exercises modular periodic wrap-around in Qiskit shift gates
        (16, 4, None),
        (8, 3, [1.0, 0.0]),  # Custom asymmetric initial coin via StatePreparation
        (8, 3, [0.6, 0.8j]),
    ],
)
def test_qiskit_cross_check_multiple_lattices_wraparound_and_coins(
    n_sites: int,
    n_steps: int,
    coin_state: list[complex] | None,
) -> None:
    check = verify_quantum_walk_against_qiskit(
        n_sites=n_sites,
        n_steps=n_steps,
        coin_state=coin_state,
    )
    assert check["max_prob_diff"] < 1e-12
    assert check["max_amplitude_diff"] < 1e-12
    assert check["qiskit_total_prob"] == pytest.approx(1.0, abs=1e-13)


def test_diffusive_vs_ballistic_spreading_exponents() -> None:
    heat = simulate_heat_diffusion_1d(n_steps=60, alpha=0.25, dt=1.0, dx=1.0)
    qw = simulate_quantum_walk_1d(n_steps=60, dx=1.0)

    heat_fit = fit_spreading_exponent(heat["steps"], heat["sigma"], t_min=4, t_max=60)
    qw_fit = fit_spreading_exponent(qw["steps"], qw["sigma"], t_min=4, t_max=60)

    assert 0.47 <= heat_fit["slope"] <= 0.53
    assert heat_fit["slope"] == pytest.approx(0.5, abs=1e-10)
    assert heat_fit["r_squared"] == pytest.approx(1.0, abs=1e-12)

    assert 0.95 <= qw_fit["slope"] <= 1.03
    assert qw_fit["r_squared"] > 0.999

    # Quantum walk spreads dramatically faster than classical diffusion by t = 40 and t = 60
    assert qw["sigma"][40] > 4.0 * heat["sigma"][40]
    assert qw["sigma"][60] > 5.0 * heat["sigma"][60]


def test_boolean_and_type_rejection_across_all_apis() -> None:
    # Heat diffusion type/boolean checks
    for bad_kwargs in (
        {"n_steps": True},
        {"n_steps": 10.5},
        {"alpha": True},
        {"alpha": "0.25"},
        {"dt": False},
        {"dx": True},
        {"n_half": True},
        {"n_half": 5.0},
        {"boundary": 123},
        {"boundary": None},
    ):
        with pytest.raises(TypeError):
            simulate_heat_diffusion_1d(**bad_kwargs)  # type: ignore[arg-type]

    # Quantum walk type/boolean checks
    for bad_kwargs in (
        {"n_steps": False},
        {"n_steps": 4.2},
        {"n_half": True},
        {"dx": True},
        {"coin_state": [True, False]},
        {"coin_state": [1, False]},
        {"coin_state": np.array([True, False])},
        {"coin_state": "01"},
        {"coin_state": 1.0},
    ):
        with pytest.raises(TypeError):
            simulate_quantum_walk_1d(**bad_kwargs)  # type: ignore[arg-type]

    # Qiskit circuit / verifier type/boolean checks
    for bad_kwargs in (
        {"n_sites": True},
        {"n_sites": 8.0},
        {"n_steps": False},
        {"start_site": True},
        {"coin_state": [True, False]},
    ):
        with pytest.raises(TypeError):
            build_quantum_walk_circuit(**bad_kwargs)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            verify_quantum_walk_against_qiskit(**bad_kwargs)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        verify_quantum_walk_against_qiskit(tol=True)  # type: ignore[arg-type]

    # Fitting & plot generator type/boolean checks
    with pytest.raises(TypeError):
        fit_spreading_exponent([True, False], [1.0, 2.0])  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        fit_spreading_exponent([1, 2, 3, 4, 5], [1.0, 2.0, 3.0, 4.0, 5.0], t_min=True)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        generate_project_02_plots(output_dir=123)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        generate_project_02_plots(profile_steps=True)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        generate_project_02_plots(heat_r=False)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        generate_project_02_plots(dpi=True)  # type: ignore[arg-type]


def test_invalid_quantum_walk_and_qiskit_value_errors() -> None:
    # Unnormalized or wrong-length coin states
    for bad_coin in ([1.0, 1.0], [0.0, 0.0], [1.0], [1.0, 0.0, 0.0], [float("nan"), 1.0]):
        with pytest.raises(ValueError):
            simulate_quantum_walk_1d(n_steps=4, coin_state=bad_coin)

    with pytest.raises(ValueError):
        simulate_quantum_walk_1d(n_steps=-1)
    with pytest.raises(ValueError):
        simulate_quantum_walk_1d(n_steps=4, dx=0.0)
    with pytest.raises(ValueError):
        simulate_quantum_walk_1d(n_steps=4, n_half=0)

    # Non-power-of-two n_sites, out-of-range start_site, non-positive tol
    for bad_sites in (0, 1, 3, 6, 10, -8):
        with pytest.raises(ValueError):
            verify_quantum_walk_against_qiskit(n_sites=bad_sites, n_steps=2)

    with pytest.raises(ValueError):
        verify_quantum_walk_against_qiskit(n_sites=8, n_steps=2, start_site=8)
    with pytest.raises(ValueError):
        verify_quantum_walk_against_qiskit(n_sites=8, n_steps=2, start_site=-1)
    with pytest.raises(ValueError):
        verify_quantum_walk_against_qiskit(n_sites=8, n_steps=2, tol=0.0)
    with pytest.raises(ValueError):
        generate_project_02_plots(heat_r=0.0)
    with pytest.raises(ValueError):
        generate_project_02_plots(heat_r=0.6)
    with pytest.raises(ValueError):
        generate_project_02_plots(scaling_min_steps=10, scaling_max_steps=10)


def test_numpy_scalar_inputs_accepted_cleanly() -> None:
    heat = simulate_heat_diffusion_1d(
        n_steps=np.int64(10),  # type: ignore[arg-type]
        alpha=np.float64(0.25),  # type: ignore[arg-type]
        dt=np.float64(1.0),  # type: ignore[arg-type]
        dx=np.float64(1.0),  # type: ignore[arg-type]
    )
    assert heat["n_steps"] == 10
    assert heat["max_mass_drift"] < 1e-14

    qw = simulate_quantum_walk_1d(n_steps=np.int64(10), n_half=np.int64(12))  # type: ignore[arg-type]
    assert qw["n_steps"] == 10
    assert qw["max_prob_drift"] < 1e-14

    check = verify_quantum_walk_against_qiskit(
        n_sites=np.int64(8),  # type: ignore[arg-type]
        n_steps=np.int64(3),  # type: ignore[arg-type]
    )
    assert check["max_prob_diff"] < 1e-12


def test_headless_end_to_end_plot_generation(tmp_path: Path) -> None:
    import matplotlib.pyplot as plt

    res = generate_project_02_plots(output_dir=tmp_path)
    p_profiles = res["profiles_path"]
    p_scaling = res["scaling_path"]

    assert p_profiles == tmp_path / "project_02_heat_vs_qwalk_profiles.png"
    assert p_scaling == tmp_path / "project_02_spreading_scaling.png"
    for png_path in (p_profiles, p_scaling):
        assert png_path.exists()
        assert png_path.stat().st_size > 20_000
        # Valid PNG magic header
        assert png_path.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"

    s = res["summary"]
    assert 0.47 <= s["heat_slope"] <= 0.53
    assert 0.95 <= s["qw_slope"] <= 1.03
    assert s["qiskit_max_prob_diff"] < 1e-12
    assert s["heat_max_mass_drift"] < 1e-13
    assert s["qw_max_prob_drift"] < 1e-13

    # Also test plot helpers directly on odd step and step = 0 edge cases
    fig_odd = plot_profiles(res["heat_results"], res["qw_results"], step=15)
    plt.close(fig_odd)
    fig_zero = plot_profiles(res["heat_results"], res["qw_results"], step=0)
    plt.close(fig_zero)
    fig_sc = plot_spreading_scaling(res["heat_results"], res["qw_results"], t_min=4, t_max=30)
    plt.close(fig_sc)

    with pytest.raises(ValueError):
        plot_profiles(res["heat_results"], res["qw_results"], step=999)
    with pytest.raises(TypeError):
        plot_spreading_scaling(res["heat_results"], res["qw_results"], t_min=True)  # type: ignore[arg-type]


def test_extra_robustness_edge_cases() -> None:
    # dx underflow triggers ValueError (CFL violation) rather than ZeroDivisionError
    with pytest.raises(ValueError):
        simulate_heat_diffusion_1d(n_steps=5, alpha=1e-300, dt=1.0, dx=1e-200)

    # Identical step timestamps cannot fit a power-law slope
    with pytest.raises(ValueError):
        fit_spreading_exponent([4, 4, 4], [1.0, 2.0, 3.0], t_min=4)

    # Negative sigma or negative steps must raise ValueError; non-sequence scalars raise TypeError
    with pytest.raises(ValueError):
        fit_spreading_exponent([1, 2, 3, 4, 5], [1.0, -2.0, 3.0, 4.0, 5.0], t_min=1)
    with pytest.raises(ValueError):
        fit_spreading_exponent([-1, 1, 2, 3, 4], [0.5, 1.0, 2.0, 3.0, 4.0], t_min=1)
    with pytest.raises(TypeError):
        fit_spreading_exponent(None, [1.0, 2.0])  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        fit_spreading_exponent({1, 2, 3}, [1.0, 2.0, 3.0])  # type: ignore[arg-type]

    # Tighter-than-machine-epsilon tolerance actively triggers AssertionError
    with pytest.raises(AssertionError):
        verify_quantum_walk_against_qiskit(n_sites=8, n_steps=3, tol=1e-17)

    # Excessive power-of-2 lattice sizes fail fast before exhausting RAM
    oversized = MAX_QISKIT_STATEVECTOR_SITES * 2
    with pytest.raises(ValueError):
        build_quantum_walk_circuit(n_sites=oversized, n_steps=1)
    with pytest.raises(ValueError):
        verify_quantum_walk_against_qiskit(n_sites=oversized, n_steps=1)


def test_qiskit_custom_coin_global_phases_and_norm_boundary() -> None:
    # Arbitrary complex global phases (including [-1, 0], phase pi) must match exact amplitudes
    for coin in (
        [-1.0, 0.0],
        [1.0j, 0.0],
        [0.0, -1.0j],
        [np.exp(1.0j * 2.1) * 0.6, np.exp(1.0j * 3.4) * 0.8],
        [1.0 + 9e-13, 0.0],
        [1.0 - 9e-13, 0.0],
    ):
        qw = simulate_quantum_walk_1d(n_steps=8, coin_state=coin)
        assert qw["max_prob_drift"] < 1e-14

        check = verify_quantum_walk_against_qiskit(n_sites=8, n_steps=3, coin_state=coin)
        assert check["max_prob_diff"] < 1e-12
        assert check["max_amplitude_diff"] < 1e-12
        assert check["qiskit_total_prob"] == pytest.approx(1.0, abs=1e-14)
        assert check["numpy_total_prob"] == pytest.approx(1.0, abs=1e-14)


def test_extreme_scales_avoid_overflow_underflow_and_nan() -> None:
    # alpha = 0 with tiny dx still has r = 0 and must not falsely trigger CFL error
    h_zero = simulate_heat_diffusion_1d(n_steps=5, alpha=0.0, dt=1.0, dx=1e-200)
    assert h_zero["r"] == 0.0
    np.testing.assert_allclose(h_zero["total_mass"], 1.0, atol=1e-15)
    np.testing.assert_allclose(h_zero["sigma"], 0.0, atol=1e-15)

    # Large matched SI-like scales where alpha*dt and dx^2 would individually overflow still evaluate r = 0.01
    h_scaled = simulate_heat_diffusion_1d(n_steps=5, alpha=1e200, dt=1e200, dx=1e201)
    assert h_scaled["r"] == pytest.approx(0.01, rel=1e-12)
    np.testing.assert_allclose(h_scaled["total_mass"], 1.0, atol=1e-14)
    assert np.all(np.isfinite(h_scaled["sigma"]))

    # Very large dx with r = 0 produces zero sigma/variance without 0 * inf = NaN
    h_big_dx = simulate_heat_diffusion_1d(n_steps=5, alpha=0.25, dt=1.0, dx=1e200)
    assert np.all(np.isfinite(h_big_dx["sigma"]))
    assert np.all(h_big_dx["sigma"] == 0.0)
    assert np.all(h_big_dx["variance"] == 0.0)

    # Quantum walk with large dx yields finite sigma without NaN
    qw_big_dx = simulate_quantum_walk_1d(n_steps=5, dx=1e200)
    assert np.all(np.isfinite(qw_big_dx["sigma"]))
    assert qw_big_dx["sigma"][-1] > 0.0


def test_plot_profiles_odd_ring_wraparound_si_units_and_tall_peaks() -> None:
    import matplotlib.pyplot as plt

    # 1. Odd periodic ring with wrap-around populates both site parities; plot must keep 100% of probability
    h_small = simulate_heat_diffusion_1d(n_steps=10, alpha=0.25, n_half=3)
    q_small = simulate_quantum_walk_1d(n_steps=10, n_half=3)
    fig_wrap = plot_profiles(h_small, q_small, step=10)
    qw_line = fig_wrap.axes[0].get_lines()[1]
    assert float(np.sum(qw_line.get_ydata())) == pytest.approx(1.0, abs=1e-13)
    assert "all sites, periodic ring" in qw_line.get_label()
    plt.close(fig_wrap)

    # 2. Non-unit SI spacing dx = 0.01 reflects Delta x explicitly in profile and scaling legends
    h_si = simulate_heat_diffusion_1d(n_steps=40, alpha=9.7e-5, dt=0.25, dx=0.01)
    q_si = simulate_quantum_walk_1d(n_steps=40, dx=0.01)
    fig_si_prof = plot_profiles(h_si, q_si, step=40)
    prof_labels = [t.get_text() for t in fig_si_prof.axes[0].get_legend().get_texts()]
    assert any(r"\Delta x" in lbl for lbl in prof_labels)
    plt.close(fig_si_prof)

    fig_si_scale = plot_spreading_scaling(h_si, q_si, t_min=4, t_max=40)
    scale_labels = [t.get_text() for t in fig_si_scale.axes[0].get_legend().get_texts()]
    assert sum(r"\Delta x" in lbl for lbl in scale_labels) >= 2
    plt.close(fig_si_scale)

    # 3. Finite-grid saturated heat diffusion is labeled as finite grid rather than unbounded analytical law
    h_finite = simulate_heat_diffusion_1d(n_steps=40, alpha=0.25, n_half=4)
    q_wide = simulate_quantum_walk_1d(n_steps=40)
    fig_fin = plot_spreading_scaling(h_finite, q_wide, t_min=4, t_max=40)
    fin_labels = [t.get_text() for t in fig_fin.axes[0].get_legend().get_texts()]
    assert any("finite grid" in lbl for lbl in fin_labels)
    assert not any("Analytical diffusive law" in lbl for lbl in fin_labels)
    plt.close(fig_fin)

    # 4. Tall classical heat peak (r = 0.01) and r = 0.50 odd step move callout cleanly off top legend zone
    h_narrow_r = simulate_heat_diffusion_1d(n_steps=40, alpha=0.01, dt=1.0, dx=1.0)
    fig_tall = plot_profiles(h_narrow_r, q_wide, step=40)
    heat_ann = fig_tall.axes[0].texts[0]
    y_top = fig_tall.axes[0].get_ylim()[1]
    assert heat_ann.get_position()[1] < 0.72 * y_top
    plt.close(fig_tall)

    h_cfl = simulate_heat_diffusion_1d(n_steps=20, alpha=0.5, dt=1.0, dx=1.0)
    fig_cfl_odd = plot_profiles(h_cfl, q_wide, step=15)
    assert fig_cfl_odd.axes[0].texts[0].xy[0] != 0.0
    plt.close(fig_cfl_odd)


def test_plot_scaling_zero_sigma_mask_alignment_and_validation_no_figure_leak() -> None:
    import matplotlib.pyplot as plt

    h = simulate_heat_diffusion_1d(n_steps=20, alpha=0.25)
    q = simulate_quantum_walk_1d(n_steps=20)

    # Zero-sigma point inside [t_min, t_max] must not cause mismatched x/y length crash
    h_with_zero = dict(h)
    h_with_zero["sigma"] = h["sigma"].copy()
    h_with_zero["sigma"][5] = 0.0
    fig = plot_spreading_scaling(h_with_zero, q, t_min=4, t_max=20)
    plt.close(fig)

    # Invalid inputs raise clean TypeError/ValueError before allocating any figure
    plt.close("all")
    before = len(plt.get_fignums())
    for bad_call, exc_type in (
        (lambda: plot_profiles("bad", q), TypeError),  # type: ignore[arg-type]
        (lambda: plot_profiles(h, None), TypeError),  # type: ignore[arg-type]
        (lambda: plot_profiles({}, q), ValueError),
        (lambda: plot_profiles(h, q, save_path=123), TypeError),  # type: ignore[arg-type]
        (lambda: plot_spreading_scaling("bad", q), TypeError),  # type: ignore[arg-type]
        (lambda: plot_spreading_scaling(h, []), TypeError),  # type: ignore[arg-type]
        (lambda: plot_spreading_scaling({}, q), ValueError),
        (lambda: plot_spreading_scaling(h, q, save_path=123), TypeError),  # type: ignore[arg-type]
        (lambda: plot_spreading_scaling(h, q, t_min=20), ValueError),
    ):
        with pytest.raises(exc_type):
            bad_call()
    assert len(plt.get_fignums()) == before


def test_project_02_notebook_and_readme_validity() -> None:
    project_dir = Path(__file__).resolve().parent
    nb_path = project_dir / "notebook.ipynb"
    readme_path = project_dir / "README.md"

    # Validate nbformat v4 schema, executed cells, embedded plots, and zero errors
    nb = nbformat.read(nb_path, as_version=4)
    nbformat.validate(nb)
    code_cells = [c for c in nb.cells if c.cell_type == "code"]
    assert len(code_cells) >= 5
    img_outputs = 0
    for idx, cell in enumerate(code_cells):
        assert cell.execution_count is not None, f"Code cell {idx} was not executed."
        for output in cell.outputs:
            assert output.get("output_type") != "error", (
                f"Code cell {idx} recorded an error: {output.get('ename')}: {output.get('evalue')}"
            )
            if output.get("output_type") == "display_data" and "image/png" in output.get("data", {}):
                img_outputs += 1
    assert img_outputs >= 2, f"Expected at least 2 embedded PNG plots in notebook, found {img_outputs}."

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

