# Validation report · Molecular EDM

## Scope

Which combinations of molecular responses isolate the electron dipole, and how does the inferred precision depend on the allowed nuisance directions?

## Numerical replay

Public replay runs the fit, response optimization, finite-nucleus and radial calculations and isotope analysis. Compare the isotope and skin tables with the retained data. Use the [study instructions](../README.md#reproduction-instructions) and [tolerance map](../../../project-docs/reproduction.md).

## Independent implementation and retained evidence

See the [numerical audit](../supplementary/audit.md) for implementation scope and the checks distinguishable from replay. This directory contains retained research logs. Their run conditions may differ from the current review environment.

## Figure and manuscript checks

Compare generated outputs with [retained figures](../figures/). Use the shared build and package integrity checks for the [current manuscript](../manuscript/preprint/main.pdf).

## Unresolved questions

Ask specialists to check conventions and isotope inputs, common EFT matching across species, and realistic covariance and running-time assumptions. See the [specialist questions](../supplementary/questions.md).
