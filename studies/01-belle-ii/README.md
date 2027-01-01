# Belle II

Sarthak Sahu · Independent researcher

Public research contact [sar2tech@gmail.com](mailto:sar2tech@gmail.com).

## Overview

Study of truth-bin reweighting and simulation uncertainty in an external reinterpretation of the Belle II invisible-decay measurement. Independent scientific review remains pending. [Author contribution and AI assistance](../../project-docs/AI-use-disclosure.md)

## Research question

How large are the truth weights at the reported modes, and which reweighted uncertainties can be inferred from published aggregate simulation information?

## Main findings

- The truth-weight maxima at the archived modes are **44.6446 at Γ = 0.1 GeV** and **12.7718 at Γ = 0.5 GeV**. Direct numerical integration reproduces the analytic result.
- Two synthetic event allocations preserve nominal yields, counts and row variance budgets while giving different reweighted variances.

## Methodology

Integrate the positive-mass-squared line shape over truth bins, fold it using nominal detector-cell fractions and construct variance witnesses with matched aggregates. Compare the observed mass scan with the retained conditional simulations. See the [methods and evidence guide](supplementary/README.md) and [provenance record](literature/README.md).

## Assumptions

The line shape, denominator and parameter domain follow the external reinterpretation. The variance examples use synthetic allocations with the stated shared budgets. [Detailed assumptions and interpretation limits](supplementary/limits.md)

## Results and figures

![Inclusive-tag cell support and inferred event equivalents are shown alongside the variation of a high-mass limit across simulation models.](figures/response.png)

Inclusive-tag cell support and inferred event equivalents are shown alongside the variation of a high-mass limit across simulation models. See the [figures](figures/), [derived data](data/) and [validation report](validation/README.md).

## Reproduction instructions

Set up Python 3.14.5 using the [project reproduction guide](../../project-docs/reproduction.md). Run from the repository root in PowerShell with fresh output directories.

~~~powershell
& $py -m pip check
& $py tools/verify_integration.py
& $py tools/verify_packages.py
& $py tools/check_results.py
& $py tools/audit_belle.py
& $py tools/replay.py replay-public
& $py phase-ii/replay.py replay-phase2
& $py tools/check_figures.py replay-public replay-phase2
& $py tools/build_preprints.py replay-preprints
~~~

Public replay recomputes rounded-mode weights and summaries from supplied inputs. The exact-mode route additionally takes the pinned model JSON. The chains and global fits require the historical inputs listed in the project reproduction guide. The build requires XeLaTeX.

## Limitations

The excess over five concerns the bound in the external reinterpretation. The variance witnesses show an ambiguity under the stated aggregates. Event-level second moments and the production fit configuration still require specialist assessment.

## Open questions

Ask a specialist to check the denominator and parameter domain, what the aggregate budgets imply under event sharing, and which production bounds control the conditional scan. [Specialist review questions](supplementary/questions.md)

## Related Phase II work

The companion studies response information, covariance and conditions for making omitted directions observable. Its results remain in the companion and the historical technical supplement. [Phase II technical report](../../phase-ii/B/Report.md)

## Manuscript and reviewer package links

[Current review PDF](manuscript/preprint/main.pdf) · [LaTeX and bibliography](manuscript/preprint/) · [Standalone reviewer package](../../review-packages/01-belle-review.zip)

Cite the paper title, author and exact Git revision. The [version guide](../../project-docs/overview.md) labels the [original manuscript](manuscript/main.pdf) and [combined historical draft](manuscript/v2/main.pdf).
