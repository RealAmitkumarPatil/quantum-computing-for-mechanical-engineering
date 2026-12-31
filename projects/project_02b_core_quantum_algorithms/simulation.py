"""Project 2B: Core Quantum Algorithms (Grover Search, QFT vs FFT, QPE & BB84 QKD).

All algorithms are constructed explicitly using Qiskit QuantumCircuit, Statevector,
and StatevectorSampler and verified against closed-form analytical solutions.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib
import numpy as np
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit.quantum_info import Statevector

matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO_ROOT = Path(__file__).resolve().parents[2]
WEB_ASSETS_DIR = REPO_ROOT / "web" / "assets"


def _validate_positive_int(name: str, value: int, minimum: int = 1, maximum: int = 20) -> int:
    if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
        raise TypeError(f"{name} must be an integer, got {type(value).__name__}.")
    iv = int(value)
    if iv < minimum or iv > maximum:
        raise ValueError(f"{name} must be in [{minimum}, {maximum}], got {iv}.")
    return iv


def build_grover_oracle_circuit(n_qubits: int, target_index: int) -> QuantumCircuit:
    """Build phase-flip oracle O_w|x> = (-1)^{delta_{x,w}}|x> using X + MCZ + X."""
    n = _validate_positive_int("n_qubits", n_qubits, minimum=2, maximum=8)
    n_states = 1 << n
    if isinstance(target_index, bool) or not isinstance(target_index, (int, np.integer)):
        raise TypeError("target_index must be an integer.")
    t = int(target_index)
    if not (0 <= t < n_states):
        raise ValueError(f"target_index must lie in [0, {n_states - 1}], got {t}.")

    qc = QuantumCircuit(n, name="Oracle")
    zero_bits = [q for q in range(n) if not ((t >> q) & 1)]
    if zero_bits:
        qc.x(zero_bits)
    qc.h(n - 1)
    qc.mcx(list(range(n - 1)), n - 1)
    qc.h(n - 1)
    if zero_bits:
        qc.x(zero_bits)
    return qc


def build_grover_diffuser_circuit(n_qubits: int) -> QuantumCircuit:
    """Build reflection about |s>: 2|s><s| - I = H^{otimes n} (2|0><0| - I) H^{otimes n}."""
    n = _validate_positive_int("n_qubits", n_qubits, minimum=2, maximum=8)
    qc = QuantumCircuit(n, name="Diffuser")
    qc.h(range(n))
    qc.x(range(n))
    qc.h(n - 1)
    qc.mcx(list(range(n - 1)), n - 1)
    qc.h(n - 1)
    qc.x(range(n))
    qc.h(range(n))
    return qc


def simulate_grover_search(
    n_qubits: int = 3,
    target_index: int = 5,
    max_iterations: int = 6,
    shots: int = 2048,
    seed: int = 42,
) -> dict[str, object]:
    """Simulate Grover amplitude amplification over k = 0..max_iterations and verify sin^2((2k+1)*theta)."""
    n = _validate_positive_int("n_qubits", n_qubits, minimum=2, maximum=6)
    k_max = _validate_positive_int("max_iterations", max_iterations, minimum=1, maximum=20)
    shots = _validate_positive_int("shots", shots, minimum=100, maximum=100_000)

    n_states = 1 << n
    theta = math.asin(1.0 / math.sqrt(n_states))
    oracle = build_grover_oracle_circuit(n, target_index)
    diffuser = build_grover_diffuser_circuit(n)

    k_vals = np.arange(0, k_max + 1, dtype=int)
    p_exact_sv = np.zeros(k_max + 1, dtype=float)
    p_analytic = np.zeros(k_max + 1, dtype=float)
    p_sampled = np.zeros(k_max + 1, dtype=float)

    sampler = StatevectorSampler(seed=seed)
    target_bitstring = format(target_index, f"0{n}b")

    for k in k_vals:
        qc = QuantumCircuit(n)
        qc.h(range(n))
        for _ in range(int(k)):
            qc.compose(oracle, inplace=True)
            qc.compose(diffuser, inplace=True)
        sv = Statevector.from_instruction(qc)
        p_exact_sv[k] = float(abs(sv.data[target_index]) ** 2)
        p_analytic[k] = math.sin((2 * int(k) + 1) * theta) ** 2

        qc_meas = qc.copy()
        qc_meas.measure_all()
        job = sampler.run([qc_meas], shots=shots)
        counts = job.result()[0].data.meas.get_counts()
        p_sampled[k] = counts.get(target_bitstring, 0) / float(shots)

    optimal_k = math.floor((math.pi / 4.0) * math.sqrt(n_states))
    return {
        "n_qubits": n,
        "N": n_states,
        "target_index": int(target_index),
        "theta_rad": theta,
        "optimal_k": optimal_k,
        "k_values": k_vals,
        "probs_statevector": p_exact_sv,
        "probs_analytic": p_analytic,
        "probs_sampled": p_sampled,
        "max_analytic_error": float(np.max(np.abs(p_exact_sv - p_analytic))),
    }


def build_qft_circuit(n_qubits: int, inverse: bool = False) -> QuantumCircuit:
    """Explicit O(n^2) QFT (or inverse QFT) circuit matching Qiskit little-endian qubit ordering."""
    n = _validate_positive_int("n_qubits", n_qubits, minimum=1, maximum=8)
    qc = QuantumCircuit(n, name="QFT_dag" if inverse else "QFT")
    # Standard MSB-first rotations in Qiskit little-endian convention (qubit n-1 is MSB)
    for target in range(n - 1, -1, -1):
        qc.h(target)
        for ctrl in range(target):
            power = target - ctrl + 1
            qc.cp(2.0 * math.pi / (1 << power), ctrl, target)
    for idx in range(n // 2):
        qc.swap(idx, n - 1 - idx)
    if inverse:
        return qc.inverse()
    return qc


def verify_qft_vs_classical_ifft(state_vec: np.ndarray) -> dict[str, object]:
    """Compare our QFT QuantumCircuit against orthonormal classical numpy.fft.ifft."""
    psi = np.asarray(state_vec, dtype=np.complex128)
    if psi.ndim != 1 or psi.size < 2 or (psi.size & (psi.size - 1)) != 0:
        raise ValueError("Input vector length must be a power of 2 >= 2.")
    norm = float(np.linalg.norm(psi))
    if norm <= 0.0:
        raise ValueError("Input state vector must have non-zero norm.")
    psi = psi / norm
    n = round(math.log2(psi.size))

    qc = build_qft_circuit(n, inverse=False)
    sv_out = Statevector(psi).evolve(qc).data
    np_out = np.fft.ifft(psi, norm="ortho")
    err = float(np.max(np.abs(sv_out - np_out)))
    return {
        "n_qubits": n,
        "qft_amplitudes": sv_out,
        "numpy_ifft_amplitudes": np_out,
        "max_amplitude_diff": err,
        "gate_count": int(sum(qc.count_ops().values())),
    }


def simulate_qpe_phase(
    phi: float,
    m_counting: int = 3,
) -> dict[str, object]:
    """Simulate Quantum Phase Estimation on U|1> = e^{2*pi*i*phi}|1> with m counting qubits."""
    if isinstance(phi, bool) or not isinstance(phi, (int, float, np.floating, np.integer)):
        raise TypeError("phi must be real numeric.")
    phi_f = float(phi) % 1.0
    m = _validate_positive_int("m_counting", m_counting, minimum=1, maximum=8)

    qc = QuantumCircuit(m + 1)
    # Prepare |1> on target qubit m, |+>^m on counting register 0..m-1
    qc.x(m)
    qc.h(range(m))
    for j in range(m):
        angle = 2.0 * math.pi * phi_f * (1 << j)
        qc.cp(angle, j, m)
    iqft = build_qft_circuit(m, inverse=True)
    qc.compose(iqft, qubits=list(range(m)), inplace=True)

    sv = Statevector.from_instruction(qc)
    # Target qubit m is |1>, counting bits 0..m-1 correspond to basis indices with bit m == 1
    probs = np.zeros(1 << m, dtype=float)
    for k in range(1 << m):
        full_idx = (1 << m) | k
        probs[k] = float(abs(sv.data[full_idx]) ** 2)

    # Exact closed-form Dirichlet formula check
    n_bins = 1 << m
    dirichlet = np.zeros(n_bins, dtype=float)
    for k in range(n_bins):
        delta = phi_f - k / float(n_bins)
        if abs(delta) < 1e-12 or abs(abs(delta) - 1.0) < 1e-12:
            dirichlet[k] = 1.0
        else:
            num = math.sin(math.pi * n_bins * delta)
            den = n_bins * math.sin(math.pi * delta)
            dirichlet[k] = (num / den) ** 2

    best_k = int(np.argmax(probs))
    return {
        "phi": phi_f,
        "m_counting": m,
        "n_bins": n_bins,
        "probs": probs,
        "dirichlet_probs": dirichlet,
        "max_dirichlet_diff": float(np.max(np.abs(probs - dirichlet))),
        "best_bin": best_k,
        "estimated_phi": best_k / float(n_bins),
        "best_prob": float(probs[best_k]),
    }


def simulate_bb84_channel(
    n_bits: int = 2000,
    eve_intercept_rate: float = 0.0,
    seed: int = 7,
) -> dict[str, float]:
    """Simulate BB84 QKD transmission, basis sifting, and Eve intercept-resend QBER."""
    n_bits = _validate_positive_int("n_bits", n_bits, minimum=10, maximum=100_000)
    if isinstance(eve_intercept_rate, bool) or not isinstance(eve_intercept_rate, (int, float)):
        raise TypeError("eve_intercept_rate must be float in [0, 1].")
    p_eve = float(eve_intercept_rate)
    if not (0.0 <= p_eve <= 1.0):
        raise ValueError(f"eve_intercept_rate must be in [0, 1], got {p_eve}.")

    rng = np.random.default_rng(seed)
    alice_bits = rng.integers(0, 2, size=n_bits)
    alice_bases = rng.integers(0, 2, size=n_bits)  # 0=Z, 1=X
    bob_bases = rng.integers(0, 2, size=n_bits)
    eve_attacks = rng.random(size=n_bits) < p_eve
    eve_bases = rng.integers(0, 2, size=n_bits)

    bob_bits = np.empty(n_bits, dtype=int)
    for i in range(n_bits):
        state_bit = int(alice_bits[i])
        state_basis = int(alice_bases[i])
        if eve_attacks[i] and int(eve_bases[i]) != state_basis:
            state_bit = int(rng.integers(0, 2))
            state_basis = int(eve_bases[i])
        if int(bob_bases[i]) == state_basis:
            bob_bits[i] = state_bit
        else:
            bob_bits[i] = int(rng.integers(0, 2))

    sifted_mask = alice_bases == bob_bases
    n_sifted = int(np.sum(sifted_mask))
    n_errors = int(np.sum(alice_bits[sifted_mask] != bob_bits[sifted_mask]))
    qber = n_errors / float(max(n_sifted, 1))
    return {
        "n_sent": float(n_bits),
        "n_sifted": float(n_sifted),
        "sift_fraction": n_sifted / float(n_bits),
        "n_errors": float(n_errors),
        "qber": qber,
        "theoretical_qber": 0.25 * p_eve,
    }


def generate_project_02b_plots(output_dir: Path = WEB_ASSETS_DIR) -> list[Path]:
    """Generate publication-quality NumPy/Qiskit plots for Project 2B & Module 4."""
    output_dir.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []

    # 1. Grover search N=8 & N=16 amplification + over-rotation
    g3 = simulate_grover_search(n_qubits=3, target_index=5, max_iterations=6, shots=2048, seed=11)
    g4 = simulate_grover_search(n_qubits=4, target_index=11, max_iterations=7, shots=2048, seed=12)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=160)
    ax1.plot(g3["k_values"], g3["probs_statevector"], "o-", color="#0f4c81", lw=2.3, label="N=8 Exact Statevector")
    ax1.plot(g3["k_values"], g3["probs_sampled"], "s--", color="#0f766e", lw=1.6, label="N=8 Qiskit 2048-Shot Sampler")
    ax1.axvline(2, color="#b45309", ls=":", lw=1.8, label="Peak k*=2 (94.53%)")
    ax1.set_title("Grover 2D Reflection Amplification (n=3, N=8)")
    ax1.set_xlabel("Grover Iterations k")
    ax1.set_ylabel("Marked-State Probability P(w)")
    ax1.set_ylim(-0.04, 1.08)
    ax1.legend(frameon=True, fontsize=8.3)
    ax1.grid(alpha=0.25)

    ax2.plot(g4["k_values"], g4["probs_statevector"], "o-", color="#0f4c81", lw=2.3, label="N=16 Exact Statevector")
    ax2.plot(g4["k_values"], g4["probs_analytic"], "k:", lw=1.8, label=r"$\sin^2((2k+1)\theta)$ Theory")
    ax2.axvline(3, color="#b45309", ls=":", lw=1.8, label="Peak k*=3 (96.13%)")
    ax2.set_title("Grover Over-Rotation Beyond k* (n=4, N=16)")
    ax2.set_xlabel("Grover Iterations k")
    ax2.set_ylabel("Marked-State Probability P(w)")
    ax2.set_ylim(-0.04, 1.08)
    ax2.legend(frameon=True, fontsize=8.3)
    ax2.grid(alpha=0.25)
    fig.tight_layout()
    p1 = output_dir / "project_02b_grover_amplification.png"
    fig.savefig(p1)
    plt.close(fig)
    saved.append(p1)

    # 2. QPE exact dyadic (3/8) vs non-dyadic Dirichlet leakage (1/3)
    qpe_exact = simulate_qpe_phase(3.0 / 8.0, m_counting=3)
    qpe_leak = simulate_qpe_phase(1.0 / 3.0, m_counting=3)
    bins = np.arange(8)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=160)
    ax1.bar(bins, qpe_exact["probs"], color="#0f4c81", width=0.58)
    ax1.set_title(r"QPE Exact Dyadic Phase ($\phi = 3/8 = 0.011_2$, m=3)")
    ax1.set_xlabel("Measured Bin Index k (k/8)")
    ax1.set_ylabel("Probability P(k)")
    ax1.set_ylim(0.0, 1.08)
    ax1.grid(axis="y", alpha=0.25)

    ax2.bar(bins, qpe_leak["probs"], color="#0f766e", width=0.58, label="QPE Statevector")
    ax2.plot(bins, qpe_leak["dirichlet_probs"], "ro", label="Dirichlet Theory")
    ax2.set_title(r"QPE Non-Dyadic Leakage ($\phi = 1/3$, peak bin 3 $\rightarrow$ 0.375)")
    ax2.set_xlabel("Measured Bin Index k (k/8)")
    ax2.set_ylabel("Probability P(k)")
    ax2.set_ylim(0.0, 1.08)
    ax2.legend(frameon=True, fontsize=8.5)
    ax2.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    p2 = output_dir / "project_02b_qft_qpe_spectrum.png"
    fig.savefig(p2)
    plt.close(fig)
    saved.append(p2)

    # 3. BB84 QBER Sweep + Hardware Gate Time vs Decoherence Comparison
    rates = np.linspace(0.0, 1.0, 11)
    qbers = [simulate_bb84_channel(n_bits=3000, eve_intercept_rate=float(r), seed=100 + i)["qber"] for i, r in enumerate(rates)]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=160)
    ax1.plot(rates * 100.0, np.array(qbers) * 100.0, "o-", color="#0f4c81", lw=2.3, label="Simulated BB84 QBER")
    ax1.plot(rates * 100.0, rates * 25.0, "--", color="#0f766e", lw=2.0, label="Theory: 0.25 * p_Eve")
    ax1.axhline(11.0, color="#b91c1c", ls=":", lw=2.0, label="11% Shor-Preskill Abort Threshold")
    ax1.set_title("BB84 Eavesdropper QBER Signature")
    ax1.set_xlabel("Eve Intercept Fraction (%)")
    ax1.set_ylabel("Sifted Bit Error Rate QBER (%)")
    ax1.legend(frameon=True, fontsize=8.3)
    ax1.grid(alpha=0.25)

    platforms = ["Supercond.\nTransmon", "Trapped\nIon", "Neutral\nAtom*", "Silicon\nSpin"]
    # T2 / t_2Q intervals computed directly from Lesson 4.3 §2 table ranges
    ops_ranges = [
        (50e-6 / 100e-9, 300e-6 / 20e-9),   # Transmon: 500 - 15,000
        (0.1 / 200e-6, 10.0 / 10e-6),       # Trapped Ion: 500 - 1e6
        (0.1 / 1.0e-6, 2.0 / 0.2e-6),       # Neutral Atom (echo hyperfine T2): 1e5 - 1e7
        (100e-6 / 200e-9, 10e-3 / 50e-9),   # Silicon Spin: 500 - 2e5
    ]
    lo_vals = np.array([lo for lo, _ in ops_ranges])
    hi_vals = np.array([hi for _, hi in ops_ranges])
    cols = ["#0f4c81", "#0f766e", "#b45309", "#7c3aed"]
    xs = np.arange(len(platforms))
    ax2.bar(xs, hi_vals - lo_vals, bottom=lo_vals, color=cols, width=0.52, alpha=0.88)
    # Highlight worked-example points (Transmon: 150 us/100 ns = 1,500; Ion: 2 s/100 us = 20,000)
    ax2.plot([0, 1], [1500.0, 20000.0], "o", color="white", markeredgecolor="#0f172a", markersize=6.5, zorder=5, label="Ex. 4 (1,500; 20,000)")
    range_labels = ["500–1.5e4", "500–1e6", "1e5–1e7", "500–2e5"]
    for x, hi, lbl in zip(xs, hi_vals, range_labels):
        ax2.text(x, hi * 1.25, lbl, ha="center", va="bottom", fontsize=7.8, fontweight="bold")
    ax2.set_xticks(xs, platforms)
    ax2.set_yscale("log")
    ax2.set_ylim(1e2, 4e7)
    ax2.set_title("Coherent T2 / t_2Q Ranges (*Echo T2; 2Q Fidelity Often Binds)")
    ax2.set_ylabel("Coherent 2Q Gate Budget (T2 / t_2Q, log scale)")
    ax2.text(0.02, 0.03, "*Neutral-atom 2Q fidelity (~99.5%, Evered et al. 2023) usually binds depth.", transform=ax2.transAxes, fontsize=6.9, color="#475569")
    ax2.legend(loc="upper left", frameon=True, fontsize=7.5)
    ax2.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    p3 = output_dir / "project_02b_bb84_qber_hardware.png"
    fig.savefig(p3)
    plt.close(fig)
    saved.append(p3)

    return saved


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Project 2B Core Quantum Algorithms verification.")
    parser.add_argument("--plots", action="store_true", help="Generate web/assets PNG plots.")
    args = parser.parse_args()

    g3 = simulate_grover_search(3, 5, 4)
    g4 = simulate_grover_search(4, 11, 5)
    qft_chk = verify_qft_vs_classical_ifft(np.array([1.0, 0.0, 1.0j, -1.0, 0.5, 0.0, -0.5, 1.0]))
    qpe_ex = simulate_qpe_phase(3.0 / 8.0, 3)
    qpe_lk = simulate_qpe_phase(1.0 / 3.0, 3)
    bb_clean = simulate_bb84_channel(4000, 0.0)
    bb_eve = simulate_bb84_channel(4000, 1.0)
    print(f"Grover N=8 k=2 prob={g3['probs_statevector'][2]:.6f}, err={g3['max_analytic_error']:.2e}")
    print(f"Grover N=16 k=3 prob={g4['probs_statevector'][3]:.6f}, k=4={g4['probs_statevector'][4]:.6f}")
    print(f"QFT n=3 diff vs np.fft.ifft={qft_chk['max_amplitude_diff']:.2e}, gates={qft_chk['gate_count']}")
    print(f"QPE phi=3/8 peak bin={qpe_ex['best_bin']} P={qpe_ex['best_prob']:.6f}")
    print(f"QPE phi=1/3 peak bin={qpe_lk['best_bin']} P={qpe_lk['best_prob']:.6f}")
    print(f"BB84 clean QBER={bb_clean['qber']:.4f}, full Eve QBER={bb_eve['qber']:.4f}")
    if args.plots:
        paths = generate_project_02b_plots()
        print("Saved:", [p.name for p in paths])


if __name__ == "__main__":
    main()
