# Numerical audit · rare kaons

The linked output records are inside the [reviewer ZIP](../../../review-packages/02-kaons-review.zip). For a local check run `python tools/audit_kaons.py` from the repository root. See the [setup instructions](../../../project-docs/reproduction.md).

The original code was rerun with the pinned packages. [audit_kaons.py](../../../tools/audit_kaons.py) uses a separate implementation with shared inputs. Its [output](../../../review-packages/02-kaons-review.zip) and the [replay record](../../../review-packages/02-kaons-review.zip) have different purposes. Agreement within this audit does not establish independent scientific replication.

## Table 1 and the two roots

[Input categories](../../../phase-ii/K/counts.csv) were transcribed from [NA62 Table 4](https://arxiv.org/pdf/2412.12015v2#page=19) and [Table 3](https://arxiv.org/pdf/2607.16413v2#page=13). The 15 and 6 rows contain 51 and 33 candidates. They sum to reference signal 42.827 at x = 8.4 and background 30.432. No combined measurement is added. The earlier archive replay checked both source PDFs. The study replay verifies the matrix digest in src/kaon.py.

At fixed charged rate x, direct scalar minimization over each positive category mean reproduces the asymmetric penalized Poisson profile. The original positive quadratic solution follows by setting 1 − n/μ + (μ − M)/V = 0. The fitted mean lies between M and n, which fixes the side of the background penalty.

| Period | Minimum | Endpoints at ΔD = 1 |
|---|---:|---|
| 2016–22 | 13.00699 | 10.05720–16.23011 |
| 2023–24 | 7.17294 | 5.08451–9.49458 |
| Combined | 9.58029 | 7.79549–11.49395 |

The original explicit 42-shift fit differs from analytic profiling by at most 1.21 × 10⁻¹² at the three checked points. Symmetric and fixed errors move the minimum to 9.73762 and 9.93008. This is a model sensitivity check.

Using Appendix A inputs rather than rounded printed constants, the polynomial k|c+zt|² − x has roots 1.12571456 and −1.93605186. The resulting y = 2.58t² gives 3.26946 and 9.67061. The zero-count likelihood ratio is 0.93369. The full design signal expectations are 38.46 and 113.77. Changing the two normalization anchors to 8.65 and 3.05 gives y = 3.52264 and 10.83768 in [anchors.log](../validation/anchors.log).

## Table 2 and Figure 1

[kaon.py](../src/kaon.py) samples the charged profile, seven independent theory inputs and two lognormal rate factors with 400,000 paired draws, seed 1729. The separate calculation uses Newton iteration for the profiled means, completes the square for t, and integrates conditional Poisson CDFs via the incomplete gamma function. It shares the random stream. The empirical estimator minimizes half the sum of the upper low-truth tail and lower high-truth tail. The count at the cut selects the lower branch.

| Neutral exposure | Cut | Mean integrated error |
|---:|---:|---:|
| 10% | 11 | 15.29909% |
| 25% | 28 | 7.44297% |
| 50% | 56 | 3.86887% |
| 100% | 111 | 2.08688% |

At 111 the empirical error is 2.07725%. The conditional tails average to 2.02649% and 2.14727%. Choosing and evaluating a cut on related draws may induce selection optimism. The eight smaller repeated runs give mean 2.08848% with SD 0.01703 percentage points. See [forecast](../data/forecast.csv). Figure 1 uses the empirical CDF, charged interval and real-flavour envelope. The plotting code hardcodes the checked profile endpoints and cut.

## Table 3 and Figure 2

[power.py](../src/power.py) uses seed 9262, 500-row batches, fixed expectations, a constrained charged optimum and two 0.04-spaced branch searches. Both deviances must exceed 3.84146. The full replay regenerated the 250,000 × 4 array with maximum absolute difference zero. Separate counting checked finite entries, group sizes and every rejection count. Each denominator is 25,000. Stored columns are exposure, truth index, and the two deviances. No raw event samples are implied.

| Truth index | y | Charged ×1 | Charged ×4 |
|---|---:|---:|---:|
| 0 | 3.26946 | 950 (3.800%) | 1265 (5.060%) |
| 2 | 5.0 | 3716 (14.864%) | 11663 (46.652%) |
| 3 | 5.9 | 5654 (22.616%) | 17660 (70.640%) |
| 4 | 6.5 | 5866 (23.464%) | 17206 (68.824%) |
| 1 | 9.67061 | 1192 (4.768%) | 1287 (5.148%) |

At 5.9 the binomial standard errors are 0.265 and 0.288 percentage points. Charged draws are reused across neutral truths. Figure 2 combines expected-data profiles with these frequencies. A threshold crossing on an expected-data curve is insufficient to infer power.

## Phase II · alternative test

The follow-up runs design.py, refine.py and robust.py in order. For exposure factors e and f, nominal Poisson means are e(30.432 + 42.827 x/8.4) and f(40 + y/0.085). Each design targets the fitted x and y = 5.9 at 5% size. Bounds below are percentages rounded outwards to three decimals.

| Charged | Neutral | Nominal | Six scenarios |
|---:|---:|---:|---:|
| 1 | 0.5 | 27.510–27.513 | No stored result |
| 1 | 1 | 44.993–44.998 | 29.634–29.650 |
| 4 | 1 | 82.069–82.080 | 64.543–64.577 |
| 1 | 4 | 67.738–67.755 | 48.041–48.091 |
| 4 | 4 | 99.422–99.424 | 94.972–94.986 |

The lower endpoint integrates the saved randomized rejection rule at the nominal target. The upper endpoint bounds any size-controlled rule using a nonnegative mixture of null count laws. For mixture M and target Q, power is at most 1 − Σ min(Q,M) + 0.05 times the total mixture mass. Truncating the overlap only enlarges this bound. [Nominal checks](../../../review-packages/02-kaons-review.zip) use rounded amplitudes. [Robust checks](../../../review-packages/02-kaons-review.zip) use Poisson recurrence and a separate mixture bound. audit_kaons.py independently integrates all nine saved tests and all specified null grids. Maximum grid size plus each stored interpolation allowance was at most 0.05000001. The analytic curvature allowance, tail argument and floating-point limitations are set out in the [follow-up](../../../phase-ii/K/Report.md).

The nominal rule at (1,1) reaches 12.57% grid size under the charged-down stress in [sensitivity.csv](../../../phase-ii/K/sensitivity.csv). The robust comparison constrains size under several nulls while evaluating power at one nominal target. It does not maximize worst-case power over arbitrary alternatives.

## Two solutions beyond universality

At the combined x and y = 5.9, real multipliers (0.932678, 0.932678, −2.262894) and a universal complex multiplier −1.489176 − 1.265187i reproduce the same two rates to rounding. audit_kaons.py constructs both at full precision. Real flavour variation fills the interval by the mean and variance constraint on t. A common complex amplitude permits 0 ≤ y ≤ Hx/k ≈ 40.57 in this normalization. The [additional checks](../../../phase-ii/ZV/crosscheck.py) exhibit a real antisymmetric flavour-changing component. Even a neutral signal need not imply a weak phase in that general matrix model.
