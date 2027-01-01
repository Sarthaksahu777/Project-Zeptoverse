# Project Zeptoverse

**Sarthak Sahu** · Independent researcher

Public research contact [sar2tech@gmail.com](mailto:sar2tech@gmail.com).

How much can a measurement tell us when several physical models predict the same observable? These three independent studies examine what survives detector averaging, how rare decays can distinguish amplitude solutions, and when molecular measurements can isolate an electron electric dipole moment.

**Independent scientific review remains pending.** These are computational studies of published measurements, model assumptions and prospective experiments. The papers report no new experimental data.

[Preprints](#preprints) · [Reproduce](#reproduce) · [Numerical audit](project-docs/technical-audit.md) · [Review packages](review-packages/README.md) · [Repository map](project-docs/repository-structure.md)

## Preprints

| Investigation | Canonical manuscript | Inspect the analysis | Download for review |
|---|---|---|---|
| Belle II | [PDF](studies/01-belle-ii/manuscript/preprint/main.pdf) · [LaTeX](studies/01-belle-ii/manuscript/preprint/main.tex) | [Study guide](studies/01-belle-ii/README.md) · [Code](studies/01-belle-ii/src/) | [Belle II ZIP](review-packages/01-belle-review.zip) |
| Rare kaon decays | [PDF](studies/02-rare-kaon-decays/manuscript/preprint/main.pdf) · [LaTeX](studies/02-rare-kaon-decays/manuscript/preprint/main.tex) | [Study guide](studies/02-rare-kaon-decays/README.md) · [Code](studies/02-rare-kaon-decays/src/) | [Kaon ZIP](review-packages/02-kaons-review.zip) |
| Molecular EDMs | [PDF](studies/03-molecular-edm/manuscript/preprint/main.pdf) · [LaTeX](studies/03-molecular-edm/manuscript/preprint/main.tex) | [Study guide](studies/03-molecular-edm/README.md) · [Code](studies/03-molecular-edm/src/) | [EDM ZIP](review-packages/03-edm-review.zip) |

The Belle II review edition presents the Phase I investigation. The kaon and molecular EDM review editions integrate selected Phase II results. The [Phase II reports](phase-ii/README.md) provide the full methods, scenarios and supporting calculations. The [version guide](project-docs/overview.md) identifies earlier drafts and technical supplements.

### Belle II · Truth weights and simulation uncertainty

An external reinterpretation of an invisible-decay measurement states that all truth weights are below five. Integrating its resonance model over the released bins at two archived posterior modes gives maxima of **44.6446 at Γ = 0.1 GeV** and **12.7718 at Γ = 0.5 GeV**. The largest reconstructed ratios are 7.5163 and 7.5541.

Two synthetic allocations preserve cell yields, counts and nominal row variance budgets. At narrow width their variance sums are 5.80 and 2335.47 in squared yield units. The examples show why aggregate information may leave the reweighted uncertainty undetermined. The discrepancy in the stated bound alone establishes neither fitted-yield bias nor a change in Belle II’s conclusions. [Assumptions and limits](studies/01-belle-ii/supplementary/limits.md)

### Rare kaons · Selecting a solution and testing the model

An approximate profile of 21 NA62 categories gives a charged branching fraction of 9.58 × 10⁻¹¹. A common real amplitude multiplier gives two neutral predictions, 3.27 and 9.67 in the same units. At the proposed KOTO II exposure, a count rule has **2.09% mean classification error** for equally weighted branches.

A separate simulation asks how often the data would reject both branches. At a hypothetical neutral branching fraction of 5.9 × 10⁻¹¹, the rejection probability rises from 22.62% to 70.64% with fourfold charged exposure. This forecast holds theory and auxiliary inputs fixed. The [kaon audit](studies/02-rare-kaon-decays/supplementary/audit.md) also examines alternative amplitudes and the separate Phase II test design.

### Molecular EDMs · Identifying an electron dipole

With a common scalar coupling, HfF⁺ and ThO give an electron dipole estimate of **−9.96 ± 8.21 U**, where U = 10⁻³⁰ e cm. Independent proton and neutron scalar couplings leave the electron value unconstrained by this pair. At nominal response, a prospective BaF uncertainty of 3.0675 U restores the restricted model’s numerical precision with a third measurement.

A smooth finite-nucleus model shifts the crossover to 3.088 U. Within specified coefficient intervals, a different pattern of neutron-response changes can erase identifiability at 1.26846%. This threshold describes mathematical sensitivity. The [EDM audit](studies/03-molecular-edm/supplementary/audit.md) distinguishes these calculations from the Phase II nucleon-dipole and experimental-design scenarios.

## Reproduce

Use 64-bit CPython 3.14.5 and PowerShell from a clean checkout. Keep assertions enabled. Each output directory must be new.

~~~powershell
python -m venv .venv
$py = ".venv/Scripts/python.exe"
& $py -m pip install -r requirements.txt
& $py -m pip check
& $py tools/verify_integration.py
& $py tools/verify_packages.py
& $py tools/check_results.py
& $py tools/audit_belle.py
& $py tools/audit_kaons.py
& $py tools/audit_edm.py
~~~

The study checks use separate implementations with shared inputs. To regenerate the public calculations, compare the plots and rebuild the manuscripts, run the following commands. The last command requires XeLaTeX.

~~~powershell
& $py tools/replay.py replay-public
& $py phase-ii/replay.py replay-phase2
& $py tools/check_figures.py replay-public replay-phase2
& $py tools/build_preprints.py replay-preprints
~~~

Public replay covers the truth-weight calculation, stored scan summaries, kaon fit and trials, molecular calculations and follow-up tables. Full Belle mode and response checks require additional inputs. The original posterior chains and scan fits are outside the public replay. See [setup, optional inputs and tolerances](project-docs/reproduction.md) and [scientific limitations](project-docs/limitations.md).

## Authorship and citation

Sarthak Sahu directed the research and is responsible for the interpretation. AI tools assisted with literature exploration, hypothesis development, mathematics, implementation, debugging, simulations, data analysis, figures and manuscript preparation. [Full disclosure](project-docs/AI-use-disclosure.md)

Cite Sarthak Sahu, the individual paper title and the exact Git commit. Cite the original experimental releases separately. See [citation metadata](CITATION.cff), the [MIT License](LICENSE) and [release provenance and external rights](project-docs/licensing-update.md).

[Technical feedback](CONTRIBUTING.md) · [Change record](CHANGELOG.md)
