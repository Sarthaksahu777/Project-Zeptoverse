# When does a nucleon EDM spoil an electron-dipole measurement?

Phase II · Molecular electric dipoles · Research report · 30 December 2026

**Result.** At leading coherent scaling, adding two nucleon EDMs to independent proton and neutron scalar couplings adds no new response direction. The electron estimate survives. A single nucleus-specific residual with an unrestricted coefficient can instead make the electron dipole unidentifiable in three systems. In the explicit barium example the residual has a small effect at a direct neutron EDM benchmark. Algebraic rank alone is a poor measure of practical risk.

## Starting point and scope

Use U = 10⁻³⁰ e cm, d = electron EDM/U, scalar couplings in 10⁻⁹ units and nucleon dipoles Dp,Dn in 10⁻²³ e cm. Systems are HfF⁺, ThO, BaF and YbF in that order. Heavy nuclei have (Z,A) = (72,180), (90,232), (56,138), (70,174). Phase I found d = −9.960 ± 8.211 from two measurements with equal scalar couplings. Allowing independent proton and neutron couplings freed d. Adding prospective BaF at 1 U gave SD 4.491 U, with crossover at 3.0675 U. The 1.26846% differential-neutron singularity threshold used fixed ratio intervals and only three columns. All are conditional results. The one-loop 197.9 TeV illustration presupposes unit coupling and maximal phase. Its associated length is no general measurement of short distances.

We retain equivalent-dipole conventions and the Phase I errors. [HfF⁺](https://arxiv.org/abs/2212.11841), [ThO](https://doi.org/10.1038/s41586-018-0599-8) and [YbF](https://doi.org/10.1038/nature10104) supply SDs √4.36, √16.37 and √347400 U. [BaF apparatus results](https://arxiv.org/abs/2601.21781) give 2(3) × 10⁻²⁵ e cm. The [matrix-isolation project](https://www.sciencedirect.com/science/article/pii/S0168900224008775) is a different experimental approach. Neither establishes the 1 U scenario experimentally.

## Coherent matching and its failure

Write p = Z/A, n = 1−p and r = (9.17,15.10,4.46,8.99) from [Dekens et al.](https://doi.org/10.1103/5rpp-f6h4), [preprint Appendix B](https://arxiv.org/pdf/2510.14933v3), and [Degenkolb et al.](https://arxiv.org/abs/2403.02052) for YbF. Products of vectors below are elementwise. At equal overlaps define

    X = [1, rp, rn],   y = X(d,cp,cn)ᵀ + G(Dp,Dn)ᵀ + noise.
    F = √2 (4πα)² m_e / [18π G_F m_N (ℏc)²] = 0.251991
    G = [rp, rn] diag(−9.74 F × 0.1 × (2.792847, −1.913043)).

Use GeV and fm, ℏc = 0.19732698 GeV fm. The 0.1 converts 10⁻²³ cm to 10⁻¹⁰ fm relative to 10⁻⁹ scalar units. Equation B7 is a potential-term scaling fit. Its two columns are exactly absorbed by cp → cp − 0.685474 Dp and cn → cn + 0.469536 Dn. This remains true for any number of molecules sharing the scaling. The four-row X has singular values 14.803, 0.761, 0.101 in these units. Their ratio changes under rescaling. The electron contrast is invariant to invertible nuisance basis changes.

**General criterion.** Whiten the electron column e and nuisance block C with the same inverse covariance square root. The profiled information is the squared length of the projection of e orthogonal to C. This follows by minimizing ||e−Cβ||². If H contains additional columns, project both H and e off C first. The loss is exactly the squared projection of the residual e onto the residual H span. Any common renormalization within C cancels. For a square nonsingular baseline with one electron parameter this quotient has dimension one. Any added column with nonzero residual destroys electron estimability when its amplitude is unrestricted. Consequently the infimum perturbation permitting this failure can be zero, even though the earlier fixed-column rank radius was positive. The limiting coefficient needed to mimic d diverges as the residual shrinks.

**Hybrid stress test.** Replace the Ba row alone using Eqs. 10–11 of Dekens et al. The proton coefficient sums −433 potential and +67 ultrasoft. The neutron coefficient is +387. The factor is 4.46 × 0.1/138. The row changes from (−1.24061, 1.24434) to (−1.18287, 1.25074). The latter gives one-at-a-time sensitivities of 0.845 and 0.800 nucleon units at 1 U, consistent with the paper’s rounding. Heavy-system coefficients remain scaling estimates. This deliberately mixed model is a sensitivity test. Neither the Hf and Th many-body amplitudes nor their correlations are known here.

The nominal electron contrast w = (−1.70659, 0.336282, 2.37031) cancels both scalar columns. The new omitted-variable shift is

    Δd = 0.136860 Dp + 0.0151734 Dn.

A unit electron signal can be mimicked by (cp,cn,Dp) = (7.24671,−1.31033,7.30675) or (cp,cn,Dn) = (2.23812,−32.2551,65.9050). The [direct solves](response.py) verify equality of all three predictions. These are unrestricted mathematical witnesses. Such large nucleon moments conflict with external constraints in common models. For example, at the [PSI 90% scale](https://arxiv.org/abs/2103.01898) of 1.8 × 10⁻²⁶ e cm the neutron term is 0.0000273 U. A confidence limit is not a hard support constraint. No joint confidence interval was inferred.

The small signed residual is uncertain. Varying only Ba over the quoted Hamiltonian spreads with independent endpoint signs gives proton leakage from −0.116 to +0.390 U per unit and neutron leakage 0.0121–0.0182. This exercise omits higher chiral orders. If each B7 row deviates independently by up to ε, the exact worst leakage for column j is ε Σ |wᵢGᵢⱼ| by aligning signs. At 20% this gives 1.716 and 1.764 U per unit. A perfectly common fractional error gives zero. The 20% box illustrates sensitivity to correlation and is not a coverage claim.

Hadronic matching imposes relationships. [The θ analysis](https://doi.org/10.1007/JHEP07(2025)232) and the later Dekens calculation motivate retaining both meson and nucleon contributions. The latter quotes (7.5 ± 27) × 10⁻²⁴ θ e cm for BaF after cancellation. At θ = 10⁻¹⁰ this is (0.00075 ± 0.0027) U. Using this total and independent copies of its constituents would double count. The heavy even-even nuclei suppress spin-dependent Schiff and magnetic quadrupole terms. Light nuclei, electronic-state dependence, tensor and pseudoscalar interactions, additional hadronic operators and spinful isotopes require their own response columns. We have not performed a global EFT fit.

## What does a fourth molecule buy?

In the hybrid model the added direction modulo scalar couplings is the Ba coordinate. A contrast unbiased for unrestricted residuals must have zero Ba weight. At nominal ratios the unique four-row solution is (21.7317, −2.11157, 0, −18.6201). It gives SD 10,975 U at the historical YbF precision and a floor of 46.17 U even with perfect YbF and independent errors. This exceeds the current restricted 8.21 U target. Extracting alternative ratios from [the EDM inverse problem, Eqs. 4.9–11](https://arxiv.org/pdf/2604.25516v3) gives 47.38 U. That paper’s two-source frequency ratios serve a different inference problem. At r = (8.982555,16,4.46,8.29) the Hf–Th–Yb subsystem is singular within the old boxes. An arbitrary Ba offset then allows an exact electron mimic across all four rows. If the mismatch instead spans several independent rows the result can worsen further.

**Bounded uncertainty.** Let the unmatched Ba shift have magnitude at most L U. For linear estimators unbiased on X with measurement covariance V, the maximum squared error in expectation is

    wᵀVw + L² w_B²,    Xᵀw = (1,0,0)ᵀ.

This follows from variance plus squared bias. The maximum is attained at an endpoint. With a feasible a and null vector h of Xᵀ, the optimum is a − h(hᵀUa)/(hᵀUh), U here denoting V + L² e_B e_Bᵀ. The calculation checks a whitened least-squares solution. This is minimax within the specified linear class. For simultaneous independent error bounds use the squared sum of absolute weighted errors, not a sum of squares. An ellipsoidal uncertainty set instead adds its shape matrix. See [Armstrong and Kolesár](https://arxiv.org/abs/1511.06028) for related bias-aware inference.

![Bounded BaF shift](precision.png)

Independent measurement errors and BaF at 1 U. Each line fixes the YbF SD. The horizontal reference is the Phase I restricted precision. The plotted lines connect evaluated scenarios. At YbF SD 1 U, the optimized error is 2.648 U for L = 0, 3.447 for L = 1 and 7.083 for L = 3. At zero L, equicorrelations −0.25 and +0.5 give 2.875 and 2.092 U. With three rows only, the target is reached at L ≈ 2.900 U for 1 U BaF.

**Allocation.** For fixed w split one idealized future time unit between Ba and Yb with full-time errors 1 and k U. The minimum of w_B²/t + k² w_Y²/(1−t) is (|w_B|+k|w_Y|)² by Cauchy–Schwarz. Allocate fraction |w_B|/(|w_B|+k|w_Y|) to Ba and minimize the remaining convex function on the contrast line, checking both kinks. With k = 1 and L = 0 the Ba fraction is 0.690 and error 3.475 U. At k = 10 all time goes to Ba. With k = 1 and L = 5 the fraction falls to 0.534. These assumptions concern hypothetical equal-time sensitivities. They give no procurement or beam recommendation.

## Nuclear shape check

[nucleus.py](nucleus.py) independently solves reduced radial Dirac equations for regular s and p waves using an analytic Gaussian-mixture Coulomb potential. The Phase I calculation used numerical Fermi potentials and uniform spheres. Here the proton distribution is a normalized mixture of widths σ and 1.6σ, tail weight f = 0, 0.05 or 0.20, with 3σ²(1+1.56f) = R² and R = √0.6 × 1.2 A^(1/3) fm. Each potential contribution is −Zα erf(r/(√2σ))/r times its weight. Increase neutron RMS by 1.01(1−2Z/A)−0.04 fm through common scaling or tail transfer at fixed widths. These are moment-matched shape stresses, not fitted densities.

At E = m write g,h,u,b for r times the Phase I upper and lower s and p components. Then g′=g/r+(2m−V)h, h′=−h/r+Vg, u′=−u/r+(2m−V)b and b′=b/r+Vu. Integrate (gb+hu) against each volume density with dr. Take the neutron-to-proton ratio minus one. DOP853 starts at 10⁻⁵ fm and ends at 45 fm. The 0.04 and 0.02 fm sampling steps agree within 10⁻⁹ in shifts. This tests quadrature with a common adaptive ODE solver. It does not validate many-body accuracy.

![Smooth density checks](skins.png)

S changes the scale, T changes the tail. The BaF crossover ranges from 3.0816 to 3.0864 U, close to the original Fermi example at 3.088 U. Holding B7 fixed while changing scalar neutron overlap alone induces neutron leakage of −0.00121 to −0.00090 U per nucleon unit. If both response columns receive the same radial correction, collinearity holds exactly. Which correction accompanies the effective nuclear operator requires actual matching.

## Verdict and records

The distinction between matched scaling, unrestricted residual and bounded error materially revises how the original threshold should be used. The estimator and projection machinery are standard. The explicit conditional leakage, forced exclusion of the Ba row, alternative-coefficient floor and bounded-design calculation are the problem-specific additions. The nuclear check supports the old conditional crossover. The one-zeptometre interpretation remains model dependent. A substantially revised single paper should retain the Phase I proof and add the EFT cases.

[Response matrix](matrix.csv) · [Risk grid](design.csv) · [Nuclear grid](nuclear.csv) · [Scale checks](scale.py) · [Independent checks](../ZV/crosscheck.py). The main missing inputs are matched multi-nucleus calculations including ultrasoft contributions, reliable joint theory errors, state-specific electronic coefficients and realistic correlated sensitivities.

