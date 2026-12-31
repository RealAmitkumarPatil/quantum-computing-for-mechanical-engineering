# Quantum Computing for Mechanical Engineering

A free, open, self-paced course that teaches quantum physics and quantum computing to **mechanical engineers**. Every quantum idea is anchored to something you already know: finite element modal analysis ($\mathbf{K}\boldsymbol{\phi} = \lambda \mathbf{M}\boldsymbol{\phi}$), Cauchy stress, vibrations, heat transfer, structural sizing, and CFD.

The syllabus is benchmarked against **MIT 8.04 / 8.05 / 8.370**, **Stanford EE 222 / EE 223 / CS 269Q**, **UC Berkeley CS 191 / Math 275**, **Caltech Ph 219**, **Yale PHYS 201 (QM Lectures 19–25)**, and **TU Delft (QIST4310/4320 & DelftX QuTech MOOCs)**. See [curriculum/university_syllabus_benchmark.md](curriculum/university_syllabus_benchmark.md).

> **Open & non-commercial.** This material is free to use. The site is 100% static (no ads, paywalls, or trackers) and every engineering example is a standard textbook problem: coupled spring-mass oscillators, 3D Cauchy stress tensors, 1D heat diffusion, 2-bar trusses, and D2Q9 cavity flows.

> **Physics integrity.** Conceptual visualizations (video clips) are kept separate from exact numerical simulations (NumPy, SciPy, Qiskit). Where quantum algorithms are discussed, NISQ noise limits, error-correction overhead, and classical-vs-quantum trade-offs are stated plainly. No speedups are claimed that the hardware or the math cannot support.

---

## Course Structure (5 Modules · 24 Lessons · 6 Simulation Projects)

Full module map: [curriculum/syllabus.md](curriculum/syllabus.md).

| Module | Topic | Mechanical engineering anchor | Content |
| :--- | :--- | :--- | :--- |
| **1** | Foundations: state vectors, Hermitian observables, unitarity, collapse, Heisenberg picture, POVMs | FEA modal analysis, Cauchy stress, Eulerian/Lagrangian frames, strain-rosette sensor fusion | 5 lessons + Project 1 |
| **2** | Quantum mechanics core: double slit, Stern–Gerlach, Schrödinger wells, tunneling, 3D hydrogen and Pauli exclusion, perturbation theory and Bloch bands | Acoustic waves, gyroscopes, fluid continuity, shell harmonics, phononic stop-bands | 6 lessons + Project 1B |
| **3** | Qubits, Bloch sphere, tensor products, NISQ noise, quantum walks | 3D rotations, DOF scaling, viscous damping vs. $T_1/T_2$, 1D heat diffusion | 4 lessons + Project 2 |
| **4** | Core quantum algorithms, cryptography, hardware: phase kickback, Deutsch–Jozsa, Grover, QFT/QPE/Shor, BB84, cryogenics | Reversible gears, catalog lookup, FFT caveats, break-seal QBER, 15 mK dilution cryostats | 3 lessons + Project 2B |
| **5** | Scientific computing: Trotter–Suzuki splitting, HHL, LCU/block encoding/QSVT, VQE, QAOA, quantum lattice Boltzmann | Strang operator splitting, $\mathbf{K}\mathbf{u}=\mathbf{f}$, Chebyshev preconditioners, $\min\Pi$, truss sizing, LBM cavity CFD | 6 lessons + Projects 3 and 3B |

There is also a **10-act narrated documentary** on the history of quantum mechanics (1900 to today) with an interactive Planck / Bell–CHSH lab: open [`web/history_podcast.html`](web/history_podcast.html).

---

## Repository Layout

```text
.
├── README.md
├── HOSTING_GUIDE.md                 # Free static hosting on GitHub Pages or Cloudflare Pages
├── requirements.txt                 # Python dependencies for the simulation projects
├── LICENSE.md                       # Which license covers what (MIT code, CC BY 4.0 content)
├── LICENSE-CODE.txt                 # MIT
├── LICENSE-CONTENT.txt              # Creative Commons Attribution 4.0 International
├── .github/workflows/deploy-pages.yml
├── curriculum/                      # Lecture notes, slides, quizzes, video prompt scripts, syllabus
├── projects/                        # Runnable simulations + notebooks + tests (Projects 1 to 3B)
└── web/                             # The static course site: lessons, tutor, audio, video, plots
```

---

## Quickstart

### 1. Browse the course site locally
```powershell
python -m http.server 8765 --bind 127.0.0.1 --directory web
# Open http://127.0.0.1:8765/index.html
```

### 2. Run the simulation projects
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -v projects
```

Each project folder contains `simulation.py` (the model), `notebook.ipynb` (a guided walk-through), and `test_simulation.py` (checks for conservation laws and classical limits, such as probabilities summing to 1).

### 3. Publish your own copy
See [HOSTING_GUIDE.md](HOSTING_GUIDE.md).

---

## License

- **Code** (Python in `projects/`, plus the HTML/CSS/JavaScript of the course site): [MIT](LICENSE-CODE.txt).
- **Content** (lessons, slides, quizzes, figures, audio, video, written docs): [CC BY 4.0](LICENSE-CONTENT.txt). Please credit the course when you reuse it.

Details and a suggested attribution line are in [LICENSE.md](LICENSE.md).
