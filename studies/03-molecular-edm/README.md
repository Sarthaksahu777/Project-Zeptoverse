# Molecular EDMs

**Which molecular responses isolate the electron dipole?**

[Review PDF](manuscript/preprint/main.pdf) · [LaTeX and bibliography](manuscript/preprint/) · [Numerical methods](supplementary/preprint.md) · [Root](../../README.md)

Two molecules constrain an electron dipole if proton and neutron scalar couplings are equal. With unit coupling and maximal phase, a one-loop conversion of a folded Gaussian bound gives **197.906 TeV**. This conditional scale implies no universal exclusion or measured distance.

Allowing independent scalar couplings removes the two-molecule bound. With nominal responses and independent measurement errors, a prospective BaF uncertainty of **3.06749 U** recovers the restricted precision, where U = 10⁻³⁰ e cm. Within the specified ratio intervals, adversarial differential neutron shifts of **1.26846%** can erase identifiability. This threshold is a mathematical sensitivity, not an estimated nuclear error.

<img src="figures/bounds.png" alt="Worst conditional uncertainty and required BaF precision as independent neutron-response variation increases." width="820">

*Worst conditional uncertainty and required BaF precision as independent neutron-response variation increases.*

## Method, evidence and limits

[HfF⁺](https://arxiv.org/abs/2212.11841) and [ThO](https://doi.org/10.1038/s41586-018-0599-8) constrain combinations of sources. Table 1 uses [response ratios from Eq. B8](https://arxiv.org/abs/2510.14933). Inverse weights propagate errors. A determinant test locates rank loss, and corner optimization gives Table 2. Figure 1 compares the two source models.

Check the five molecular runs, isotope grid and skin grid. A smooth correlated skin trend gives a crossover near 3.088 U. The model omits many-body and additional operator effects. Joint response covariance and achievable BaF precision remain uncertain.

[Analysis](src/) · [Derived data](data/) · [Figures](figures/) · [Validation](validation/) · [Literature](literature/) · [Original evidence index](supplementary/README.md)

## Reproduction

From the repository root in a fresh Python 3.14.5 environment on Windows, use new destinations.

    python -m pip install -r requirements.txt
    python tools/verify_integration.py
    python tools/check_results.py
    python tools/figures.py replay-figures
    python tools/build_preprints.py replay-preprints

Use python tools/replay.py replay-local to regenerate the molecular calculations without external archives. See the [full guide](../../project-docs/reproduction.md) for file names, dependencies and numerical tolerances.

## Citation and history

Cite Sarthak Sahu, the [paper](manuscript/preprint/main.pdf) title and exact Git revision. Cite the primary sources in the [bibliography](manuscript/preprint/references.tex) for experimental results. [Original paper](manuscript/main.pdf) · [Combined historical draft](manuscript/v2/main.pdf) · [Follow-up methods](supplementary/integration.md)
