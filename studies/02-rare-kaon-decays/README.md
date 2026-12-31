# Rare kaon decays

**Can a neutral measurement rule out both charged-rate solutions?**

[Review PDF](manuscript/preprint/main.pdf) · [LaTeX and bibliography](manuscript/preprint/) · [Numerical methods](supplementary/preprint.md) · [Root](../../README.md)

The charged rate admits two solutions for a common real amplitude. At the proposed KOTO II exposure, a count rule gives **2.09% mean classification error** if one solution is true and both have equal prior weight.

A separate simulation of **250,000 trials** asks how often both solutions fail. At an intermediate neutral branching fraction of 5.9 × 10⁻¹¹, rejection rises from **22.62% to 70.64%** with fourfold charged exposure. This forecast fixes theory and auxiliary inputs. Selecting the closer branch cannot establish that either describes nature.

<img src="figures/branches.png" alt="The two branches predict different neutral rates and overlapping count distributions at design exposure." width="820">

*The two branches predict different neutral rates and overlapping count distributions at design exposure.*

## Method, evidence and limits

The [first NA62 sample](https://arxiv.org/abs/2412.12015) and [update](https://arxiv.org/abs/2607.16413) supply 21 disjoint categories. We profile independent yield penalties, solve the charged quadratic and simulate the [proposed neutral exposure](https://arxiv.org/abs/2501.14827). Tables 1–3 cover the charged fit, equal-loss decisions and rejection of both curves. Figure 2 contrasts expected profiles with trial frequencies.

Check four CSVs and the two deviances per trial. The 400,000 draws for choosing a count cut are separate from the ten trial groups. Experimental correlations, calibration over the full null and changed invisible spectra remain open.

[Analysis](src/) · [Derived data](data/) · [Figures](figures/) · [Validation](validation/) · [Literature](literature/) · [Original evidence index](supplementary/README.md)

## Reproduction

From the repository root in a fresh Python 3.14.5 environment on Windows, use new destinations.

    python -m pip install -r requirements.txt
    python tools/verify_integration.py
    python tools/check_results.py
    python tools/figures.py replay-figures
    python tools/build_preprints.py replay-preprints

With the two named NA62 PDFs use python tools/replay.py replay-papers --pdfs E:/ZV_Studies23/K/refs. The trial matrix is available without the papers. See the [full guide](../../project-docs/reproduction.md) for file names, dependencies and numerical tolerances.

## Citation and history

Cite Sarthak Sahu, the [paper](manuscript/preprint/main.pdf) title and exact Git revision. Cite the primary sources in the [bibliography](manuscript/preprint/references.tex) for experimental results. [Original paper](manuscript/main.pdf) · [Combined historical draft](manuscript/v2/main.pdf) · [Follow-up methods](supplementary/integration.md)
