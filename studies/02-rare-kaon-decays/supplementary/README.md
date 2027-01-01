# Supplementary methods · Rare Kaon Decays

## Scope

See the [current review manuscript](../manuscript/preprint/main.pdf) and its [evidence map](preprint.md).

## Assumptions

Classification gives equal branch weights and losses. The union trials fix theory and auxiliary inputs. The robust design uses its specified calibration scenarios and prespecified target. [Detailed conditions](limits.md)

## Calculations and evidence

Historical section numbers in the evidence table refer to the Phase I manuscript.

[Historical Phase I manuscript](https://github.com/Sarthaksahu777/Project-Zeptoverse/blob/9fd2805ea0393ea20bdac3a9dc4ca4c046d2ebe5/studies/02-rare-kaon-decays/manuscript/main.pdf) · [Source](../src/) · [Tables and arrays](../data/) · [Validation](../validation/) · [Plot generator](../src/plots.py)

| Paper section | Evidence | Interpretation |
|---|---|---|
| 1–2 | kaon.py and fit.log | Extract 15 and 6 rows from disjoint periods. Check the 21 × 8 numeric matrix by SHA-256 before profiling. The two candidate totals are 51 and 33. |
| 3 | forecast.csv, fit.log, anchors.log | The base scenario uses 400,000 draws with seed 1729. Seeds 11–18 test variability in eight smaller runs. |
| 4 | theory.py, theory.log, profile.csv, power.py, power.log | Compare fixed and profiled inputs with exact or design neutral sensitivity. The repeated-experiment test fixes theory inputs. |
| 5 | coherence.py, geometry.csv, geometry.log | Gram determinants and ideal tagging estimates depend on the assumed amplitude basis. |

**Classification.** Rates x and y are branching fractions multiplied by 10¹¹. Rows of cdf.csv correspond to counts 0 through 400, columns to the lower and upper neutral rates. The empirical mean misclassification probability at the minimizing cut of 111 is 0.0207725. The reported 0.0208688 integrates Poisson CDFs at that same cut over simulated means. The counts select the cut. The integral estimates its risk. The branches plot uses first differences of the sampled CDF and the fit.log central value and endpoints.

**Power.** The toys matrix in power.npz contains exposure multiplier, truth index and the two branch deviances. Indices 0–4 correspond to the low endpoint, high endpoint, 5.0, 5.9 and 6.5. Seed 9262 gives 25,000 trials in each of ten groups. Reject when the smaller deviance exceeds 3.84146. The tests plot pairs these fractions with profile.csv. Shared draws correlate groups. The result at four times charged exposure is conditional on the assumed scaling.

Historical first.log and initial.txt document an earlier implementation. Use fit.log and the current source for inference. The category likelihood omits unavailable event and nuisance correlations.

Figure captions are in [main.tex](https://github.com/Sarthaksahu777/Project-Zeptoverse/blob/9fd2805ea0393ea20bdac3a9dc4ca4c046d2ebe5/studies/02-rare-kaon-decays/manuscript/main.tex). The [replay guide](../../../project-docs/reproduction.md) specifies dependencies, inputs and tolerances.

The [numerical index](numerical-index.csv) links manuscript lines to the original Report.md and relevant logs by section. Numeric tokens include citation identifiers and equation indices. The index tracks transcription. See the replay guide for the scope of numerical testing.

## Reproduction

See the [study instructions](../README.md#reproduction-instructions) and [validation report](../validation/README.md).

## Technical supplement

[Power methods](power-methods/main.pdf) · [LaTeX source](power-methods/main.tex)

## Specialist review

[Open technical questions](questions.md) · [Phase II integration](integration.md)
