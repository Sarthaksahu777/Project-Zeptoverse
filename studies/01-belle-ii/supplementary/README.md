# Supplementary methods · Belle II

## Scope

See the [current review manuscript](../manuscript/preprint/main.pdf) and its [evidence map](preprint.md).

## Assumptions

The line shape, denominator and parameter domain follow the external reinterpretation. The variance examples use synthetic allocations with the stated shared budgets. [Detailed conditions](limits.md)

## Calculations and evidence

Historical section numbers in the evidence table refer to the Phase I manuscript.

[Historical Phase I manuscript](https://github.com/Sarthaksahu777/Project-Zeptoverse/blob/9fd2805ea0393ea20bdac3a9dc4ca4c046d2ebe5/studies/01-belle-ii/manuscript/main.pdf) · [Source](../src/) · [Tables and arrays](../data/) · [Validation](../validation/) · [Plot generator](../src/plots.py)

| Paper section | Evidence | Interpretation |
|---|---|---|
| 2–3 | physics.py, scores.py, scores.log, comparison.log, diagnostics.log, quadrature.log | The standardized mode score implies an additional precision close to 0.25. The historical default is a candidate explanation. Production settings remain unknown. |
| 4 | audit.py, worlds.py, support.py, support.log, influence.csv | Cell support and propagated limits. Equal row budgets do not fix cellwise second moments. |
| 5 | recovery.log, domain.log, refine01.log, refine05.log, summary.log, direct.log | Use the repaired grid. main.log records a failed pilot and must be excluded from estimates. |
| 6 | stress.py and summary.log | Use fixed instead of unrepaired cover rows at 2.1 GeV. |

**Scan estimator.** Each scan NPZ stores mass in GeV, importance ratio per simulated row and twice the fitted log-likelihood gain under base and wide strength caps. Row zero contains the observation. For each remaining row multiply its threshold indicator by its ratio, then take the ordinary mean. The standard error is the population SD of those products divided by the square root of the row count. The direct NPZ instead contains unweighted screened maxima. The 37 crossings have a binomial interval conditional on screening. The broad prior window ends at 3.2 GeV, whereas the common diagnostic window in summary.log ends at 3.0.

**Plots.** search and calibration read the scan arrays. Calibration also reads simulated fixed and stress statistics in diagnostics.npz, using 3.84146 as cutoff. The same file holds the cell counts and selected equivalents for response, paired with influence.csv, and 52-bin posterior densities for posterior. Keys 01 and 05 followed by 0, 1 or 2 denote width and auxiliary-only, updated or archived chains. The strength unit is 10⁻⁶. aggregate.py derives this compact product in the original closure layout. Histograms cannot recover the chains.

Original random streams include 58427 for posterior sampling, 71235 plus 100 times width for the tilted scan, 250823 through 250828 for direct batches and 74606 plus ten times scenario index plus response index for stress tests. Full toy production used Python 3.12, NumPy 2.4.5, SciPy 1.17.1 and Numba 0.65.1. It also requires the original intermediate arrays and sibling audit directory. The curated replay does not regenerate those campaigns.

Figure captions are in [main.tex](https://github.com/Sarthaksahu777/Project-Zeptoverse/blob/9fd2805ea0393ea20bdac3a9dc4ca4c046d2ebe5/studies/01-belle-ii/manuscript/main.tex). The [replay guide](../../../project-docs/reproduction.md) specifies dependencies, inputs and tolerances.

The [numerical index](numerical-index.csv) links manuscript lines to the original Report.md and relevant logs by section. Numeric tokens include citation identifiers and equation indices. The index tracks transcription. See the replay guide for the scope of numerical testing.

## Reproduction

See the [study instructions](../README.md#reproduction-instructions) and [validation report](../validation/README.md).

## Technical supplement

[Covariance supplement](covariance-supplement/main.pdf) · [LaTeX source](covariance-supplement/main.tex)

## Specialist review

[Open technical questions](questions.md) · [Phase II integration](integration.md)
