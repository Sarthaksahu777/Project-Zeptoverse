# Molecular EDM

Sarthak Sahu · Independent researcher

Public research contact [sar2tech@gmail.com](mailto:sar2tech@gmail.com).

## Overview

Study of electron electric-dipole identifiability under alternative scalar and nucleon responses in molecular measurements. Independent scientific review remains pending. [Author contribution and AI assistance](../../project-docs/AI-use-disclosure.md)

## Research question

Which combinations of molecular responses isolate the electron dipole, and how does the inferred precision depend on the allowed nuisance directions?

## Main findings

- With nominal responses and independent measurement errors, a prospective BaF uncertainty of **3.06749 U** recovers the restricted-model precision, where U = 10⁻³⁰ e cm. Independent differential neutron-response shifts of **1.26846%** can erase identifiability within the specified ratio intervals.
- A free unmatched BaF residual can remove three-system identifiability in the hybrid EFT example. With nominal responses and independent errors, the four-system contrast that cancels that residual retains a **46.17 U** uncertainty floor even at perfect YbF precision.

## Methodology

Propagate the response-matrix inverse, test determinant signs and feasibility at rank loss, compare finite-nucleus density models, and optimize variance plus squared worst-case bias under a bounded residual. See the [methods and evidence guide](supplementary/README.md) and [provenance record](literature/README.md).

## Assumptions

The crossover uses nominal responses and independent errors. The rank threshold uses the stated response intervals. The energy conversion assumes unit coupling and maximal phase in the specified one-loop example. [Detailed assumptions and interpretation limits](supplementary/limits.md)

## Results and figures

![Worst conditional uncertainty and required BaF precision grow as independent neutron-response variation increases.](figures/bounds.png)

Worst conditional uncertainty and required BaF precision grow as independent neutron-response variation increases. See the [figures](figures/), [derived data](data/) and [validation report](validation/README.md).

## Reproduction instructions

Set up Python 3.14.5 using the [project reproduction guide](../../project-docs/reproduction.md). Run from the repository root in PowerShell with fresh output directories.

~~~powershell
& $py -m pip check
& $py tools/verify_integration.py
& $py tools/verify_packages.py
& $py tools/check_results.py
& $py tools/audit_edm.py
& $py tools/replay.py replay-public
& $py phase-ii/replay.py replay-phase2
& $py tools/check_figures.py replay-public replay-phase2
& $py tools/build_preprints.py replay-preprints
~~~

Public replay runs the fit, response optimization, finite-nucleus and radial calculations and isotope analysis. Compare the isotope and skin tables with the retained data. The build requires XeLaTeX.

## Limitations

The rank threshold measures model sensitivity. The conditional scale does not give a universal mediator exclusion. Joint theory covariance, matched response coefficients and achievable measurement precision remain uncertain.

## Open questions

Ask specialists to check conventions and isotope inputs, common EFT matching across species, and realistic covariance and running-time assumptions. [Specialist review questions](supplementary/questions.md)

## Related Phase II work

The manuscript integrates nucleon-EDM matching, four-system estimation, bounded risk and BaF/YbF allocation. The companion retains the full response and design examples. [Phase II technical report](../../phase-ii/D/Report.md)

## Manuscript and reviewer package links

[Current review PDF](manuscript/preprint/main.pdf) · [LaTeX and bibliography](manuscript/preprint/) · [Standalone reviewer package](../../review-packages/03-edm-review.zip)

Cite the paper title, author and exact Git revision. The [version guide](../../project-docs/overview.md) labels the [original manuscript](manuscript/main.pdf) and [combined historical draft](manuscript/v2/main.pdf).
