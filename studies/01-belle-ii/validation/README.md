# Validation report · Belle II

## Scope

How large are the truth weights at the reported modes, and which reweighted uncertainties can be inferred from published aggregate simulation information?

## Numerical replay

Public replay recomputes rounded-mode weights and summaries from supplied inputs. The exact-mode route additionally takes the pinned model JSON. The chains and global fits require the historical inputs listed in the project reproduction guide. Use the [study instructions](../README.md#reproduction-instructions) and [tolerance map](../../../project-docs/reproduction.md).

## Independent implementation and retained evidence

See the [numerical audit](../../../project-docs/technical-audit.md) for implementation scope and the checks distinguishable from replay. This directory contains retained research logs. Their run conditions may differ from the current review environment.

## Figure and manuscript checks

Compare generated outputs with [retained figures](../figures/). Use the shared build and package integrity checks for the [current manuscript](../manuscript/preprint/main.pdf).

## Unresolved questions

Ask a specialist to check the denominator and parameter domain, what the aggregate budgets imply under event sharing, and which production bounds control the conditional scan. See the [specialist questions](../supplementary/questions.md).
