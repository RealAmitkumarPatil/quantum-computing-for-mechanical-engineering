"""Pytest verification suite for Project 2B (Grover, QFT vs FFT, QPE & BB84)."""

from __future__ import annotations

import re
from pathlib import Path

import matplotlib
import nbformat
import numpy as np
import pytest

from projects.project_02b_core_quantum_algorithms.simulation import (
    build_qft_circuit,
    generate_project_02b_plots,
    main,
    simulate_bb84_channel,
    simulate_grover_search,
    simulate_qpe_phase,
    verify_qft_vs_classical_ifft,
)

matplotlib.use("Agg")


def test_grover_search_n8_and_n16_matches_closed_form_and_overrotates() -> None:
    g3 = simulate_grover_search(n_qubits=3, target_index=5, max_iterations=5, shots=2048, seed=101)
    assert g3["N"] == 8
    assert g3["optimal_k"] == 2
    assert g3["max_analytic_error"] < 1e-12
    # k=1 -> 25/32 = 0.78125; k=2 -> 121/128 = 0.9453125
    assert g3["probs_statevector"][1] == pytest.approx(25.0 / 32.0, abs=1e-12)
    assert g3["probs_statevector"][2] == pytest.approx(121.0 / 128.0, abs=1e-12)
    # Over-rotation: k=3 drops below k=2!
    assert g3["probs_statevector"][3] < g3["probs_statevector"][2]
    assert abs(g3["probs_sampled"][2] - g3["probs_statevector"][2]) < 0.04

    g4 = simulate_grover_search(n_qubits=4, target_index=11, max_iterations=6, shots=2048, seed=102)
    assert g4["N"] == 16
    assert g4["optimal_k"] == 3
    assert g4["max_analytic_error"] < 1e-12
    assert g4["probs_statevector"][3] > 0.96
    assert g4["probs_statevector"][4] < g4["probs_statevector"][3]


def test_qft_circuit_unitarity_and_exact_numpy_ifft_equivalence() -> None:
    rng = np.random.default_rng(7)
    for n in (2, 3, 4):
        psi = rng.normal(size=1 << n) + 1.0j * rng.normal(size=1 << n)
        res = verify_qft_vs_classical_ifft(psi)
        assert float(res["max_amplitude_diff"]) < 1e-11
        # Unitarity + invertibility QFT^dag * QFT = I
        qft = build_qft_circuit(n, inverse=False)
        iqft = build_qft_circuit(n, inverse=True)
        norm_psi = psi / np.linalg.norm(psi)
        from qiskit.quantum_info import Statevector

        rt = Statevector(norm_psi).evolve(qft).evolve(iqft).data
        np.testing.assert_allclose(rt, norm_psi, atol=1e-12)


def test_qpe_exact_dyadic_vs_dirichlet_spectral_leakage() -> None:
    # Exact 3-bit dyadic phase phi = 3/8 -> 100% in bin 3
    q_ex = simulate_qpe_phase(3.0 / 8.0, m_counting=3)
    assert q_ex["best_bin"] == 3
    assert q_ex["best_prob"] == pytest.approx(1.0, abs=1e-12)
    assert q_ex["max_dirichlet_diff"] < 1e-12
    assert q_ex["estimated_phi"] == pytest.approx(0.375, abs=1e-12)

    # Non-dyadic phase phi = 1/3 -> matches closed-form Dirichlet probabilities, total prob = 1
    q_lk = simulate_qpe_phase(1.0 / 3.0, m_counting=3)
    assert float(np.sum(q_lk["probs"])) == pytest.approx(1.0, abs=1e-12)
    assert q_lk["max_dirichlet_diff"] < 1e-12
    assert q_lk["best_bin"] == 3
    assert 0.65 < q_lk["best_prob"] < 0.72


def test_bb84_qkd_sifting_and_25_percent_eve_qber() -> None:
    clean = simulate_bb84_channel(n_bits=5000, eve_intercept_rate=0.0, seed=19)
    assert 0.45 < clean["sift_fraction"] < 0.55
    assert clean["qber"] == 0.0

    eve_full = simulate_bb84_channel(n_bits=8000, eve_intercept_rate=1.0, seed=23)
    assert eve_full["qber"] == pytest.approx(0.25, abs=0.025)
    assert eve_full["qber"] > 0.11  # triggers Shor-Preskill abort

    with pytest.raises(ValueError):
        simulate_bb84_channel(n_bits=100, eve_intercept_rate=1.5)
    with pytest.raises(TypeError):
        simulate_grover_search(n_qubits=True)  # type: ignore[arg-type]


def test_project_02b_plots_and_notebook_and_no_collision_words(tmp_path: Path) -> None:
    paths = generate_project_02b_plots(output_dir=tmp_path)
    assert len(paths) == 3
    for p in paths:
        assert p.exists() and p.stat().st_size > 10_000

    proj_dir = Path(__file__).resolve().parent
    nb_path = proj_dir / "notebook.ipynb"
    if nb_path.exists():
        nb = nbformat.read(nb_path, as_version=4)
        nbformat.validate(nb)
        code_cells = [c for c in nb.cells if c.cell_type == "code"]
        assert len(code_cells) >= 4
        for idx, cell in enumerate(code_cells):
            assert cell.execution_count is not None, f"Code cell {idx} unexecuted."
            assert cell.outputs, f"Code cell {idx} missing outputs."
            for out in cell.outputs:
                assert out.get("output_type") != "error"

    forbidden = ("population", "cake", "keanu", "burnout", "retirement", "florida", "flask", "stripe")
    pattern = re.compile(r"\b(" + "|".join(forbidden) + r")\b", re.IGNORECASE)
    for name in ("simulation.py", "README.md"):
        text = (proj_dir / name).read_text(encoding="utf-8")
        assert pattern.search(text) is None
    assert callable(main)
