# Can neutral kaons distinguish two charged-rate solutions?

[Manuscript](manuscript/main.pdf) · [LaTeX](manuscript/main.tex) · [Supplement](supplementary/README.md) · [Project](../../README.md)

An approximate likelihood for 21 NA62 categories gives a charged branching fraction of **9.58 × 10⁻¹¹**. A universal real multiplier then permits two neutral rates, 3.27 or 9.67 in the same units.

At the assumed KOTO II exposure the mean classification error is about 2.1% if one branch holds. With a true intermediate rate of 5.9, the test rejects both branches in 22.6% of simulations. These questions have different denominators. Neither prediction is a KOTO observation. Complex or flavour-dependent amplitudes admit further solutions.

![Two real solutions, allowed flavour region and conditional count predictions](figures/branches.png)

## Reproduce the results

Follow the [environment and commands](../../project-docs/reproduction.md) from the repository root. Use the PDF option to extract the NA62 rows, profile the likelihood and regenerate the forecasts. The [source index](literature/source-index.csv) records PDF hashes. The distributed check reads the simulated count CDF and trial matrix.

The [data](data/) directory contains analysis products. The [source](src/) and [validation records](validation/) document the calculations. Each [figure](figures/) has a vector PDF and PNG preview. See the supplement for units and provenance.
