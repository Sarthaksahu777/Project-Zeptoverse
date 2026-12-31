# Numerical audit · molecular EDMs

The linked output records are inside the [reviewer ZIP](../../../review-packages/03-edm-review.zip). For a local check run `python tools/audit_edm.py` from the repository root. See the [setup instructions](../../../project-docs/reproduction.md).

The original five Phase I scripts and two follow-up calculations were rerun with pinned packages. [audit_edm.py](../../../tools/audit_edm.py) evaluates the principal quantities separately using the same physical inputs. See its [numerical output](../../../review-packages/03-edm-review.zip) and the [original-code replay](../../../review-packages/03-edm-review.zip). These checks do not constitute external scientific review.

## Table 1 and Figure 1

Use U = 10⁻³⁰ e cm and scalar couplings in units of 10⁻⁹. The response row is (1, rp, rn(1+δ)), with p = Z/A and n = 1−p. Table 1 uses [HfF⁺](https://arxiv.org/abs/2212.11841), [ThO](https://doi.org/10.1038/s41586-018-0599-8) and [BaF](https://arxiv.org/abs/2601.21781). [Dekens et al., Appendix B](https://arxiv.org/pdf/2510.14933#page=8) gives the B8 response magnitudes. Multiplying by the scalar unit explains the numerical coefficients 9.17, 15.10 and 4.46 in U. The paper uses heavy nuclei only. See the rows in [edm.py](../src/edm.py).

| System | Z/A | Equivalent dipole in U | Response interval |
|---|---|---|---|
| HfF⁺ | 72/180 | −1.3 ± √4.36 | 8.65–9.69 |
| ThO | 90/232 | 4.3 ± √16.37 | 14.20–16.00 |
| BaF | 56/138 | 200000 ± 300000 | 4.28–4.64 |

For equal scalar couplings and δ = 0, solving the two equations and propagating diagonal measurement covariance gives d = −9.95969646 ± 8.21069351, common scalar 0.94435076 ± 0.76779443, correlation −0.97412976. There are no residual degrees of freedom. The folded 90% Gaussian magnitude is 20.48700879 U. In the stated one-loop example this becomes 197.906 TeV for unit coupling and maximal phase, or 16.906 TeV for g = √α. These are assumption-dependent conversions.

With separate scalars, (1, −2.23811966, 1.31032768) in (d, cp, cn) coordinates annihilates the Hf and Th rows. This is the manuscript null vector after a basis change. Arbitrary displacement leaves both predictions unchanged. The three-system electron weights are (−1.70659031, 0.33628199, 2.37030832). Their dot product with the electron column is one and with either scalar column is zero.

| BaF SD in U | Conditional electron SD in U |
|---:|---:|
| 0 | 3.81438 |
| 1 | 4.49086 |
| 3.06749142 | 8.21069 |
| 5 | 12.45024 |
| 300000 | 711092.50 |

The crossover equates the restricted two-system SD to the independent-scalar three-system SD. It is a standard deviation comparison across two different models.

## Figure 2 and Table 2

If q = (1 × rp) multiplied componentwise by rn, the determinant is the sum of qᵢ(1+δᵢ). An independent box can change the sum by at most ε times the sum of absolute qᵢ. Opposing signs attain that bound. The separate code evaluates signed determinant slopes, checks both nuisance columns remain independent at the witness and enumerates response corners. The original linear program and the determinant calculation agree. With nominal r the radius is 1.558154%. At (8.65,16.00,4.64) it is 1.268464%, with signs (+,−,−). A common nonzero rescaling cannot rotate the neutron column.

| Maximum independent shift | Worst SD for BaF 1 U | Worst SD for BaF 5 U |
|---:|---:|---:|
| 0 | 5.84157 | 15.34609 |
| 0.2% | 6.89329 | 16.97629 |
| 0.5% | 9.56424 | 21.08355 |
| 1% | 27.79201 | 49.13299 |

For each row the allowed responses lie in a four-corner hull. Below singularity the determinant has fixed sign, so inverse weights are determinant-weighted convex combinations. The 64 corner calculations suffice for each bound. These conditional standard deviations assume the true response is used at each point. If nominal weights are fixed instead, bias can grow without bound for an unrestricted neutron coupling.

## Nuclear model

[skin.py](../src/skin.py) uses Fermi densities, diffuseness 0.52 fm, E = m, and the transferred slope 1.01 and intercept −0.04 fm. The [source](https://arxiv.org/abs/nucl-ex/0211023) quotes a trend with uncertainty. It does not measure the three molecular nuclear profiles. The 0.01 and 0.005 fm runs agree to the reported digits. A separate trapezoidal potential integration on a 0.001 fm grid and RK45 solver gave fractional shifts −0.00679019, −0.01131040 and −0.00415913 and crossover 3.087602379 U. The original result is 3.087602378 U. [radialcheck.py](../src/radialcheck.py) tests the uniform-sphere expansion. The follow-up Gaussian-mixture calculation reports 3.0816–3.0864 U. Agreement checks this family of models only.

## Phase II · nucleon dipoles, bias and allocation

[response.py](../../../phase-ii/D/response.py) constructs the [matrix](../../../phase-ii/D/matrix.csv). Dp and Dn are nucleon dipoles in 10⁻²³ e cm. They are distinct from scalar cp and cn. The coherent B7 scaling gives columns proportional to the scalar columns, with factors −0.685474 and 0.469536. Their inclusion changes the interpretation of the fitted scalar combinations while preserving the electron contrast.

Replacing just the Ba row by the matched example gives Δd = 0.136860 Dp + 0.0151734 Dn for the nominal estimator. The separate rank check shows that either new column with the two scalar columns spans all three observations. Unrestricted dipoles can therefore mimic any electron shift in this example. The neutron benchmark in [scale.txt](../../../review-packages/03-edm-review.zip) instead produces leakage of only 0.00002731 U. This is a scale illustration and does not combine experimental confidence limits.

With unrestricted Ba-only residual, a fourth YbF row allows a nominal contrast (21.73169, −2.11157, 0, −18.62012). Even perfect YbF leaves a 46.17435 U floor from Hf and Th. Some response choices within the boxes can also make that contrast fail. For a bounded residual |ΔBa| ≤ L the worst mean squared error for an unbiased-on-model linear contrast w is wᵀVw + L²wBa². Both bias signs attain the endpoint. This is a risk criterion, with no prior probability on ΔBa.

[design.csv](../../../phase-ii/D/design.csv) contains 81 combinations of Yb error, common correlation and L. The independent implementation checked the constraints and risk for every row, and reoptimized the contrast for L below 10⁵. At BaF and YbF each 1 U, L = 0, the RMSE is 2.87510, 2.64783 and 2.09237 U for correlations −0.25, 0 and 0.5. These are illustrative equicorrelation settings.

A separate time optimization minimizes the electron variance under the inverse information matrix with the squared Ba bound added to the Ba variance for this objective. Let k be the Yb full-time SD in U while Ba has full-time SD 1 U. Independent errors and a one-unit time budget give the following results.

| k | L in U | Fraction to BaF | RMSE in U |
|---:|---:|---:|---:|
| 1 | 0 | 0.68971 | 3.47529 |
| 1 | 5 | 0.53391 | 11.47352 |
| 10 | 0 | 1.00000 | 4.49086 |

These projections assume inverse-time variance, stable response coefficients and no additional systematic floors for the prospective measurements. They do not establish comparative experimental feasibility.
