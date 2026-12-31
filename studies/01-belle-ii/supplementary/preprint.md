# Evidence for the revised paper

Table 1 uses physics.py, scores.log and support.log. Mode tuples (mass in GeV, strength in millionths, SM scale) are (2.10502958, 9.10229527, 1.00001361) and (2.22600063, 11.06925729, 0.99994954). The input likelihood and measurement are HEPData 166082 and 146803. The public check integrates the line shape with these rounded parameters and the bin grid and SM integrals in [inputs.npz](../../../phase-ii/B/inputs.npz).

Table 2 uses worlds.py and support.log. Counts are ceil(Z / (0.75 times the reference mark)). The inclusive budget is the lesser of the squared released error and the efficiency-derived sum. For the hadronic tag subtract the square of 16% of the yield from the squared error. The reference scenario distributes the residual proportionally and uses B = 0.00036 Z for the inclusive tag. The efficiency scenario instead infers marks from coarse efficiencies. These are assumptions about simulation noise.

Figure 1 is response, Figure 2 search and Figure 3 calibration. The latter uses fixed0.1 and fixed0.5 for the repaired 2.1 GeV tests and stress00 for the fixed 4.5 GeV test. At 4.5 GeV stress.py uses a 50-fold template times 10. The additional posterior figure is a historical histogram comparison. The support diagnostic includes an abnormal optimizer return at 2.1 GeV and width 0.5. The affected limit is excluded from the paper.

## Original Phase I section numbering and production notes

The table below uses the original manuscript numbering. Historical logs beyond the replay are retained in the research checkout.

| Paper section | Evidence | Interpretation |
|---|---|---|
| 2–3 | physics.py, scores.py, scores.log, comparison.log, diagnostics.log, quadrature.log | The standardized mode score implies an additional precision close to 0.25. The historical default is a candidate explanation. Production settings remain unknown. |
| 4 | audit.py, worlds.py, support.py, support.log, influence.csv | Cell support and propagated limits. Equal row budgets do not fix cellwise second moments. |
| 5 | recovery.log, domain.log, refine01.log, refine05.log, summary.log, direct.log | Use the repaired grid. main.log records a failed pilot and must be excluded from estimates. |
| 6 | stress.py and summary.log | Use fixed instead of unrepaired cover rows at 2.1 GeV. |

**Scan estimator.** Each scan NPZ stores mass in GeV, importance ratio per simulated row and twice the fitted log-likelihood gain under base and wide strength caps. Row zero contains the observation. For each remaining row multiply its threshold indicator by its ratio, then take the ordinary mean. The standard error is the population SD of those products divided by the square root of the row count. The direct NPZ instead contains unweighted screened maxima. The 37 crossings have a binomial interval conditional on screening. The broad prior window ends at 3.2 GeV, whereas the common diagnostic window in summary.log ends at 3.0.

**Plots.** search and calibration read the scan arrays. Calibration also reads simulated fixed and stress statistics in diagnostics.npz, using 3.84146 as cutoff. The same file holds the cell counts and selected equivalents for response, paired with influence.csv, and 52-bin posterior densities for posterior. Keys 01 and 05 followed by 0, 1 or 2 denote width and auxiliary-only, updated or archived chains. The strength unit is 10⁻⁶. aggregate.py derives this compact product in the original closure layout. Histograms cannot recover the chains.

Original random streams include 58427 for posterior sampling, 71235 plus 100 times width for the tilted scan, 250823 through 250828 for direct batches and 74606 plus ten times scenario index plus response index for stress tests. Full toy production used Python 3.12, NumPy 2.4.5, SciPy 1.17.1 and Numba 0.65.1. It also requires the original intermediate arrays and sibling audit directory. The curated replay does not regenerate those campaigns.



[Replay logs](../../../project-docs/phase-iii-validation/phase1/01-belle-ii/) · [Reproduction](../../../project-docs/reproduction.md)
