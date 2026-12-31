![Project Zeptoverse — independent research in rare decays and molecular dipoles](assets/overview/banner.png)

# Project Zeptoverse

**Sarthak Sahu** · Independent researcher  
Three independent computational studies. Independent scientific review remains pending.

[Preprints](#preprints) · [Reproduce](#reproduce) · [Scientific status](project-docs/scientific-status.md) · [Repository map](project-docs/repository-structure.md) · [Citation](CITATION.cff)

How much can a measurement tell us when several physical models predict the same observable? These studies trace the information that survives detector averaging, amplitude ambiguities and uncertain molecular responses. Each pairs a numerical reconstruction with a test of what the available data can identify.

![Three questions connect a truth spectrum to its variance, charged rates to neutral solutions and molecular shifts to an electron dipole](assets/overview/questions.png)

Read the [numerical audit](project-docs/technical-audit.md) for the distinction between recalculation from public inputs, archive-dependent checks and prospective simulations. The [licensing addendum](project-docs/licensing-update.md) supersedes the earlier rights notice.

## Preprints

| Study | Read | Investigate |
|---|---|---|
| 01 · Belle II | [PDF](studies/01-belle-ii/manuscript/preprint/main.pdf) | [Study guide](studies/01-belle-ii/README.md) |
| 02 · Rare kaon decays | [PDF](studies/02-rare-kaon-decays/manuscript/preprint/main.pdf) | [Study guide](studies/02-rare-kaon-decays/README.md) |
| 03 · Molecular EDMs | [PDF](studies/03-molecular-edm/manuscript/preprint/main.pdf) | [Study guide](studies/03-molecular-edm/README.md) |

### 01 · Belle II

**How large are the weights in an invisible-decay search?**

An external reinterpretation of Belle II data states that all truth weights are below five. Integrating its resonance model over the released bins gives maxima of **44.6446 at Γ = 0.1 GeV** and **12.7718 at Γ = 0.5 GeV** at the archived posterior modes. Direct integration reproduces the analytic result. The largest reconstructed ratios are 7.5163 and 7.5541.

Two synthetic event allocations preserve nominal yields, counts and row variance budgets but give different uncertainties after reweighting. The discrepancy in the stated bound alone establishes neither fitted-yield bias nor a change to Belle II’s experimental conclusions.

<img src="studies/01-belle-ii/figures/response.png" alt="Inclusive-tag cell counts and inferred event equivalents (left). High-mass limit variation depends on the simulation model (right)." width="820">

*Inclusive-tag cell counts and inferred event equivalents (left). High-mass limit variation depends on the simulation model (right).*

[Paper](studies/01-belle-ii/manuscript/preprint/main.pdf) · [LaTeX package](studies/01-belle-ii/manuscript/preprint/) · [Methods and reproduction](studies/01-belle-ii/README.md)

---

### 02 · Rare kaon decays

**Can a neutral measurement rule out both charged-rate solutions?**

The charged rate admits two solutions for a common real amplitude. At the proposed KOTO II exposure, a count rule gives **2.09% mean classification error** if one solution is true and both have equal prior weight.

A separate simulation of **250,000 trials** asks how often both solutions fail. At an intermediate neutral branching fraction of 5.9 × 10⁻¹¹, rejection rises from **22.62% to 70.64%** with fourfold charged exposure. This forecast fixes theory and auxiliary inputs. Selecting the closer branch cannot establish that either describes nature.

<img src="studies/02-rare-kaon-decays/figures/branches.png" alt="The two branches predict different neutral rates and overlapping count distributions at design exposure." width="820">

*The two branches predict different neutral rates and overlapping count distributions at design exposure.*

[Paper](studies/02-rare-kaon-decays/manuscript/preprint/main.pdf) · [LaTeX package](studies/02-rare-kaon-decays/manuscript/preprint/) · [Methods and reproduction](studies/02-rare-kaon-decays/README.md)

---

### 03 · Molecular EDMs

**Which molecular responses isolate the electron dipole?**

Two molecules constrain an electron dipole if proton and neutron scalar couplings are equal. With unit coupling and maximal phase, a one-loop conversion of a folded Gaussian bound gives **197.906 TeV**. This conditional scale implies no universal exclusion or measured distance.

Allowing independent scalar couplings removes the two-molecule bound. With nominal responses and independent measurement errors, a prospective BaF uncertainty of **3.06749 U** recovers the restricted precision, where U = 10⁻³⁰ e cm. Within the specified ratio intervals, adversarial differential neutron shifts of **1.26846%** can erase identifiability. This threshold is a mathematical sensitivity, not an estimated nuclear error.

<img src="studies/03-molecular-edm/figures/bounds.png" alt="Worst conditional uncertainty and required BaF precision as independent neutron-response variation increases." width="820">

*Worst conditional uncertainty and required BaF precision as independent neutron-response variation increases.*

[Paper](studies/03-molecular-edm/manuscript/preprint/main.pdf) · [LaTeX package](studies/03-molecular-edm/manuscript/preprint/) · [Methods and reproduction](studies/03-molecular-edm/README.md)

## Reproduce

Use Python 3.14.5 and PowerShell in a fresh checkout. The public replay needs no external data directory. Give every run a new output directory.

```powershell
python -m venv .venv
$py = ".venv/Scripts/python.exe"
& $py -m pip install -r requirements.txt
& $py -m pip check
& $py tools/verify_integration.py
& $py tools/check_results.py
& $py tools/audit_belle.py
& $py tools/replay.py replay-public
& $py phase-ii/replay.py replay-phase2
& $py tools/check_figures.py replay-public replay-phase2
```

The first replay integrates the Belle truth weights, fits the supplied NA62 categories, simulates the kaon trials, runs five molecular calculations and rebuilds eight figure pairs. The second tests the follow-up analyses. The Belle replay reads stored scan grids and posterior summaries. Raw chains and the original scan fits are outside the public replay. [Scope and test results](project-docs/stage1.md) · [Setup, optional inputs and PDF builds](project-docs/reproduction.md)

## Citation and research record

Cite Sarthak Sahu, the relevant manuscript title and the exact Git revision. Cite the experimental publications and data releases separately. See [citation metadata](CITATION.cff).

Sarthak Sahu directed the research. AI tools assisted with literature exploration, mathematical development, code, debugging, simulations, organisation, writing and typesetting. See the [disclosure](project-docs/AI-use-disclosure.md).

The review papers cover Phase I. [Phase II](phase-ii/README.md) extends the methods. Earlier combined drafts remain available in each study. See the [version guide](project-docs/overview.md) and [migration report](project-docs/migration.md).

[Limitations](project-docs/limitations.md) · [AI assistance](project-docs/AI-use-disclosure.md) · [Rights](LICENSE) · [Review guidance](CONTRIBUTING.md) · [Changes](CHANGELOG.md)
