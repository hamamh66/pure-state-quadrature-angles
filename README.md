# How many quadrature angles does purity need?

Reproducible computations for the article *"How many quadrature angles does purity need? Invisible operators, visibility theorems and a scaling law for discriminating pure optical modes"* (H. Hamam).

## Problem

Two orthogonal pure states in the span of the first $D$ Hermite–Gaussian functions are to be discriminated from intensity images recorded at a fixed menu of $K$ fractional Fourier angles, or equivalently from homodyne data at $K$ local-oscillator phases. The question is how the worst-case photon cost scales with $D$ and $K$.

## Contents

| File | Description |
|---|---|
| `Angle_Threshold_Exploration.ipynb` | Notebook reproducing every number, table and figure of the article |
| `results/e2_results.json` | Hardest pairs found, $D=12$–$72$, $D/K\in\{1.5,2,3,4,6\}$, jittered and golden menus |
| `results/e5_results.json` | Hardest pairs found, $D=96$–$144$, $D/K\in\{2,3,4\}$ |
| `results/e6_results.json` | Hardest pairs found for two-grid menus, $D=24$–$144$ |
| `results/e3_results.json` | Targeted search (projected descent on rank-two operators) |
| `results/e4_results.json` | Hermite-band energy of the hard pairs |
| `results/pairs/` | Coefficient vectors of every hard pair found (`.npz`) |

## Notebook sections

1. Core routines: Hermite basis, menus, image discrepancies with analytic gradients, exact orthonormality.
2. Reference checks: gradient test, $K=D$ benchmark, rank $K(2D-K)$ of the measurement map.
3. General-pair search at fixed ratio $D/K$ (jittered and golden menus).
4. Targeted search on rank-two operators.
5. Scaling fits.
6. Two-grid menus.
7. Combined fits over 80 configurations and the scaling figure.
8. Hermite-band energy of the hard pairs.
9. Numerical checks of the theorems (invisible operators, moment inequality, explicit lower bound).

## Usage

```
pip install -r requirements.txt
jupyter notebook Angle_Threshold_Exploration.ipynb
```

By default the notebook loads the stored results in `results/` and runs in a few minutes. Set `RECOMPUTE = True` in the first code cell to rerun all searches (about 1.5 h on two CPU cores). The output folder can be changed with the environment variable `ANGLE_THRESHOLD_OUT`.

## Citation

See `CITATION.cff`.

## License

MIT License (see `LICENSE`).
