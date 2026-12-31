# Belle II

**How large are the weights in an invisible-decay search?**

[Review PDF](manuscript/preprint/main.pdf) · [LaTeX and bibliography](manuscript/preprint/) · [Numerical methods](supplementary/preprint.md) · [Root](../../README.md)

An external reinterpretation of Belle II data states that all truth weights are below five. Integrating its resonance model over the released bins gives maxima of **44.6446 at Γ = 0.1 GeV** and **12.7718 at Γ = 0.5 GeV** at the archived posterior modes. Direct numerical integration reproduces the analytic result.

Two synthetic event allocations preserve nominal yields, counts and row variance budgets but give different uncertainties after reweighting. The discrepancy concerns the stated bound. **It does not establish that Belle II’s physical conclusions are incorrect.**

<img src="figures/response.png" alt="Inclusive-tag cell counts and inferred event equivalents (left). High-mass limit variation depends on the simulation model (right)." width="820">

*Inclusive-tag cell counts and inferred event equivalents (left). High-mass limit variation depends on the simulation model (right).*

## Method, evidence and limits

The [Belle II likelihood](https://arxiv.org/abs/2507.12393) provides a detector map. Section III.B of the [external search](https://arxiv.org/abs/2602.09666) motivates evaluating the weight bound at the [deposited modes](https://doi.org/10.5281/zenodo.20509926). The calculation integrates a positive-mass-squared line shape and folds it with nominal cell fractions. Tables 1 and 2 compare maxima and feasible variance allocations. Figures 2 and 3 distinguish a mass scan from fixed-mass calibration.

The replay checks mode scores, shared budgets, four variances and twelve approximate limits. The original chains and global scan fits require historical inputs. Event-level second moments and the actual production bounds remain unresolved.

[Analysis](src/) · [Derived data](data/) · [Figures](figures/) · [Validation](validation/) · [Literature](literature/) · [Original evidence index](supplementary/README.md)

## Reproduction

From the repository root in a fresh Python 3.14.5 environment on Windows, use new destinations.

    python -m pip install -r requirements.txt
    python tools/verify_integration.py
    python tools/check_results.py
    python tools/figures.py replay-figures
    python tools/build_preprints.py replay-preprints

For the mode and allocation calculations use python tools/replay.py replay-archive --sources E:/ with the original archives. Public arrays alone support the tail checks. See the [full guide](../../project-docs/reproduction.md) for file names, dependencies and numerical tolerances.

## Citation and history

Cite Sarthak Sahu, the [paper](manuscript/preprint/main.pdf) title and exact Git revision. Cite the primary sources in the [bibliography](manuscript/preprint/references.tex) for experimental results. [Original paper](manuscript/main.pdf) · [Combined historical draft](manuscript/v2/main.pdf) · [Follow-up methods](supplementary/integration.md)
