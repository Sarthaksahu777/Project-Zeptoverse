![Project Zeptoverse — independent research in rare decays and molecular dipoles](assets/overview/banner.png)

# Project Zeptoverse

**Sarthak Sahu** · Independent researcher  
Phase I completed · Three manuscripts prepared for independent technical review

[Preprints](#preprints) · [Reproduce](#reproduce) · [Scientific status](project-docs/scientific-status.md) · [Repository map](project-docs/repository-structure.md) · [Citation](CITATION.cff)

How much can a measurement tell us when several physical models predict the same observable? These studies trace the information that survives detector averaging, amplitude ambiguities and uncertain molecular responses. Each pairs a numerical reconstruction with a test of what the available data can identify.

![Three questions connect a truth spectrum to its variance, charged rates to neutral solutions and molecular shifts to an electron dipole](assets/overview/questions.png)

## Preprints

| Study | Read | Investigate |
|---|---|---|
| 01 · Belle II | [PDF](studies/01-belle-ii/manuscript/preprint/main.pdf) | [Study guide](studies/01-belle-ii/README.md) |
| 02 · Rare kaon decays | [PDF](studies/02-rare-kaon-decays/manuscript/preprint/main.pdf) | [Study guide](studies/02-rare-kaon-decays/README.md) |
| 03 · Molecular EDMs | [PDF](studies/03-molecular-edm/manuscript/preprint/main.pdf) | [Study guide](studies/03-molecular-edm/README.md) |

### 01 · Belle II

**How large are the weights in an invisible-decay search?**

An external reinterpretation of Belle II data states that all truth weights are below five. Integrating its resonance model over the released bins gives maxima of **44.6446 at Γ = 0.1 GeV** and **12.7718 at Γ = 0.5 GeV** at the archived posterior modes. Direct numerical integration reproduces the analytic result.

Two synthetic event allocations preserve nominal yields, counts and row variance budgets but give different uncertainties after reweighting. The discrepancy concerns the stated bound. **It does not establish that Belle II’s physical conclusions are incorrect.**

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

From the repository root with Python 3.14.5 in a fresh virtual environment, run

```powershell
python -m pip install -r requirements.txt
python tools/verify_integration.py
python tools/check_results.py
python tools/figures.py replay-figures
```

These commands check the snapshot, test distributed results and regenerate eight figures. [Full instructions](project-docs/reproduction.md) distinguish public products, external papers and archive-only production. The [validation record](project-docs/validation.md) describes the coverage of earlier runs.

## Research record

The review papers cover Phase I. [Phase II](phase-ii/README.md) extends the methods. Earlier combined drafts remain available in each study. See the [version guide](project-docs/overview.md) and [migration report](project-docs/migration.md).

[Limitations](project-docs/limitations.md) · [AI assistance](project-docs/AI-use-disclosure.md) · [Rights](LICENSE) · [Review guidance](CONTRIBUTING.md) · [Changes](CHANGELOG.md)
