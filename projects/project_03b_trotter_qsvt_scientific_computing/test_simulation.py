"""Pytest verification suite for Project 3B (Trotter-Suzuki, LCU Block Encoding & QSVT)."""

from __future__ import annotations

import re
from pathlib import Path

import matplotlib
import nbformat
import numpy as np
import pytest

from projects.project_03b_trotter_qsvt_scientific_computing.simulation import (
    benchmark_trotter_convergence,
    generate_project_03b_plots,
    lie_trotter_unitary,
    main,
    qsvt_chebyshev_inverse_fit,
    strang_suzuki_unitary,
    verify_trotter_qiskit_single_qubit,
    verify_truss_block_encoding,
)

matplotlib.use("Agg")


def test_lie_trotter_vs_strang_suzuki_convergence_and_unitarity() -> None:
    bench = benchmark_trotter_convergence(total_time=1.0, steps_list=(4, 8, 16, 32, 64))
    assert float(bench["slope1"]) == pytest.approx(1.0, abs=0.15)
    assert float(bench["slope2"]) == pytest.approx(2.0, abs=0.15)
    assert np.all(np.asarray(bench["err2"]) < np.asarray(bench["err1"]))

    qk = verify_trotter_qiskit_single_qubit(total_time=1.0, steps=4)
    assert float(qk["sv1_diff_vs_matrix"]) < 1e-12
    assert float(qk["sv2_diff_vs_matrix"]) < 1e-12
    assert float(qk["err2"]) < float(qk["err1"])

    # Verify strict unitarity U^dag U = I
    z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
    x = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
    u1 = lie_trotter_unitary(z, 0.8 * x, 1.5, 5)
    u2 = strang_suzuki_unitary(z, 0.8 * x, 1.5, 5)
    np.testing.assert_allclose(u1.conj().T @ u1, np.eye(2), atol=1e-12)
    np.testing.assert_allclose(u2.conj().T @ u2, np.eye(2), atol=1e-12)


def test_truss_lcu_block_encoding_and_qsvt_chebyshev_inversion() -> None:
    be = verify_truss_block_encoding()
    assert float(be["max_block_err"]) < 1e-12
    assert float(be["unitary_err"]) < 1e-12
    # Action on |+>: (K/4)|+> = 0.5|+>, norm^2 = 0.25
    assert float(be["plus_anc0_prob"]) == pytest.approx(0.25, abs=1e-12)

    q5 = qsvt_chebyshev_inverse_fit(kappa=4.0, degree=5)
    q15 = qsvt_chebyshev_inverse_fit(kappa=4.0, degree=15)
    q25 = qsvt_chebyshev_inverse_fit(kappa=4.0, degree=25)
    assert float(q15["max_approx_error"]) < float(q5["max_approx_error"])
    assert float(q15["max_approx_error"]) < 0.06
    assert float(q25["max_approx_error"]) < 0.01
    assert float(q15["truss_k_inv_err"]) < 0.02

    with pytest.raises(ValueError):
        qsvt_chebyshev_inverse_fit(kappa=4.0, degree=4)  # even degree rejected
    with pytest.raises(TypeError):
        lie_trotter_unitary(np.eye(2), np.eye(2), 1.0, True)  # type: ignore[arg-type]


def test_project_03b_plots_and_notebook_and_no_collision_words(tmp_path: Path) -> None:
    paths = generate_project_03b_plots(output_dir=tmp_path)
    assert len(paths) == 2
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
            assert cell.execution_count is not None
            assert cell.outputs
            for out in cell.outputs:
                assert out.get("output_type") != "error"

    forbidden = ("population", "cake", "keanu", "burnout", "retirement", "florida", "flask", "stripe")
    pattern = re.compile(r"\b(" + "|".join(forbidden) + r")\b", re.IGNORECASE)
    for name in ("simulation.py", "README.md"):
        text = (proj_dir / name).read_text(encoding="utf-8")
        assert pattern.search(text) is None
    assert callable(main)
