# Evidence for the revised paper

Table 1 and Figure 1 use the input rows of edm.py. For the energy conversion 1 U/e equals 1e−32 m. Table 2 uses the box lines of robust.log. Figure 2 uses the corner solver. The central skin.csv row has model skin, grid 0.01 fm, energy ratio 1, slope 1.01 and offset −0.04 fm. Compare grid 0.005, halo and sphere.

For standalone replay copy src to a fresh working directory and run edm.py, robust.py, skin.py, radialcheck.py and pairs.py there in that order. Compare CSV files to data and stdout to the replay logs.

## Original Phase I section numbering and production notes

The table below uses the original manuscript numbering. Historical logs beyond the replay are retained in the research checkout.

| Paper section | Evidence | Interpretation |
|---|---|---|
| 1–3 | edm.py, edm.log, robust.py, robust.log | Input conversion, folded limits, restricted and expanded fits, additional systems and offsets. |
| 4 | edm.py and robust.py | Determinant signs, linear feasibility, explicit rank-loss witnesses and corner extrema. Seed 5459 checks sampled interiors. |
| 5 | skin.py, skin.csv, skin.log, radialcheck.py, radialcheck.log | Compare density models, steps in fm and independent small-charge expansion. |
| 6 | isotopes.csv, pairs.py and pairs.log | Isotope ratios and allocation under equal precision per unit time. |

**Units.** One U is 10⁻³⁰ e cm. Scalar couplings are in billionths. The basis plot uses measured equivalent dipoles and errors from edm.py. It propagates independent errors through two fits. For the three-row inverse, the squared electron uncertainty equals the sum of the squared products of each first-row inverse coefficient and measurement error. Solving that relation for the BaF error at the restricted target gives 3.06749 U.

**Stability.** The bounds plot calls the same corner optimizer as the tables. The singularity test uses proton and neutron columns, with ratios fixed or varied in the stated brackets. A common nonzero neutron rescaling preserves their span. The adversarial witness changes the span differentially. The correlated skin example instead yields about 3.09 U. Neither ensemble determines the true response covariance.

H, T and B in skin.csv are fractional overlap shifts for Hf, Th and Ba. The grid is in fm. SD and crossover columns in both CSVs use U. The BaF design points are prospective. The demonstration is separate. prior-units records are historical diagnostics.



[Replay logs](../../../project-docs/phase-iii-validation/phase1/03-molecular-edm/) · [Reproduction](../../../project-docs/reproduction.md)
