# Rare Kaon Decays

Sarthak Sahu · Independent researcher

Public research contact [sar2tech@gmail.com](mailto:sar2tech@gmail.com).

## Overview

Study of real and complex amplitude degeneracies using charged and neutral kaon branching fractions and prospective neutral-count experiments. Independent scientific review remains pending. [Author contribution and AI assistance](../../project-docs/AI-use-disclosure.md)

## Research question

When can a neutral measurement choose between two charged-rate amplitude solutions, and when can it reject their union?

## Main findings

- At the proposed KOTO II exposure, the equal-weight count rule has **2.09% mean classification error** when one real branch is true.
- In fixed-input trials at a neutral branching fraction of 5.9 × 10⁻¹¹, rejection of both branches increases from **22.62% to 70.64%** with fourfold charged exposure.
- In the separate Phase II two-count design at the prespecified interior alternative and baseline exposure, power is about **45% nominally** and **29.6% across six specified calibration scenarios**.

## Methodology

Profile the charged likelihood reconstructed from 21 categories, solve the charged quadratic and simulate neutral counts. Phase II analyzes the Gram geometry of complex amplitudes and optimizes a randomized two-count test. See the [methods and evidence guide](supplementary/README.md) and [provenance record](literature/README.md).

## Assumptions

Classification gives equal branch weights and losses. The union trials fix theory and auxiliary inputs. The robust design uses its specified calibration scenarios and prespecified target. [Detailed assumptions and interpretation limits](supplementary/limits.md)

## Results and figures

![The two real branches predict different neutral rates and overlapping count distributions at design exposure.](figures/branches.png)

The two real branches predict different neutral rates and overlapping count distributions at design exposure. See the [figures](figures/), [derived data](data/) and [validation report](validation/README.md).

## Reproduction instructions

Set up Python 3.14.5 using the [project reproduction guide](../../project-docs/reproduction.md). Run from the repository root in PowerShell with fresh output directories.

~~~powershell
& $py -m pip check
& $py tools/verify_integration.py
& $py tools/verify_packages.py
& $py tools/check_results.py
& $py tools/audit_kaons.py
& $py tools/replay.py replay-public
& $py phase-ii/replay.py replay-phase2
& $py tools/check_figures.py replay-public replay-phase2
& $py tools/build_preprints.py replay-preprints
~~~

Public replay hashes the included category matrix before fitting and compares the forecast, profiles, geometry, count distribution and all 250,000 trial rows. Original PDF extraction is optional. The build requires XeLaTeX.

## Limitations

The charged reconstruction lacks the experiment’s joint nuisance model. Size control for the Phase II example is tied to the count model and stated scenarios. Total rates leave degeneracies for general flavour amplitudes.

## Open questions

Ask specialists to review the charged-likelihood approximation, calibration across the composite null, and which real observables could distinguish the complex and flavour-dependent examples. [Specialist review questions](supplementary/questions.md)

## Related Phase II work

The manuscript integrates the general complex-amplitude result and the two-count power comparison. The full companion retains derivations, scenario definitions and numerical bounds. [Phase II technical report](../../phase-ii/K/Report.md)

## Manuscript and reviewer package links

[Current review PDF](manuscript/preprint/main.pdf) · [LaTeX and bibliography](manuscript/preprint/) · [Standalone reviewer package](../../review-packages/02-kaons-review.zip)

Cite the paper title, author and exact Git revision. The [version guide](../../project-docs/overview.md) labels the [original manuscript](manuscript/main.pdf) and [combined historical draft](manuscript/v2/main.pdf).
