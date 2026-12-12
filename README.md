# Homodyne discrimination of orthogonal quantum states

Code, data and figure scripts for the article *"Homodyne discrimination of orthogonal quantum states: phase settings, optical loss and copy complexity"* (H. Hamam).

## Problem

Two known orthogonal optical states in the first $D$ Fock levels are to be told apart from homodyne outcomes recorded at a menu of $K$ local-oscillator phases fixed in advance. The article asks how many preparations (copies) are needed in the worst case, as a function of $D$, $K$, the optical transmissivity $\eta$ and the phase jitter $\sigma$.

## Contents

| Path | Description |
|---|---|
| `Supplementary/Angle_Threshold_Exploration.ipynb` | Fixed-ratio study: search for hard pairs, scaling fits, band analysis and numerical checks of the theorems |
| `Supplementary/e2_results.json`, `e5_results.json`, `e6_results.json` | Hardest pairs found for jittered, golden and two-grid menus, $D=12$ to $144$ |
| `Supplementary/e3_results.json`, `e4_results.json` | Targeted search and Hermite-band energies |
| `Supplementary/pairs/` | Coefficient vectors of the jittered and golden hard pairs (`.npz`) |
| `Supplementary/verify.cpp`, `audit.py`, `allocation.csv` | Independent C++ evaluation of the stored pairs, regression and hold-out checks |
| `Supplementary/design/` | Growing-ratio study up to $D=1024$: phase menus, structured and unrestricted adversaries, detector model with loss, jitter and binning, figure scripts and tables |
| `Supplementary/framework/framework.swift` | Drawing source of the setup schematic (macOS) |
| `Figures/` | Vector figures of the article |
| `verify.sh` | Runs the numerical audit from the project root |
| `Supplementary/REPRODUCE.md` | Step-by-step reproduction notes, table formats and platform remarks |

## Quick start

```
pip install -r requirements.txt
sh verify.sh
jupyter notebook Supplementary/Angle_Threshold_Exploration.ipynb
```

`verify.sh` needs a C++17 compiler and Python 3. It recompiles the independent evaluator, repeats the fixed-ratio regression and hold-out checks, and tests the design tables, the loss inversion and the detector calculations. It regenerates `allocation.csv` and `design/phase_check.csv` and does not launch the optimization campaign.

The notebook loads the stored results by default and runs in under a minute. Setting `RECOMPUTE = True` in its first code cell reruns all searches under `rerun/` (about 1.5 h on two CPU cores).

Rebuilding the growing-ratio tables from scratch needs CBLAS; the commands are listed in `Supplementary/REPRODUCE.md`.

## Scope of the numerical evidence

The searches return candidate hard pairs and cannot certify global optima. The detector sweep is a numerical model and uses no laboratory data. Stored vectors are available for the jittered and golden searches; the two-grid series is provided as summary values.

## Citation

See `CITATION.cff`. The archived release is available from Zenodo.

## License

MIT
