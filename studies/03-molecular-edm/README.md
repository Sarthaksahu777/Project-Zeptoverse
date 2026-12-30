# Which measurements isolate the electron dipole?

[Manuscript](manuscript/main.pdf) · [LaTeX](manuscript/main.tex) · [Supplement](supplementary/README.md) · [Project](../../README.md)

Two precise molecular measurements constrain an electron dipole and one common scalar coupling. Allowing separate proton and neutron responses leaves a null direction that changes the electron dipole freely.

A projected BaF standard deviation of **3.07 × 10⁻³⁰ e cm** would match the current restricted precision in the nominal three-source fit. Within specified ratio intervals, a 1.268% differential neutron response can erase identifiability. That percentage is a mathematical threshold for an uncertainty model. It estimates no actual nuclear error.

![Worst attainable precision and allowed BaF measurement error under response variation](figures/bounds.png)

## Reproduce the results

Follow the [environment and commands](../../project-docs/reproduction.md) from the repository root. The default replay runs all five calculations from the coefficients in the source. The [source index](literature/source-index.csv) records the underlying publications. No external dataset is required for the numerical replay.

The [data](data/) directory contains analysis products. The [source](src/) and [validation records](validation/) document the calculations. Each [figure](figures/) has a vector PDF and PNG preview. See the supplement for units and provenance.
