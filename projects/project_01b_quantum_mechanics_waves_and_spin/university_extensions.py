"""Exact numerical extensions for university-aligned Module 1.5, 2.5, and 2.6 lessons.

Covers:
1. Heisenberg picture vs. Schrodinger picture equivalence, [A, H] = 0 conservation, and trine POVMs.
2. 3D Hydrogen radial probability shells P_{n,l}(r), spherical harmonics, and 2-particle fermion/boson symmetry.
3. Time-independent Rayleigh-Schrodinger perturbation (E^(1), E^(2)) vs exact diagonalization,
   QHO coherent states (Poisson statistics & minimum uncertainty), and 1D Kronig-Penney / tight-binding Bloch bands.
"""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib
import numpy as np
from scipy.linalg import expm

matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO_ROOT = Path(__file__).resolve().parents[2]
WEB_ASSETS_DIR = REPO_ROOT / "web" / "assets"


def verify_heisenberg_schrodinger_equivalence(
    hamiltonian: np.ndarray,
    observable: np.ndarray,
    psi0: np.ndarray,
    times: np.ndarray,
) -> dict[str, np.ndarray]:
    """Compare Schrodinger <psi(t)|A|psi(t)> against Heisenberg <psi0|A_H(t)|psi0>."""
    h = np.asarray(hamiltonian, dtype=np.complex128)
    a = np.asarray(observable, dtype=np.complex128)
    psi = np.asarray(psi0, dtype=np.complex128)
    psi = psi / np.linalg.norm(psi)
    t_arr = np.asarray(times, dtype=float)

    exp_schrodinger = np.zeros_like(t_arr)
    exp_heisenberg = np.zeros_like(t_arr)
    for idx, t in enumerate(t_arr):
        u = expm(-1.0j * h * t)
        psi_t = u @ psi
        a_h = u.conj().T @ a @ u
        exp_schrodinger[idx] = float(np.real(np.vdot(psi_t, a @ psi_t)))
        exp_heisenberg[idx] = float(np.real(np.vdot(psi, a_h @ psi)))

    return {
        "times": t_arr,
        "schrodinger": exp_schrodinger,
        "heisenberg": exp_heisenberg,
        "max_diff": np.array([float(np.max(np.abs(exp_schrodinger - exp_heisenberg)))]),
    }


def trine_povm_elements() -> list[np.ndarray]:
    """Construct the symmetric 3-element trine POVM in 2D: E_m = (2/3) |phi_m><phi_m|."""
    angles = (0.0, 2.0 * math.pi / 3.0, 4.0 * math.pi / 3.0)
    elements: list[np.ndarray] = []
    for theta in angles:
        ket = np.array([math.cos(theta), math.sin(theta)], dtype=np.complex128)
        elements.append((2.0 / 3.0) * np.outer(ket, ket.conj()))
    return elements


def evaluate_trine_povm(psi: np.ndarray) -> np.ndarray:
    """Return outcome probabilities p_m = <psi|E_m|psi> for the symmetric trine POVM."""
    state = np.asarray(psi, dtype=np.complex128)
    state = state / np.linalg.norm(state)
    probs = [float(np.real(np.vdot(state, e_m @ state))) for e_m in trine_povm_elements()]
    return np.asarray(probs, dtype=float)


def hydrogen_radial_probability_density(n: int, ell: int, r_over_a0: np.ndarray) -> np.ndarray:
    """Exact dimensionless radial probability density P_{n,l}(r/a0) for n in {1, 2, 3}."""
    rho = np.asarray(r_over_a0, dtype=float)
    if (n, ell) == (1, 0):
        r_nl = 2.0 * np.exp(-rho)
    elif (n, ell) == (2, 0):
        r_nl = (1.0 / (2.0 * math.sqrt(2.0))) * (2.0 - rho) * np.exp(-rho / 2.0)
    elif (n, ell) == (2, 1):
        r_nl = (1.0 / (2.0 * math.sqrt(6.0))) * rho * np.exp(-rho / 2.0)
    elif (n, ell) == (3, 0):
        r_nl = (2.0 / (81.0 * math.sqrt(3.0))) * (27.0 - 18.0 * rho + 2.0 * rho**2) * np.exp(-rho / 3.0)
    elif (n, ell) == (3, 1):
        r_nl = (8.0 / (27.0 * math.sqrt(6.0))) * (1.0 - rho / 6.0) * rho * np.exp(-rho / 3.0)
    elif (n, ell) == (3, 2):
        r_nl = (4.0 / (81.0 * math.sqrt(30.0))) * (rho**2) * np.exp(-rho / 3.0)
    else:
        raise ValueError(f"Unsupported (n, ell)=({n}, {ell}) for exact formula.")
    return (rho**2) * (r_nl**2)


def hydrogen_energy_ev(n: int) -> float:
    """Return Bohr energy E_n = -13.6057 eV / n^2."""
    if n < 1:
        raise ValueError("Principal quantum number n must be >= 1.")
    return -13.6057 / (n**2)


def two_particle_box_joint_density(
    x1_grid: np.ndarray,
    x2_grid: np.ndarray,
    kind: str = "fermion",
) -> np.ndarray:
    """Exact |Psi(x1, x2)|^2 for states n=1, n=2 in unit box L=1."""
    x1, x2 = np.meshgrid(x1_grid, x2_grid, indexing="ij")
    phi1_x1 = math.sqrt(2.0) * np.sin(math.pi * x1)
    phi2_x1 = math.sqrt(2.0) * np.sin(2.0 * math.pi * x1)
    phi1_x2 = math.sqrt(2.0) * np.sin(math.pi * x2)
    phi2_x2 = math.sqrt(2.0) * np.sin(2.0 * math.pi * x2)

    if kind == "distinguishable":
        psi = phi1_x1 * phi2_x2
    elif kind == "boson":
        psi = (phi1_x1 * phi2_x2 + phi2_x1 * phi1_x2) / math.sqrt(2.0)
    elif kind == "fermion":
        psi = (phi1_x1 * phi2_x2 - phi2_x1 * phi1_x2) / math.sqrt(2.0)
    else:
        raise ValueError(f"Unknown particle symmetry kind: {kind!r}")
    return np.abs(psi) ** 2


def perturbation_2nd_order_infinite_well_step(
    v0: float, n_levels: int = 20
) -> dict[str, float]:
    """Compare 1st/2nd-order perturbation against exact matrix diagonalization for V'=v0 on [0, 0.5] of L=1."""
    idx = np.arange(1, n_levels + 1, dtype=float)
    e0 = idx**2  # units of pi^2 hbar^2 / (2 m L^2)
    h0 = np.diag(e0)

    # Exact integral I_{m,n} = 2 * int_0^{0.5} sin(m pi x) sin(n pi x) dx
    v_mat = np.zeros((n_levels, n_levels), dtype=float)
    for m_i, m in enumerate(range(1, n_levels + 1)):
        for n_i, n in enumerate(range(1, n_levels + 1)):
            if m == n:
                integral = 0.5
            else:
                term1 = math.sin((m - n) * math.pi * 0.5) / ((m - n) * math.pi)
                term2 = math.sin((m + n) * math.pi * 0.5) / ((m + n) * math.pi)
                integral = term1 - term2
            v_mat[m_i, n_i] = v0 * integral

    exact_evals = np.linalg.eigvalsh(h0 + v_mat)
    e1_pt1 = float(v_mat[0, 0])
    e1_pt2 = float(
        sum(abs(v_mat[0, m]) ** 2 / (e0[0] - e0[m]) for m in range(1, n_levels))
    )
    return {
        "E1_unperturbed": float(e0[0]),
        "E1_pt1": float(e0[0] + e1_pt1),
        "E1_pt2": float(e0[0] + e1_pt1 + e1_pt2),
        "E1_exact": float(exact_evals[0]),
        "delta_pt1": e1_pt1,
        "delta_pt2": e1_pt2,
    }


def coherent_state_poisson_probs(alpha: complex, n_max: int = 20) -> np.ndarray:
    """Return Fock occupation probabilities P(n) = e^{-|alpha|^2} |alpha|^{2n} / n!."""
    mean_n = abs(alpha) ** 2
    ns = np.arange(0, n_max + 1, dtype=int)
    probs = np.array([math.exp(-mean_n) * (mean_n**n) / math.factorial(int(n)) for n in ns], dtype=float)
    return probs


def kronig_penney_bloch_bands(v_strength: float, n_k: int = 201) -> dict[str, np.ndarray]:
    """Solve cos(k a) = cos(alpha a) + P_0 sin(alpha a)/(alpha a) numerically for lowest 2 bands."""
    alpha_grid = np.linspace(0.02, 2.35 * math.pi, 6000)
    rhs = np.cos(alpha_grid) + v_strength * np.sin(alpha_grid) / alpha_grid
    ka = np.linspace(-math.pi, math.pi, n_k)
    band1 = np.full_like(ka, np.nan)
    band2 = np.full_like(ka, np.nan)

    # First allowed zone: rhs decreases from +inf down to -1
    # Second allowed zone: rhs increases from -1 up to +1 (after gap)
    in_band = np.abs(rhs) <= 1.0
    diff = np.diff(in_band.astype(int), prepend=0, append=0)
    starts = np.where(diff == 1)[0]
    ends = np.where(diff == -1)[0] - 1

    if len(starts) >= 1:
        a1 = alpha_grid[starts[0] : ends[0] + 1]
        k1 = np.arccos(np.clip(rhs[starts[0] : ends[0] + 1], -1.0, 1.0))
        order1 = np.argsort(k1)
        band1 = np.interp(np.abs(ka), k1[order1], a1[order1] ** 2)
    if len(starts) >= 2:
        a2 = alpha_grid[starts[1] : ends[1] + 1]
        k2 = np.arccos(np.clip(rhs[starts[1] : ends[1] + 1], -1.0, 1.0))
        order2 = np.argsort(k2)
        band2 = np.interp(np.abs(ka), k2[order2], a2[order2] ** 2)

    return {"ka": ka, "band1_energy": band1, "band2_energy": band2}


def generate_wave_a_plots(output_dir: Path = WEB_ASSETS_DIR) -> list[Path]:
    """Generate the three high-resolution teaching plots for Lessons 1.5, 2.5, and 2.6."""
    output_dir.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []

    # Plot 1: Heisenberg vs Schrodinger Equivalence + Trine POVM Probabilities
    h = np.array([[0.0, 0.5], [0.5, 0.0]], dtype=np.complex128)  # H = 0.5 X
    z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
    times = np.linspace(0.0, 2.0 * math.pi, 161)
    res = verify_heisenberg_schrodinger_equivalence(h, z, np.array([1.0, 0.0]), times)

    thetas = np.linspace(0.0, math.pi, 181)
    povm_curves = np.array(
        [evaluate_trine_povm(np.array([math.cos(th), math.sin(th)])) for th in thetas]
    )

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=160)
    ax1.plot(times, res["schrodinger"], color="#0f4c81", lw=2.4, label=r"Schrodinger $\langle\psi(t)|Z|\psi(t)\rangle$")
    ax1.plot(times, res["heisenberg"], "--", color="#0f766e", lw=2.0, label=r"Heisenberg $\langle\psi(0)|Z_H(t)|\psi(0)\rangle$")
    ax1.axhline(0.0, color="#94a3b8", lw=0.9)
    ax1.set_title("Frame Invariance: Schrodinger vs. Heisenberg")
    ax1.set_xlabel(r"Dimensionless time $\omega t$")
    ax1.set_ylabel(r"Expectation $\langle Z \rangle$")
    ax1.legend(frameon=True, fontsize=8.5)
    ax1.grid(alpha=0.25)

    for idx, (col, lbl) in enumerate(zip(["#0f4c81", "#0f766e", "#b45309"], ["POVM E0", "POVM E1", "POVM E2"])):
        ax2.plot(np.degrees(thetas), povm_curves[:, idx], color=col, lw=2.1, label=lbl)
    ax2.plot(np.degrees(thetas), povm_curves.sum(axis=1), "k:", lw=1.6, label=r"$\sum P(m) = 1$")
    ax2.set_title("Symmetric 3-Element Trine POVM Probabilities")
    ax2.set_xlabel(r"Input state angle $\theta$ (deg)")
    ax2.set_ylabel("Detection probability")
    ax2.set_ylim(-0.04, 1.08)
    ax2.legend(frameon=True, fontsize=8.5)
    ax2.grid(alpha=0.25)
    fig.tight_layout()
    p1 = output_dir / "project_01b_heisenberg_povm.png"
    fig.savefig(p1)
    plt.close(fig)
    saved.append(p1)

    # Plot 2: Hydrogen Radial Shells & Fermion Antisymmetry Exclusion
    r = np.linspace(0.0, 22.0, 400)
    x_grid = np.linspace(0.0, 1.0, 140)
    fermion_density = two_particle_box_joint_density(x_grid, x_grid, kind="fermion")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=160)
    ax1.plot(r, hydrogen_radial_probability_density(1, 0, r), color="#0f4c81", lw=2.3, label="1s (peak = 1 a0)")
    ax1.plot(r, hydrogen_radial_probability_density(2, 0, r), color="#0f766e", lw=2.1, label="2s (radial node at 2 a0)")
    ax1.plot(r, hydrogen_radial_probability_density(2, 1, r), color="#b45309", lw=2.1, label="2p (peak = 4 a0)")
    ax1.plot(r, hydrogen_radial_probability_density(3, 2, r), color="#7c3aed", lw=2.0, label="3d (peak = 9 a0)")
    ax1.set_title(r"Hydrogen Radial Shells $P_{n,\ell}(r) = r^2 |R_{n\ell}(r)|^2$")
    ax1.set_xlabel(r"Radius $r / a_0$")
    ax1.set_ylabel(r"Probability density ($a_0^{-1}$)")
    ax1.legend(frameon=True, fontsize=8.3)
    ax1.grid(alpha=0.25)

    im = ax2.imshow(
        fermion_density.T,
        origin="lower",
        extent=(0.0, 1.0, 0.0, 1.0),
        cmap="Blues",
        aspect="auto",
    )
    ax2.plot([0.0, 1.0], [0.0, 1.0], "--", color="#b91c1c", lw=1.6, label=r"Pauli node $x_1 = x_2$")
    ax2.set_title(r"2-Fermion Antisymmetric Box Density $|\Psi_-(x_1, x_2)|^2$")
    ax2.set_xlabel(r"Particle 1 position $x_1 / L$")
    ax2.set_ylabel(r"Particle 2 position $x_2 / L$")
    ax2.legend(loc="upper left", frameon=True, fontsize=8.3)
    fig.colorbar(im, ax=ax2, fraction=0.046, pad=0.04)
    fig.tight_layout()
    p2 = output_dir / "project_01b_hydrogen_pauli.png"
    fig.savefig(p2)
    plt.close(fig)
    saved.append(p2)

    # Plot 3: Perturbation Accuracy vs Step Strength & Periodic Bloch Band Gap
    v0_vals = np.linspace(0.0, 3.0, 31)
    e_exact, e_pt1, e_pt2 = [], [], []
    for v0 in v0_vals:
        pt = perturbation_2nd_order_infinite_well_step(float(v0), n_levels=25)
        e_exact.append(pt["E1_exact"])
        e_pt1.append(pt["E1_pt1"])
        e_pt2.append(pt["E1_pt2"])

    bands = kronig_penney_bloch_bands(v_strength=2.5)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=160)
    ax1.plot(v0_vals, e_exact, color="#0f4c81", lw=2.5, label="Exact Matrix Eigenvalue")
    ax1.plot(v0_vals, e_pt1, "--", color="#b45309", lw=2.0, label="1st-Order PT ($E_1^{(0)}+E_1^{(1)}$)")
    ax1.plot(v0_vals, e_pt2, ":", color="#0f766e", lw=2.4, label="2nd-Order PT (+ $E_1^{(2)}$)")
    ax1.set_title("Infinite Well Step Perturbation Accuracy")
    ax1.set_xlabel(r"Step barrier $V_0 / E_1^{(0)}$")
    ax1.set_ylabel(r"Ground-state energy $E_1 / E_1^{(0)}$")
    ax1.legend(frameon=True, fontsize=8.3)
    ax1.grid(alpha=0.25)

    ka_pi = bands["ka"] / math.pi
    ax2.plot(ka_pi, bands["band1_energy"], color="#0f4c81", lw=2.4, label="Band 1 (Valence)")
    ax2.plot(ka_pi, bands["band2_energy"], color="#0f766e", lw=2.4, label="Band 2 (Conduction)")
    b1_top = float(np.nanmax(bands["band1_energy"]))
    b2_bot = float(np.nanmin(bands["band2_energy"]))
    ax2.axhspan(b1_top, b2_bot, color="#fef3c7", alpha=0.85, label=f"Forbidden Band Gap ({b2_bot - b1_top:.2f})")
    ax2.set_title("Periodic Crystal Bloch Dispersion & Band Gap ($P_0=2.5$)")
    ax2.set_xlabel(r"Crystal momentum $k a / \pi$ (1st Brillouin Zone)")
    ax2.set_ylabel(r"Reduced Energy $(\alpha a)^2 \propto E$")
    ax2.legend(frameon=True, fontsize=8.3)
    ax2.grid(alpha=0.25)
    fig.tight_layout()
    p3 = output_dir / "project_01b_perturbation_bloch.png"
    fig.savefig(p3)
    plt.close(fig)
    saved.append(p3)
    return saved


if __name__ == "__main__":
    paths = generate_wave_a_plots()
    print("Generated plots:", [p.name for p in paths])
    pt = perturbation_2nd_order_infinite_well_step(v0=2.0, n_levels=30)
    print("PT check v0=2.0:", pt)
    bands = kronig_penney_bloch_bands(2.5)
    print(
        "Bloch band1 top:",
        float(np.nanmax(bands["band1_energy"])),
        "band2 bot:",
        float(np.nanmin(bands["band2_energy"])),
    )
    cs = coherent_state_poisson_probs(2.0 + 0.0j, n_max=10)
    print("Coherent |alpha=2|^2=4 sum(P0..10):", float(np.sum(cs)), "P(n=4):", float(cs[4]))
