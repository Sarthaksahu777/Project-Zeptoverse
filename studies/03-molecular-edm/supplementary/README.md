# Supplementary methods · Molecular EDM

## Scope

See the [current review manuscript](../manuscript/preprint/main.pdf) and its [evidence map](preprint.md).

## Assumptions

The crossover uses nominal responses and independent errors. The rank threshold uses the stated response intervals. The energy conversion assumes unit coupling and maximal phase in the specified one-loop example. [Detailed conditions](limits.md)

## Calculations and evidence

Historical section numbers in the evidence table refer to the Phase I manuscript.

[Historical Phase I manuscript](https://github.com/Sarthaksahu777/Project-Zeptoverse/blob/9fd2805ea0393ea20bdac3a9dc4ca4c046d2ebe5/studies/03-molecular-edm/manuscript/main.pdf) · [Source](../src/) · [Tables and arrays](../data/) · [Validation](../validation/) · [Plot generator](../src/plots.py)

| Paper section | Evidence | Interpretation |
|---|---|---|
| 1–3 | edm.py, edm.log, robust.py, robust.log | Input conversion, folded limits, restricted and expanded fits, additional systems and offsets. |
| 4 | edm.py and robust.py | Determinant signs, linear feasibility, explicit rank-loss witnesses and corner extrema. Seed 5459 checks sampled interiors. |
| 5 | skin.py, skin.csv, skin.log, radialcheck.py, radialcheck.log | Compare density models, steps in fm and independent small-charge expansion. |
| 6 | isotopes.csv, pairs.py and pairs.log | Isotope ratios and allocation under equal precision per unit time. |

**Units.** One U is 10⁻³⁰ e cm. Scalar couplings are in billionths. The basis plot uses measured equivalent dipoles and errors from edm.py. It propagates independent errors through two fits. For the three-row inverse, the squared electron uncertainty equals the sum of the squared products of each first-row inverse coefficient and measurement error. Solving that relation for the BaF error at the restricted target gives 3.06749 U.

**Stability.** The bounds plot calls the same corner optimizer as the tables. The singularity test uses proton and neutron columns, with ratios fixed or varied in the stated brackets. A common nonzero neutron rescaling preserves their span. The adversarial witness changes the span differentially. The correlated skin example instead yields about 3.09 U. Neither ensemble determines the true response covariance.

H, T and B in skin.csv are fractional overlap shifts for Hf, Th and Ba. The grid is in fm. SD and crossover columns in both CSVs use U. The BaF design points are prospective. The demonstration is separate. prior-units records are historical diagnostics.

Figure captions are in [main.tex](https://github.com/Sarthaksahu777/Project-Zeptoverse/blob/9fd2805ea0393ea20bdac3a9dc4ca4c046d2ebe5/studies/03-molecular-edm/manuscript/main.tex). The [replay guide](../../../project-docs/reproduction.md) specifies dependencies, inputs and tolerances.

The [numerical index](numerical-index.csv) links manuscript lines to the original Report.md and relevant logs by section. Numeric tokens include citation identifiers and equation indices. The index tracks transcription. See the replay guide for the scope of numerical testing.

## Reproduction

See the [study instructions](../README.md#reproduction-instructions) and [validation report](../validation/README.md).

## Specialist review

[Open technical questions](questions.md) · [Phase II integration](integration.md)
