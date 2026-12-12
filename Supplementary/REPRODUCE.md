# Reproduction notes

Keep Figures and Supplementary at the project root.

## Reproduce the verification

From Supplementary, run

    c++ -std=c++17 -O3 verify.cpp -o verify
    python3 audit.py ./verify

The Python driver needs only the standard library. It prints the full regression, holdouts (jit, jit2, golden, two, then D above 72) and summaries for relative integration change and best-to-mean exponent. Each regression reports test size, coefficients in intercept, gap and log dimension order, RMS and maximum absolute residual. allocation.csv contains the 63 pair-level checks. The C++ evaluator reads the vectors and angles supplied by the driver.

Run Angle_Threshold_Exploration.ipynb from the project root or Supplementary with Python, NumPy, SciPy, Matplotlib and Jupyter. Default mode reads the summaries and vectors. RECOMPUTE=True starts fresh searches under rerun/. The revised search uses stable seeds and a thread pool. The archived searches used process-dependent Python hashes for their seeds, so fresh starts need not reproduce the same local minima. The two-grid archive contains summary statistics only.

## Evidence and limitations

The archive holds 108 NPZ files with the coefficient vectors of the jittered and golden searches. The independent evaluator checked orthogonality and affinities on the 63 jittered and golden pairs in the regression. All 80 rows were used in regression checks. The 17 two-grid rows were included from e6. No new global optimization or detector experiment is claimed. Bootstrap intervals are descriptive. The restricted two-grid conjecture remains open.

## New studies in Supplementary/design

Use Python 3.12 and a C++17 compiler with CBLAS. From Supplementary/design, the following rebuilds the new calculations on macOS. Run in a working copy to keep the archived tables unchanged. On Linux replace -framework Accelerate with -lopenblas and install CBLAS development headers. Standard-library random normal draws may differ by compiler.

    python3 menus.py > menus.txt
    c++ -O3 -std=c++17 lobes.cpp -framework Accelerate -o lobes
    ./lobes .03 < menus.txt > coarse.csv
    ./lobes .015 < menus.txt > fine.csv
    c++ -O3 -std=c++17 search.cpp -framework Accelerate -o search
    ./search < menus.txt > search.csv
    python3 noise.py
    python3 checks.py
    python3 summarize.py
    python3 charts.py

The final three commands can run directly on the supplied tables without compilation. The charts script writes six vector PDFs into Figures. The original scaling chart is from the fixed-ratio notebook.

- menus.txt stores D, c, K, design name, maximum phase factor and angles in radians.
- coarse.csv and fine.csv contain 864 structured trials each. scaled_gap is K times the largest gap divided by pi. B is the equal allocation exponent and b its best-angle counterpart. Exact aliases override all finite trial budgets.
- search.csv contains 162 results. p=1 and p=8 are separate objectives. Code 9 denotes p=8 after p=1. Start 0 uses projected lobes and start 1 a random frame. For sequential runs initial is the eighth-power objective at the warm start. Coarse and final reporting steps are .015 and .0075, distinct from the .03 optimization step. Compare minima across the two starts for a given design and objective.
- noise.csv contains 600 model evaluations. The copy bounds before rounding use the equal-prior 5 percent target. Zero in universal_lower denotes a vacuous overlap bound at unit transmission and zero jitter. The finite bin model has overflow bins, whereas the bin-width theorem assumes an unsaturated real line.
- checks.py tests 20 loss inversions, the table counts, exponent ordering and a five-width slice by independent integration. The detector sweep uses no laboratory data.

## Opening schematic and verification

Figure 1 is Figures/framework.pdf. The complete macOS drawing source is Supplementary/framework/framework.swift. Rebuild from the project root with

    swift Supplementary/framework/framework.swift Figures/framework.pdf

The Swift command also produces a PNG preview.

Run the numerical audit from the project root with

    sh verify.sh

The script compiles the independent evaluator, reruns the fixed-ratio audit, checks the design tables and loss calculations, and regenerates Supplementary/design/phase_check.csv. The latter has 64 rows for two pairs, two menus, four efficiencies and four jitter values. B and b denote the mean and maximum negative log affinity. The audit regenerates allocation.csv and phase_check.csv and does not launch the full optimization campaign.
