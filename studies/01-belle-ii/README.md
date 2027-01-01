# Belle II

Sarthak Sahu · Independent researcher

Public research contact [sar2tech@gmail.com](mailto:sar2tech@gmail.com).

**How large are the weights in an invisible-decay search?**

Sarthak Sahu · Independent researcher · Independent scientific review remains pending.

[Review PDF](manuscript/preprint/main.pdf) · [LaTeX and bibliography](manuscript/preprint/) · [Numerical methods](supplementary/preprint.md) · [Root](../../README.md)

An external reinterpretation of Belle II data states that all truth weights are below five. Integrating its resonance model over the released bins gives maxima of **44.6446 at Γ = 0.1 GeV** and **12.7718 at Γ = 0.5 GeV** at the archived posterior modes. Direct numerical integration reproduces the analytic result.

Two synthetic event allocations preserve nominal yields, counts and row variance budgets but give different uncertainties after reweighting. The discrepancy concerns the stated bound. **It does not establish that Belle II’s physical conclusions are incorrect.**

<img src="figures/response.png" alt="Inclusive-tag cell counts and inferred event equivalents (left). High-mass limit variation depends on the simulation model (right)." width="820">

*Inclusive-tag cell counts and inferred event equivalents (left). High-mass limit variation depends on the simulation model (right).*

## Review materials

[Reviewer ZIP](../../review-packages/01-belle-review.zip) · [Numerical audit](../../project-docs/technical-audit.md) · [Assumptions](supplementary/limits.md) · [Specialist questions](supplementary/questions.md) · [Separate Phase II extension](../../phase-ii/B/Report.md)

## Method, evidence and limits

The [Belle II likelihood](https://arxiv.org/abs/2507.12393) provides a detector map. Section III.B of the [external search](https://arxiv.org/abs/2602.09666) motivates evaluating the weight bound at the [reported mode parameters](supplementary/preprint.md). The calculation integrates a positive-mass-squared line shape and folds it with nominal cell fractions. Tables 1 and 2 compare maxima and feasible variance allocations. Figures 2 and 3 distinguish a mass scan from fixed-mass calibration.

The optional archive replay checks mode scores, shared budgets, four variances and twelve approximate limits. The original chains and global scan fits require historical inputs. Event-level second moments and the actual production bounds remain unresolved.

[Analysis](src/) · [Derived data](data/) · [Figures](figures/) · [Validation](validation/) · [Literature](literature/) · [Original evidence index](supplementary/README.md)

## Reproduction

From the repository root in PowerShell with Python 3.14.5, follow the [environment setup](../../README.md#reproduce), then run these commands with fresh destinations.

    & $py tools/verify_integration.py
    & $py tools/check_results.py
    & $py tools/audit_belle.py
    & $py tools/replay.py replay-public
    & $py tools/build_preprints.py replay-preprints

The public replay integrates the resonance with the supplied bin edges, SM integrals and rounded mode parameters. It cannot reproduce the underlying fit, detector allocations or posterior chains.

The last command requires XeLaTeX with Latin Modern and Computer Modern. [Audit](../../project-docs/stage1.md) · [Optional inputs and tolerances](../../project-docs/reproduction.md)

AI assistance covered literature, model development, programming, debugging, analysis, research records, writing and LaTeX. Sarthak Sahu directed the work and retains responsibility for its interpretation. [Full disclosure](../../project-docs/AI-use-disclosure.md)

See the [cross-study numerical audit](../../project-docs/technical-audit.md) for assumptions, reproduction scope and unresolved questions.

## Citation and history

Cite Sarthak Sahu, the [paper](manuscript/preprint/main.pdf) title and exact Git revision. Cite the primary sources in the [bibliography](manuscript/preprint/references.tex) for experimental results. [Historical first draft](manuscript/main.pdf) · [Combined historical draft](manuscript/v2/main.pdf) · [Follow-up methods](supplementary/integration.md)
