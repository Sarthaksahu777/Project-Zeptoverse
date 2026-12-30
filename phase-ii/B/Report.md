# What must a reweightable likelihood preserve?

Phase II · Belle II · Methodological addendum · 30 December 2026

**Finding.** Exact marginal variance queries over a continuous Breit–Wigner mass family can require every within-row covariance coordinate, even at one fixed nonzero width. This result applies to unrestricted covariance models on the occupied bins. With independent Poisson cells the requirement drops to one second moment per occupied cell. Sparse mass anchors do not generally recover either model.

## What remains established

Phase I audited the [external reinterpretation](https://arxiv.org/abs/2602.09666) of the [measurement](https://arxiv.org/abs/2311.14647) using the [released likelihood](https://docs.belle2.org/pub_data/publications/4277/), [fit code](https://doi.org/10.5281/zenodo.20528556) and [posterior archive](https://doi.org/10.5281/zenodo.20509926). The fitted truth maxima 44.6446 and 12.7718 exceed five. The extra score precision near 0.25 supports a historical prior explanation but cannot uniquely recover production settings. For the repaired narrow grid the tail rose from 0.000966 at strength cap 20 to 0.002218 at 1,000. The separate screened sample gave 37 crossings in 30,000 trials. We verified those distributed summaries again. The original failed pilot, repaired optimizers, width-specific windows and cap dependence are retained in Phase I. No new significance is assigned.

The [model-agnostic likelihood method](https://arxiv.org/abs/2402.08417) supplies a way to reweight means. [Weighted Poisson statistics](https://arxiv.org/abs/1309.1287), [finite-MC likelihoods](https://arxiv.org/abs/1712.01293), [finite derivative fluctuations](https://arxiv.org/abs/2401.10542) and [correlated resampling](https://cds.cern.ch/record/2759945/files/ATL-PHYS-PUB-2021-011.pdf) address different aspects of simulation error. The [axion comparison](https://arxiv.org/abs/2606.20525) tests reinterpretation strategies. The present question is what the family of future uncertainty queries can recover from a release.

## Query criterion

For a vector of random cell totals Z with covariance C, the variance at weight w equals tr(C wwᵀ). If the release contains linear measurements tr(C R_j), all requested variances are determined precisely when every wwᵀ belongs to the span of the symmetric R_j, provided admissible covariances contain an open set. Sufficiency follows by linearity. For necessity subtract the orthogonal projection of a missed query onto the release span. This residual D has zero released inner products and nonzero inner product with the missed query. Around any interior C₀, C₀ ± εD are admissible for small enough ε and disagree. With known affine restrictions, project onto the direction space of that affine hull first and require relative interior. The minimum number of additional scalar linear summaries equals the dimension gained by adjoining the queries. This is elementary linear estimability. It does not lower-bound arbitrary nonlinear encodings.

For all cross-template covariances replace wwᵀ with (wvᵀ+vwᵀ)/2. If weights span d dimensions, their unrestricted pair queries span d(d+1)/2 dimensions. Marginal queries alone can have smaller span. The following property shows why even that saving can disappear.

## Fixed-width mass family

Let 0 = b₀ < b₁ < … < b_N be truth edges, S_i > 0 fixed reference integrals and g > 0. On any open interval of positive masses define

    L_j(m) = arctan((b_j − m²)/(gm))
    D(m) = π/2 − L₀(m)
    f_i(m) = (L_i − L_{i−1})/(D S_i).

A matched cell has weight s + u f_i. An unmatched cell has weight one. Fix s, allow u on an interval, and restrict to occupied cells. The symmetric matrices wwᵀ span the complete symmetric space on this support.

**Proof.** Each L_j with j positive is a logarithmic difference divided by 2i. Its two log arguments can be taken as gm ± i(b_j−m²). At a nonzero root of one of them, no other edge has a root. Equal signs would force equal b. Opposite signs imply 2m² = b_j + b_k and hence real m, incompatible with gm = ±i(b_j−m²). The same argument excludes b₀. A small loop reached by analytic continuation therefore changes exactly one positive-edge L_j by a nonzero integer multiple of π, counting multiplicity. It leaves D unchanged. One may clear denominators before continuing.

Suppose wᵀCw vanishes identically. The coefficient of u² is a homogeneous quadratic in the matched f_i. At any regular positive base mass, independent repetitions of the loops translate (L₁,…,L_N) by a full product lattice. An identity on a real interval continues as a zero analytic germ, so after clearing D the polynomial vanishes on the translated lattice. Successively fixing all but one integer shows it is identically zero. The difference map from positive-edge L to f at that base point has invertible triangular linear part. Any selected matched subset still has full row rank. Thus the matched block of C vanishes. With an unmatched coordinate the u coefficient then kills its cross block by the same linear argument and the constant term kills the last diagonal. The orthogonal complement is zero. This proves the claim. For diagonal C alone the independent queries span all diagonals by projection.

The argument concerns exact functions, not numerical rank. It does not assume that the experiment allows arbitrary within-row covariance, and it cannot recover a hidden covariance from means. A known total variance gives one constraint. Knowing the covariance of several rows with one another is a separate requirement. For same-weight bilinear queries between two rows only the symmetric part of a common-coordinate cross block contributes. Queries at different weights can require its antisymmetric part as well.

## Numerical audit

[extract.py](extract.py) reads the original model and reference integral code. [inputs.npz](inputs.npz) retains only the positive support mask, edges, derived reference integrals and regression examples. [span.py](span.py) uses a two-argument arctangent difference and checks it against the original at 0.1, 2.1, 4.5 and 4.78 GeV for both widths. It builds the 50 Phase I masses per width including 2.11 and 2.22 GeV. At s = 1 each line contributes constant, linear and quadratic variance coefficients. Vectorize the upper triangle, normalize rows and count singular values above a relative threshold. Doubling off-diagonal coordinates would change numerical conditioning, so the reported convention uses undoubled entries.

| Separate-row requirement | Coordinates summed over 18 rows |
|---|---:|
| Continuous family, diagonal | 1,154 |
| Continuous family, arbitrary symmetric blocks | 41,593 |
| Two finite grids, marginal coefficients, threshold 10⁻⁶ | 2,585 |
| Same, 10⁻¹⁰ | 2,761 |
| Same, 10⁻¹³ | 2,832 |

These are dimensions for a chosen class of unknown blocks before other constraints. They are neither counts of independent events nor the size of a minimal collaboration workspace.

![Anchor ambiguity and query dimensions](query.png)

**Constructive check.** In row 12, zero-based, select every fifth mass in the narrow grid starting at index zero. Stack the ones vector, those ten f vectors and their squares. Project a missed squared template onto the numerical null space and normalize by its largest absolute coordinate. Check the two nonnegative synthetic diagonals 1 ± d. The total, linear and quadratic terms at all ten anchors agree to numerical accuracy. At 1.9 GeV the quadratic terms relative to the uniform diagonal are 1.69713 and 0.30287. The search selects a large discrepancy and gives no probability for this pattern. These illustrative diagonals have no experimental units. For strictly positive diagonals shrink d slightly. The [witness](witness.npz) and [curve](anchor.csv) permit direct checking.

## Release implication and stopping point

For independent marked Poisson events, release sums of squared original weights per occupied cell alongside the sums, or an equivalent query interface. For event clusters with vector contributions b, the empirical Poisson covariance needs the sum of bbᵀ over independent clusters. For fixed independent sample size n the estimated covariance of the total instead uses n/(n−1) times the centered outer-product sum. A separately normalized map uses the ratio derivative proportional to w−q1 and may have fewer directions. Known shared systematic components, template variations, nuisance cross moments and double counting need their own treatment. Second moments determine variance under a declared process. They do not determine a full likelihood or rare-event tails.

The problem-specific analytic span argument and occupied-row witness justify a methodological supplement to the existing manuscript. The proof would need revision for different normalizations, response families or exact conservation relations. Without the event process and production scan protocol there is no basis to recalibrate an experimental significance. [Rank table](ranks.csv) · [Phase I source record](https://github.com/Sarthaksahu777/Project-Zeptoverse/tree/01f77fbdbfac6633b34426012bde9c99127228ec/studies/01-belle-ii).

