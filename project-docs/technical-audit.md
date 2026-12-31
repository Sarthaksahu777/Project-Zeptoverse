# Technical audit of the three working preprints

31 December 2026 · Sarthak Sahu · Independent researcher

Independent scientific review remains pending. Here an independent calculation means a second numerical implementation within this audit. It still shares physical assumptions and input records. Reproduction means that the specified code returned the recorded outputs within its comparison tolerances. Neither constitutes external replication.

| Study | Reproduced from the repository | Additional checks | Still conditional |
|---|---|---|---|
| Belle II | Truth peaks, stored scan and fixed-mass summaries, plots | Independent quadrature, archive-dependent folds, mark allocations and score projections | Actual simulation covariance, fit settings, scan and chain generation |
| Rare kaon decays | 21-category fit, branch rule, 250,000 trials and Phase II design tables | Same replay with archived text and with two hash-matched NA62 PDFs | Forecast exposures, theory, calibration scenarios and target choice |
| Molecular EDM | Five Phase I scripts and Phase II response and nuclear tables | Direct matrix inversion and explicit rank-loss witnesses | Coupling basis, molecular responses, nuclear model and measurement covariance |

For the separate implementations and detailed checks, see the [kaon audit](../studies/02-rare-kaon-decays/supplementary/audit.md), [molecular audit](../studies/03-molecular-edm/supplementary/audit.md) and [reviewer packages](../review-packages/README.md).

Follow the [reproduction guide](reproduction.md). The public route uses [kaon checks](../tools/audit_kaons.py), [EDM checks](../tools/audit_edm.py), [result checks](../tools/check_results.py), [quadrature and allocation checks](../tools/audit_belle.py), [study replay](../tools/replay.py) and [follow-up replay](../phase-ii/replay.py). Run the archive variant separately. Five archive inventories covering 643 files matched their unpacked and ZIP copies. Both regenerated inventory CSVs matched the preserved indexes byte for byte.

## Belle II

The claim being tested appears in [Gärtner et al., III.B](https://arxiv.org/pdf/2602.09666#page=3). It concerns the external reinterpretation. [Belle II](https://arxiv.org/abs/2507.12393) supplies the likelihood context. The [implementation](https://github.com/lorenzennio/knunu-bkx-reinterpretation/tree/74f0a3f0b44dbcf52e953b02a5f264345de96faf) and [posterior deposit](https://doi.org/10.5281/zenodo.20509926) are separate sources. No private collaboration data were used.

### Truth and detector ratios

For t equal to squared mass, integrate mΓ / ((t−m²)² + (mΓ)²) by substituting (t−m²)/(mΓ). The primitive is arctangent. The integral on the positive half-line is π/2 + arctan(m/Γ). Do not renormalize over the finite grid. Dividing the integrated signal plus scaled SM by the positive nominal SM bin content gives s + uFᵢ/Sᵢ. A uniform differential bound would survive a positive weighted average. A folded ratio is another average, now over each nominal response row with the unmatched column held at one. This conclusion depends on using the same denominator and parameter domain as the quoted bound.

The original scripts are in [Belle source](../studies/01-belle-ii/src/). The archive route uses physics.py, audit.py, scores.py and support.py with Closure.zip. The HEPData map comparison and MAP checksum checks ran. The second implementation uses 96-point Gauss–Legendre quadrature and a factored momentum polynomial, independently of the adaptive SM integral and analytic resonance implementation. Across 100 bins, the largest absolute SM discrepancy against [inputs.npz](../phase-ii/B/inputs.npz) was 4.60 × 10⁻¹⁷ in millionths. Changing order from 48 to 96 changed a bin by at most 1.66 × 10⁻¹⁴. The summed SM value was 4.96612902. Constants and form-factor assumptions are shared.

| Γ in GeV | MAP mass, strength, SM scale | Peak bin in GeV² | Truth peak | Folded peak | Truth at m = 2, s = u = 1 |
|---|---|---|---:|---:|---:|
| 0.1 | 2.105029581, 9.102295266, 1.000013612 | 4.34815–4.57700 | 44.64460028 | 7.51627411 | 6.06261853 |
| 0.5 | 2.226000629, 11.069257286, 0.999949542 | 4.80585–5.03470 | 12.77175143 | 7.55408472 | 2.18503603 |

The mass is in GeV and strength in units of 10⁻⁶. The SM scale equals one plus 0.05 times the archived decorrelated shift. The public check uses rounded modes. Exact modes and the 18 × 101 response were used for the folded checks. Both peaks exceed five. This alone establishes neither a bias in fitted yields nor a change in Belle II's conclusions.

### Synthetic variance and support

With fixed nonnegative marks and independent Poisson contributions, the empirical second moment is the sum of squared marks. For n positive-count entries summing to Z its bounds are Z²/n and Z² by Cauchy and nonnegative cross terms. Empty cells contribute zero. A continuous redistribution from equal marks to a single mark realizes every intermediate value. A row budget fixes only the unweighted sum. Transferring Δ between feasible cells changes the weighted variance by Δ times the difference in squared weights. If all weights coincide or no transfer is feasible, the argument gives no ambiguity.

worlds.py regenerated counts and both allocations from the archive inputs. The second implementation checked marks, common counts, yields and budgets, then filled 99.9% capacities in opposite orders with a scalar loop. The [supplement](../studies/01-belle-ii/supplementary/preprint.md) specifies the synthetic budget choices. The four sums in squared yield units were 5.79513076 and 2335.46766928 at 0.1 GeV, 7.14702219 and 207.81806902 at 0.5 GeV. These are feasible examples without probabilities attached. Shared events require cross-products, and conditioning on fixed totals can change the variance. Aggregate yields alone cannot recover those terms.

support.py reproduced 25 populated interior cells in the inclusive 18–20 GeV² interval and 4.76328 selected equivalents from the Wald binomial inversion. This tests a common-sample interpretation. The 12 approximate limit outputs matched their archive logs, including a known optimizer warning at mass 2.1 and width 0.5 GeV. Agreement does not validate that fit. Its limit remains excluded.

### Posterior and scan

scores.py projects the template score using the diagonal relative errors D. For multiplier vector b, an extra zero-centred Gaussian precision adds τb to the gradient. Minimizing the squared norm after scaling by D gives the expression in Appendix A. A central difference of the Poisson plus auxiliary objective along D²b at step 10⁻⁵ gave 0.250036384 and 0.249968734, agreeing with the analytic scores. The unscaled projections are 0.250611 and 0.249079. This local diagnostic does not identify a unique production prior. Re-evaluating all 8 × 50,000 retained draws per width in sources/01draws.npz and 05draws.npz gave peak fractions above five of 0.9992425 and 0.992725. These are archived sample fractions. Chain generation and convergence were not independently established.

For each stored grid in [Belle data](../studies/01-belle-ii/data/), compare each trial maximum over 50 masses with the corresponding observed maximum. Average the 3,500 crossing indicators multiplied by the stored nominal-to-mixture ratios. The simulation error uses the population standard deviation divided by √3500 as in the figure code. Tail effective sample size is the squared sum of these products divided by their sum of squares.

| Γ | Cap | Observed maximum | Tail estimate | Simulation error | Tail effective size |
|---|---:|---:|---:|---:|---:|
| 0.1 | 20 | 13.141197 | 0.00096552 | 0.00012829 | 55.7 |
| 0.1 | 1000 | 13.141197 | 0.00221752 | 0.00021785 | 100.6 |
| 0.5 | 20 | 13.164639 | 0.00072403 | 0.00012284 | 34.4 |
| 0.5 | 1000 | 13.164639 | 0.00240556 | 0.00039773 | 36.2 |

The caps share trials. Small effective sizes limit precision. The screened direct check in direct.npz gave 37/30,000 with an exact 95% interval of about 0.00087–0.00170. Screening can miss crossings. Stored diagnostic arrays gave fixed-mass rejection rates of 4.90%, 5.33% and 5.11% for the three baseline cases. The repaired grids, likelihood optimization, generator and production bounds were not independently regenerated. These conditional tails cannot replace an experimental significance.

Figures 1–3 come from plots.py using diagnostics.npz, influence.csv and scan arrays. The influence estimates were replotted from retained products. All 16 Phase I and 10 Phase II regenerated PDF and PNG files matched by SHA-256. The seven Belle arXiv references were checked against original records. The weighted-Poisson, look-elsewhere and Bayesian pyhf references support distinct steps. The MAP archive now has a direct DOI. No additional general likelihood references were needed.

## Rare kaon decays

[kaon.py, coherence.py, anchors.py, theory.py and power.py](../studies/02-rare-kaon-decays/src/) reproduced the stored tables and full trial matrix. The charged fit is 9.58029 with neutral branches 3.26946 and 9.67061 in units of 10⁻¹¹. With equal prior weights the cut at 111 gives empirical error 2.07725% and integrated risk 2.08688%. This selects between two assumed truths. For the distinct union test at y = 5.9, the smaller branch deviance exceeds 3.84146 in 22.616% and 70.640% of 25,000 trials each for charged exposure 1 and 4 with neutral exposure fixed. Each of five truths at both exposures was checked. Reused charged samples correlate scenarios.

The [Phase II design](../phase-ii/K/Report.md) instead optimizes a randomized two-count test at the prespecified target with a 5% size constraint. The replay regenerated [nominal](../phase-ii/K/final.csv) and [robust](../phase-ii/K/robust.csv) bounds via design.py, refine.py and robust.py. Values below are percentages rounded outwards to three decimals. Robust control covers six specified scenarios only.

| Charged × | Neutral × | Nominal | Robust |
|---:|---:|---:|---:|
| 1 | 0.5 | 27.510–27.513 | No stored scenario |
| 1 | 1 | 44.993–44.998 | 29.634–29.650 |
| 4 | 1 | 82.069–82.080 | 64.543–64.577 |
| 1 | 4 | 67.738–67.755 | 48.041–48.091 |
| 4 | 4 | 99.422–99.424 | 94.972–94.986 |

These are prospective calculations. The replay verifies implementation agreement. No independent proof of global optimization or experimental coverage is claimed.

## Molecular EDMs

In U = 10⁻³⁰ e cm, [edm.py](../studies/03-molecular-edm/src/edm.py) and the separate matrix check give −9.95970 ± 8.21069 for one common scalar. With separate proton and neutron terms the two rows admit a null direction changing the electron EDM. For the nominal three-row matrix, the electron estimator weights are −1.7065903, 0.3362820 and 2.3703083. Independent errors give σ² = 3.81438² + (2.37031 σBaF)² in these units. Equating the standard deviation to 8.21069 gives 3.0674914 U. The BaF precision is hypothetical.

[skin.py and radialcheck.py](../studies/03-molecular-edm/src/) reproduce the finite-nucleus scenario. Fractional changes of −0.679%, −1.131% and −0.416% give crossover 3.08760238 U at both 0.01 and 0.005 fm sampling. The alternative normalization gives 3.09431825 U. The rank-loss radii of 1.558154% nominal and 1.268464% at the stressed ratios were checked by constructing rank-two matrices with two independent scalar columns. These are conditional sensitivity thresholds. Neither a nuclear error distribution nor many-body accuracy follows from the matrix check. Phase II matrix, design and nuclear tables also passed replay.
