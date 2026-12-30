"""Pytest verification suite for Project 1 (2-DOF Coupled Oscillator vs. 1-Qubit Rabi Oscillation)."""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib
import numpy as np
import pytest

from projects.project_01_coupled_oscillator_vs_qubit.simulation import (
    OscillatorParams,
    build_oscillator_matrices,
    compare_oscillator_and_qubit,
    plot_comparison,
    simulate_coupled_oscillator_analytical,
    simulate_coupled_oscillator_ode,
    simulate_rabi_exact_numpy,
    simulate_rabi_qiskit_shots,
    simulate_rabi_qiskit_statevector,
    solve_modal_analysis,
)

matplotlib.use("Agg")  # Headless backend for automated test execution


def test_modal_analysis_matches_analytical_and_mass_orthonormality() -> None:
    params = OscillatorParams(m=2.0, k=8.0, k_c=3.0, x0=1.0)
    omega, phi, mass_matrix, stiffness_matrix = solve_modal_analysis(params)

    expected_omega = np.array(
        [math.sqrt(params.k / params.m), math.sqrt((params.k + 2.0 * params.k_c) / params.m)]
    )
    np.testing.assert_allclose(omega, expected_omega, rtol=1e-12, atol=1e-12)

    # Mass-orthonormality: phi^T M phi = I
    np.testing.assert_allclose(phi.T @ mass_matrix @ phi, np.eye(2), atol=1e-12)

    # Modal stiffness diagonalization: phi^T K phi = diag(omega^2)
    np.testing.assert_allclose(phi.T @ stiffness_matrix @ phi, np.diag(omega**2), atol=1e-12)


def test_classical_analytical_matches_ode_and_conserves_energy() -> None:
    params = OscillatorParams(m=1.0, k=10.0, k_c=0.5, x0=1.2)
    t = np.linspace(0.0, 25.0, 250)

    analytical = simulate_coupled_oscillator_analytical(params, t)
    ode = simulate_coupled_oscillator_ode(params, t)

    np.testing.assert_allclose(ode["x1"], analytical["x1"], rtol=1e-7, atol=1e-8)
    np.testing.assert_allclose(ode["x2"], analytical["x2"], rtol=1e-7, atol=1e-8)
    np.testing.assert_allclose(ode["v1"], analytical["v1"], rtol=1e-7, atol=1e-8)
    np.testing.assert_allclose(ode["v2"], analytical["v2"], rtol=1e-7, atol=1e-8)

    expected_e_tot = 0.5 * (params.k + params.k_c) * params.x0**2
    np.testing.assert_allclose(analytical["E_total"], expected_e_tot, rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(ode["E_total"], expected_e_tot, rtol=1e-8, atol=1e-9)
    np.testing.assert_allclose(analytical["E1_share"] + analytical["E2_share"], 1.0, atol=1e-12)


def test_decoupled_oscillator_limit_zero_coupling() -> None:
    params = OscillatorParams(m=1.5, k=6.0, k_c=0.0, x0=0.8)
    t = np.linspace(0.0, 10.0, 100)

    analytical = simulate_coupled_oscillator_analytical(params, t)
    ode = simulate_coupled_oscillator_ode(params, t)

    omega_0 = math.sqrt(params.k / params.m)
    assert analytical["omega_beat"] == pytest.approx(0.0, abs=1e-15)
    np.testing.assert_allclose(analytical["x1"], params.x0 * np.cos(omega_0 * t), atol=1e-12)
    np.testing.assert_allclose(analytical["x2"], 0.0, atol=1e-15)
    np.testing.assert_allclose(ode["x2"], 0.0, atol=1e-12)
    np.testing.assert_allclose(analytical["E1_share"], 1.0, atol=1e-12)
    np.testing.assert_allclose(analytical["E2_share"], 0.0, atol=1e-12)


def test_zero_initial_displacement_edge_case_no_nan() -> None:
    params = OscillatorParams(m=1.0, k=5.0, k_c=1.0, x0=0.0)
    t = np.linspace(0.0, 5.0, 20)

    analytical = simulate_coupled_oscillator_analytical(params, t)
    ode = simulate_coupled_oscillator_ode(params, t)

    assert np.all(np.isfinite(analytical["E1_share"]))
    assert np.all(np.isfinite(ode["E1_share"]))
    np.testing.assert_allclose(analytical["E_total"], 0.0, atol=1e-15)
    np.testing.assert_allclose(ode["E_total"], 0.0, atol=1e-15)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"m": 0.0},
        {"m": -1.0},
        {"k": 0.0},
        {"k": -2.0},
        {"k_c": -0.1},
        {"m": float("nan")},
        {"x0": float("inf")},
    ],
)
def test_invalid_oscillator_params_raise_value_error(kwargs: dict[str, object]) -> None:
    with pytest.raises(ValueError):
        OscillatorParams(**kwargs)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "kwargs",
    [
        {"m": True},
        {"k": False},
        {"x0": True},
        {"m": "1.0"},
        {"k_c": None},
    ],
)
def test_invalid_oscillator_param_types_raise_type_error(kwargs: dict[str, object]) -> None:
    with pytest.raises(TypeError):
        OscillatorParams(**kwargs)  # type: ignore[arg-type]


def test_rabi_numpy_matches_qiskit_statevector_and_conserves_probability() -> None:
    omega_rabi = 1.7
    t = np.linspace(0.0, 4.0 * math.pi / omega_rabi, 81)

    res_np = simulate_rabi_exact_numpy(omega_rabi, t)
    res_qk = simulate_rabi_qiskit_statevector(omega_rabi, t)

    expected_alpha = np.cos(0.5 * omega_rabi * t)
    expected_beta = -1j * np.sin(0.5 * omega_rabi * t)

    # Exact amplitude match (NumPy expm vs analytical vs Qiskit Statevector)
    np.testing.assert_allclose(res_np["alpha"], expected_alpha, atol=1e-12)
    np.testing.assert_allclose(res_np["beta"], expected_beta, atol=1e-12)
    np.testing.assert_allclose(res_qk["alpha"], res_np["alpha"], atol=1e-12)
    np.testing.assert_allclose(res_qk["beta"], res_np["beta"], atol=1e-12)

    # Probability conservation: |alpha|^2 + |beta|^2 = 1 identically
    np.testing.assert_allclose(res_np["norm_sq"], 1.0, atol=1e-12)
    np.testing.assert_allclose(res_qk["norm_sq"], 1.0, atol=1e-12)

    # Unitarity check: U^dagger U = I at every timestep
    for u_t in res_np["unitaries"]:
        np.testing.assert_allclose(u_t.conj().T @ u_t, np.eye(2), atol=1e-12)


def test_rabi_pi_and_two_pi_pulse_checkpoints() -> None:
    omega_rabi = 2.0
    t_checkpoints = np.array([0.0, math.pi / omega_rabi, 2.0 * math.pi / omega_rabi])
    res_qk = simulate_rabi_qiskit_statevector(omega_rabi, t_checkpoints)

    # t = 0 -> |0>
    assert res_qk["p0"][0] == pytest.approx(1.0, abs=1e-12)
    assert res_qk["p1"][0] == pytest.approx(0.0, abs=1e-12)

    # t = pi / Omega (pi-pulse) -> -i|1>
    assert res_qk["p0"][1] == pytest.approx(0.0, abs=1e-12)
    assert res_qk["p1"][1] == pytest.approx(1.0, abs=1e-12)

    # t = 2*pi / Omega (2*pi-pulse) -> -|0> (full population revival with spinor sign flip)
    assert res_qk["p0"][2] == pytest.approx(1.0, abs=1e-12)
    assert res_qk["alpha"][2] == pytest.approx(-1.0 + 0.0j, abs=1e-12)


def test_qiskit_sampler_shots_conserve_probability_and_track_exact_curve() -> None:
    omega_rabi = 1.25
    t = np.linspace(0.0, 2.0 * math.pi / omega_rabi, 13)
    shots = 4096

    exact = simulate_rabi_qiskit_statevector(omega_rabi, t)
    sampled = simulate_rabi_qiskit_shots(omega_rabi, t, shots=shots, seed=123)
    sampled_repeat = simulate_rabi_qiskit_shots(omega_rabi, t, shots=shots, seed=123)

    # Reproducibility with fixed seed
    np.testing.assert_array_equal(sampled["counts_0"], sampled_repeat["counts_0"])

    # Exact count conservation
    np.testing.assert_array_equal(sampled["counts_0"] + sampled["counts_1"], shots)
    np.testing.assert_allclose(sampled["p0_est"] + sampled["p1_est"], 1.0, atol=1e-12)

    # Statistical consistency: within 4.5 * sigma (with floor for p near 0 or 1)
    true_sigma = np.sqrt(exact["p0"] * (1.0 - exact["p0"]) / shots)
    tol = np.maximum(4.5 * true_sigma, 5.0 / shots)
    assert np.all(np.abs(sampled["p0_est"] - exact["p0"]) <= tol)

    with pytest.raises(ValueError):
        simulate_rabi_qiskit_shots(omega_rabi, t, shots=0)


def test_weak_coupling_classical_envelope_converges_to_rabi_probability() -> None:
    """Verify the classical-to-quantum envelope error shrinks monotonically as k_c / k -> 0."""
    errors = []
    for k_val in (2.0, 20.0, 200.0):
        params = OscillatorParams(m=1.0, k=k_val, k_c=0.5, x0=1.0)
        res = compare_oscillator_and_qubit(params=params, n_beat_periods=1.0, n_points=200, shot_points=5, shots=256)
        max_err = float(np.max(np.abs(res["classical_analytical"]["E1_share"] - res["rabi_qiskit"]["p0"])))
        errors.append(max_err)

    assert errors[0] > errors[1] > errors[2]
    assert errors[-1] < 0.005


def test_compare_and_plot_headless_end_to_end(tmp_path: Path) -> None:
    out_png = tmp_path / "project01_comparison.png"
    results = compare_oscillator_and_qubit(
        params=OscillatorParams(m=1.0, k=10.0, k_c=0.5, x0=1.0),
        n_beat_periods=1.0,
        n_points=80,
        shot_points=9,
        shots=512,
        seed=7,
    )
    fig = plot_comparison(results, save_path=out_png)
    assert out_png.exists() and out_png.stat().st_size > 1000
    import matplotlib.pyplot as plt

    plt.close(fig)


def test_empty_and_single_zero_time_edge_cases() -> None:
    params = OscillatorParams()
    t_empty = np.array([], dtype=float)
    assert simulate_coupled_oscillator_analytical(params, t_empty)["x1"].size == 0
    assert simulate_coupled_oscillator_ode(params, t_empty)["x1"].size == 0
    assert simulate_rabi_exact_numpy(1.0, t_empty)["p0"].size == 0
    assert simulate_rabi_qiskit_statevector(1.0, t_empty)["p0"].size == 0
    assert simulate_rabi_qiskit_shots(1.0, t_empty, shots=64)["p0_est"].size == 0

    t_zero = np.array([0.0])
    ode_zero = simulate_coupled_oscillator_ode(params, t_zero)
    assert ode_zero["x1"][0] == pytest.approx(params.x0)
    assert ode_zero["x2"][0] == pytest.approx(0.0)


def test_ode_duplicate_and_nonzero_start_timestamps_match_analytical() -> None:
    params = OscillatorParams(m=1.0, k=10.0, k_c=0.5, x0=1.0)
    t_dup = np.array([0.0, 0.0, 1.5, 1.5, 4.0])
    ana_dup = simulate_coupled_oscillator_analytical(params, t_dup)
    ode_dup = simulate_coupled_oscillator_ode(params, t_dup)
    np.testing.assert_allclose(ode_dup["x1"], ana_dup["x1"], rtol=1e-7, atol=1e-8)
    np.testing.assert_allclose(ode_dup["x2"], ana_dup["x2"], rtol=1e-7, atol=1e-8)

    t_nonzero = np.array([2.0, 5.0])
    ana_nz = simulate_coupled_oscillator_analytical(params, t_nonzero)
    ode_nz = simulate_coupled_oscillator_ode(params, t_nonzero)
    np.testing.assert_allclose(ode_nz["x1"], ana_nz["x1"], rtol=1e-7, atol=1e-8)


def test_integer_and_boolean_input_validation_edge_cases() -> None:
    t = np.array([0.0, 1.0])
    # Reject booleans masquerading as ints, non-integer counts, and invalid params type
    with pytest.raises(TypeError):
        simulate_rabi_qiskit_shots(1.0, t, shots=True)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        simulate_rabi_qiskit_shots(1.0, t, shots=64, seed=False)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        compare_oscillator_and_qubit(n_points=3.5)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        compare_oscillator_and_qubit(n_points=True)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        compare_oscillator_and_qubit(params="invalid")  # type: ignore[arg-type]

    # Reject out-of-range numeric values with ValueError
    with pytest.raises(ValueError):
        compare_oscillator_and_qubit(n_points=1)
    with pytest.raises(ValueError):
        compare_oscillator_and_qubit(shot_points=1)
    with pytest.raises(ValueError):
        compare_oscillator_and_qubit(n_beat_periods=0.0)
    with pytest.raises(ValueError):
        simulate_rabi_qiskit_shots(1.0, t, shots=64, seed=-1)

    # Explicit params=None falls back cleanly to default OscillatorParams()
    res_default = compare_oscillator_and_qubit(
        params=None,
        n_beat_periods=0.5,
        n_points=16,
        shot_points=4,
        shots=64,
        seed=0,
    )
    assert res_default["params"] == OscillatorParams()

    # Accept NumPy integer scalars seamlessly
    res_np_int = simulate_rabi_qiskit_shots(1.0, t, shots=np.int64(128), seed=np.int64(5))  # type: ignore[arg-type]
    assert res_np_int["shots"] == 128
    assert np.all(res_np_int["counts_0"] + res_np_int["counts_1"] == 128)

    # Explicit seed=None is supported cleanly by both shot sampler and comparison runner
    res_unseeded = simulate_rabi_qiskit_shots(1.0, t, shots=64, seed=None)
    assert np.all(res_unseeded["counts_0"] + res_unseeded["counts_1"] == 64)
    cmp_unseeded = compare_oscillator_and_qubit(
        n_beat_periods=0.5,
        n_points=12,
        shot_points=3,
        shots=32,
        seed=None,
    )
    assert cmp_unseeded["rabi_shots"]["shots"] == 32

    # Non-OscillatorParams passed to matrix/modal/simulation functions raise TypeError
    with pytest.raises(TypeError):
        build_oscillator_matrices("invalid")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        solve_modal_analysis(None)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        simulate_coupled_oscillator_analytical(None, t)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        simulate_coupled_oscillator_ode(None, t)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("kwargs", "exc_type"),
    [
        ({"rtol": 0.0}, ValueError),
        ({"rtol": -1e-6}, ValueError),
        ({"rtol": float("nan")}, ValueError),
        ({"rtol": float("inf")}, ValueError),
        ({"atol": 0.0}, ValueError),
        ({"atol": -1e-6}, ValueError),
        ({"atol": float("nan")}, ValueError),
        ({"atol": float("inf")}, ValueError),
        ({"rtol": True}, TypeError),
        ({"atol": False}, TypeError),
        ({"rtol": "1e-6"}, TypeError),
    ],
)
def test_ode_invalid_tolerances_fail_fast_without_hanging(
    kwargs: dict[str, object],
    exc_type: type[Exception],
) -> None:
    params = OscillatorParams()
    t = np.array([0.0, 1.0])
    with pytest.raises(exc_type):
        simulate_coupled_oscillator_ode(params, t, **kwargs)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "bad_t",
    [
        [True, False],
        [None],
        ["0.0", "1.0"],
        np.array([1.0 + 2.0j, 2.0 + 0.0j]),
    ],
)
def test_time_array_rejects_non_real_dtypes(bad_t: object) -> None:
    params = OscillatorParams()
    with pytest.raises(TypeError):
        simulate_coupled_oscillator_analytical(params, bad_t)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        simulate_coupled_oscillator_ode(params, bad_t)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        simulate_rabi_exact_numpy(1.0, bad_t)  # type: ignore[arg-type]


def test_compare_and_plot_edge_cases_zero_coupling_and_zero_x0() -> None:
    import matplotlib.pyplot as plt

    for params in (
        OscillatorParams(m=1.0, k=10.0, k_c=0.0, x0=1.0),
        OscillatorParams(m=1.0, k=10.0, k_c=0.5, x0=0.0),
        OscillatorParams(m=1.0, k=10.0, k_c=0.0, x0=0.0),
    ):
        results = compare_oscillator_and_qubit(
            params=params,
            n_beat_periods=0.5,
            n_points=20,
            shot_points=4,
            shots=32,
            seed=0,
        )
        fig = plot_comparison(results)
        plt.close(fig)
