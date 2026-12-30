# What survives Belle II reweighting?

[Manuscript](manuscript/main.pdf) · [LaTeX](manuscript/main.tex) · [Supplement](supplementary/README.md) · [Project](../../README.md)

A reinterpretation of the Belle II invisible B decay measurement uses a binned signal response. Does a bound on truth weights survive evaluation at the archived fits? Can the response alone determine how finite simulation affects inference?

The maximum truth weights are **44.64 and 12.77** for widths 0.1 and 0.5 GeV. Folding with the response reduces the maxima to 7.52 and 7.55. The stated bound of five fails at both points. This arithmetic alone gives no reason to cap signal weights or discard the fit.

The second question needs event-level information. Holding cell sums and variance budgets fixed allows different allocations of squared weights. The resulting limits and scan tails are conditional on the response model and search domain.

![Null crossing probabilities as the upper mass endpoint increases](figures/search.png)

## Reproduce the results

Follow the [environment and commands](../../project-docs/reproduction.md) from the repository root. Run the distributed checks for both caps and the direct sample. Use the archive option for the fitted weights, prior scores and response checks. See the [literature review](literature/README.md) for the experimental releases.

The [data](data/) directory contains analysis products. The [source](src/) and [validation records](validation/) document the calculations. Each [figure](figures/) has a vector PDF and PNG preview. See the supplement for units and provenance.
