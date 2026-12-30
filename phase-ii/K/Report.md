# How much power can two rare-kaon counts buy?

Phase II · Rare kaons · Research report · 30 December 2026

**Result.** At a particular interior rate, a level-5% test tailored to that rate can reject the entire real universal curve with about 45% power in an idealized two-count experiment. Requiring simultaneous control under six specified input scenarios reduces this to about 29.6%. The bounds below apply to all randomized tests of those counts. They are design calculations. They give no new experimental exclusion.

## What changed

Phase I profiled 21 charged categories and obtained x = 9.58029 in branching units of 10⁻¹¹. The two real universal roots imply y = 3.26946 and 9.67061 in the same neutral units. Classifying two assumed solutions at proposed exposure incurred roughly 2.1% average error. Rejecting their union at y = 5.9 with the Phase I deviance rule succeeded in 22.616% of repetitions. The 2026 [NA62 proceedings](https://arxiv.org/abs/2611.16530) retain the 2016–24 central value 9.6 and uncertainties +1.9/−1.8. The [later program overview](https://arxiv.org/abs/2612.07213) includes projections. We found no justification to add forecast counts to the measurement. The [KOTO II update](https://arxiv.org/abs/2611.08514) retains a design near 35 signal and 40 background events. The [2021 search](https://arxiv.org/abs/2411.11237) observed zero with single-event sensitivity 93.3 in these units. Its conditional likelihood factor is proportional to exp(−y/93.3). This weak constraint is separate from the prospective experiment.

## Which amplitude information is missing?

Use the Phase I normalization k = 8.09/|c+z|² and H = 2.58/(Im z)² with c ≈ −0.392759 and z ≈ −0.823114 + 0.346969i. The exact constants are in design.py. Assume massless distinguishable flavour channels, a common vector form factor, negligible absorptive phases and indirect CP, and the usual isospin relation. In a fixed convention the neutral conjugate coefficient is A†, since the neutrino and antineutrino indices interchange. Write the arbitrary complex 3×3 coefficient A = R + iI with Hermitian R and I. Use the real inner product tr(UV)/3. Then

    x/k = ||R||² + ||I||²,    y/H = ||I||²,    J = tr(RI)/3.

The trace of the commutator vanishes. An ideal tagged time spectrum adds J through the sine term in Phase I. An untagged short-lived rate only returns the other diagonal. With u = x/k − y/H and v = y/H the exact region is u,v ≥ 0 and J² ≤ uv. For u positive take R = √u E and I = J E/√u + √(v−J²/u) F for any orthonormal Hermitian E,F. At u zero use R = 0. This proves sufficiency and includes the boundary. For diagonal universal complex A the boundary is mandatory, while a saturated boundary permits many other matrices. At fixed x all y from zero through Hx/k are attainable already with one complex amplitude. The illustrative ceiling 40.57 at the charged best fit uses the adopted normalizations. It is not a replacement for the physical Grossman–Nir bound.

The generic full Gram fibre is the set of ordered orthonormal pairs in nine real dimensions after whitening, dimension 15 (18 real coordinates less three constraints). Two rates alone leave dimension 16 in the interior. These dimensions precede flavour convention quotients. Extra flavour-blind measurements with the same kernels cannot remove that freedom. For example at x = 9.58029, y = 5.9, take 1.27198 times the identity plus a real antisymmetric 12 block with entries ±0.64262. This gives J = 0 without a complex weak phase in the total coefficient. A diagonal complex matrix can give exactly the same three summaries. The [algebra checks](../ZV/crosscheck.py) construct both types and intermediate coherences. One independent J measurement can exclude a universal complex solution at an interior point. Even a perfect measurement cannot prove universality. A rate plus phase-sensitive information relative to a known reference could resolve signs in a restricted one-amplitude model. It does not label arbitrary invisible flavours.

For pseudoscalar-to-pseudoscalar vector transitions, left and right quark coefficients enter via their sum. Adding a matrix to one and subtracting it from the other is invisible. An axial-sensitive channel could constrain a difference given a common matching relation. Charged-lepton scalar and pseudoscalar analyses such as [D’Ambrosio et al.](https://doi.org/10.1016/j.physletb.2026.140693) concern different final states. Their constraints transfer only with explicit flavour and operator matching. Orthogonal invisible helicities add incoherently. Interfering terms require the full bilinear kernels. Differential bins add independent directions only if the accepted shapes differ. [Generic neutrino EFT](https://arxiv.org/abs/1912.10433) and [spectrum analysis](https://doi.org/10.1140/epjc/s10052-024-13027-7) motivate that distinction. Majorana exchange, new thresholds or ΔI = 3/2 operators require revisiting the conjugation or isospin assumptions. [Neutrino scattering](https://arxiv.org/abs/2608.29178) could add initial-flavour sensitivity with a different operator map.

## A prospective experiment with a calculable optimum

Sum the [published charged inputs](counts.csv) once. They give 84 observed candidates, S = 42.827 reference signal and B = 30.432 background from [Table 4](https://arxiv.org/pdf/2412.12015v2#page=19) and [Table 3](https://arxiv.org/pdf/2607.16413v2#page=13). Use only S,B for future exposures. The independent Poisson means are

    m = e [B + b + a S x/8.4],    n = f [40 + d + h y/0.085].

e and f multiply charged and neutral exposure. Set (a,b,h,d) = (1,0,1,0) nominally. The real composite null is x(t) = k|c+zt|², y(t) = 2.58 t² for every real t. The target distribution Q fixes x at the Phase I fit and y at 5.9. This choice is deliberate. Inspecting the data before choosing a target would require fresh calibration.

The joint law above collapses category information, fixes nuisance inputs within each scenario and assumes linear scaling. A more complete experiment would use a Poisson factor for each accepted category, with the integral of the differential rate against its response plus background, multiplied by joint calibration constraints. The shared flux, acceptance functions for other operators, category migration, correlations and final background control samples are missing. A simultaneous size constraint over a finite set avoids assigning an invented prior to them.

The six cases are nominal, common efficiencies a = h = 1.03 or 0.97, neutral h = 1 + 0.4/35.3 and d = 2.7, charged a = 0.95 and b = −3, and theory normalizations multiplying x by 8.65/8.09 and y by 3.05/2.58. The latter uses [Blanke et al.](https://doi.org/10.1140/epjc/s10052-026-16418-0) as a normalization stress only. The common and charged shifts are hypothetical. The neutral shifts use scales from the [proposal, Table 8](https://arxiv.org/pdf/2501.14827#page=51). These are separate cases. Unlisted combinations and interpolations have no guarantee. The target remains nominal throughout.

## Upper and lower bounds

For any test 0 ≤ φ ≤ 1 with E_P φ ≤ α = 0.05 for every null law, choose any nonnegative λ on finitely many null points. By adding and subtracting their weighted mass,

    E_Q φ ≤ α Σ λ + Σ_cells [Q − Σ λ P]₊
          = α Σ λ + 1 − Σ_cells min(Q, Σ λ P).

Truncating only the overlap sum increases this upper bound. This is the nuisance-mixture approach of [Elliott, Müller and Watson](https://www.princeton.edu/~mwatson/papers/Elliott_Mueller_Watson_NuisanceParameter_2014.pdf). We optimize two locations and weights with a smoothed positive part and analytic gradients. The bound uses the unsmoothed overlap. A local optimum remains valid. The lower bound takes a fractional likelihood-ratio rule on a rectangle bounded by target marginal quantiles 10⁻¹⁰ and 1−10⁻¹⁰, zero elsewhere. A linear program shrinks rejection probabilities in blocks of six counts per axis (five for six-scenario tests). We add violated peaks, re-evaluate the entire grid and scale conservatively. These operations affect tightness only.

**Continuous control.** For a count law p(t), E(score²) = Σ μ′²/μ. Differentiating p twice and applying the triangle inequality gives Σ|p″| ≤ 2 Σ μ′²/μ + Σ |μ″|/√μ. The signed second derivative sums to zero, so a [0,1] test costs at most half this bound. Each mean has form a(t−b)²+c with a,c positive. Its contribution is bounded by 4a+a/√c. The scripts use the background alone to lower-bound c. Linear interpolation thus needs padding of at most the summed bound times grid spacing squared divided by eight. Spacing is 0.0005 nominal and 0.001 for six cases on [−3,3]. Beyond either end, the probability of falling below the neutral count ceiling decreases from a value below 0.05. The bounds cover the continuous real line under the stated model, up to floating-point evaluation. They are not interval-arithmetic certificates.

| e / f | Nominal power bracket | Six-case power bracket |
|---|---|---|
| 1 / 0.5 | 0.27510–0.27513 | Untested |
| 1 / 1 | 0.44993–0.44998 | 0.29634–0.29650 |
| 4 / 1 | 0.82069–0.82080 | 0.64543–0.64577 |
| 1 / 4 | 0.67738–0.67755 | 0.48041–0.48091 |
| 4 / 4 | 0.99422–0.99424 | 0.94972–0.94986 |

![Achievable power and off-target curves](power.png)

Left bars show feasible power. Right curves vary the true neutral rate at fixed x without redesigning the test. The dotted line is 5%. A targeted rule can miss alternatives outside its chosen region.

![Count rule and size curves](rules.png)

Darker cells give higher rejection probability and the cross marks target means. The right panel shows three of six controlled size curves. The other curves are in robust1_1.npz.

The nominal unit-exposure test reaches a false rejection probability of 12.57% on the charged-down grid and 10.27% on the anchor shift. The nominal 4 / 4 test reaches 25.59% on the charged-down grid. Improving both experiments without modelling their calibration can make a wrong exclusion more likely. Quadrupling charged exposure beats quadrupling neutral exposure in both comparisons at this target. This comparison assumes no cost equivalence. The gain over the Phase I rule mixes loss function, calibration and data reduction and cannot be attributed to any single change.

## Evidence and verdict

[design.py](design.py) gives the first dual search and globally scaled pilot. [refine.py](refine.py) produces [final bounds](final.csv), [stress results](sensitivity.csv) and the test and curve files. [robust.py](robust.py) gives [six-case bounds](robust.csv). In filenames the first and second numbers give e and f. The unprefixed NPZ supplies count axes and nominal dual support. The test and robust NPZ files contain final rejection matrices and size curves. The robust dual vector gives the two locations then their weights for charged-down and common-down. [Independent verification](../ZV/validate.py) integrates by recurrence and checks a separate upper bound. No random trials are needed.

[Grossman and Nir](https://arxiv.org/abs/hep-ph/9701313) already explain flavour-changing CP-conserving contributions. The Gram construction generalizes the Phase I examples. The strongest addition is a numerical bracket on the best attainable power under a continuous real null with explicit calibration stresses. The next decisive inputs are detector-level likelihoods and the actual theory and calibration covariance. A separate methods paper on targeted design is justified after review. Keep the general-amplitude limits alongside the physics interpretation.

