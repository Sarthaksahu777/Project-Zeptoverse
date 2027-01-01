# Technical review packages

Sarthak Sahu · Independent researcher

Public research contact [sar2tech@gmail.com](mailto:sar2tech@gmail.com).

Each ZIP contains one canonical review manuscript, standalone XeLaTeX source, computational materials and instructions. The PDF matches the corresponding preprint byte for byte. The TeX bundle flattens shared layout and figure paths so it builds outside the repository. The kaon and EDM papers integrate selected Phase II results. Independent scientific review remains pending.

| Download | Start here | Scope and dependencies |
|---|---|---|
| [Belle II](01-belle-review.zip) | README.md and technical-note.md | Rounded-mode weights and stored scans run locally. The linked, versioned model is needed for exact folds and synthetic allocations. Original chain production is outside this package. |
| [Rare kaons](02-kaons-review.zip) | README.md and Audit.md | Includes the 21-row input, trial deviances and the full two-count Phase II methods. The charged likelihood is approximate. |
| [Molecular EDMs](03-edm-review.zip) | README.md and Audit.md | Includes the response, finite-nucleus and rank checks and the supporting Phase II study of nucleon dipoles, bias and allocation. The projected precision is conditional. |

On GitHub, open the ZIP and choose **Download raw file**. Extract it into a new directory, run `python verify.py` and follow `Reproduce.md`. Each package includes `Validation.md`, `Limits.md`, `Questions.md` and `Provenance.md`. The reproduction guide identifies any additional inputs and the numerical scope of each package. Checks for all three packages can also be run from the project root with the [pinned environment](../project-docs/reproduction.md).

    python tools/verify_packages.py

This verifies internal SHA-256 records and compares the papers, printed figures, sources, study scripts and data with the checkout. The [root manifest](../SHA256SUMS.txt) records hashes of the complete ZIPs. The repository also exposes the [kaon audit](../studies/02-rare-kaon-decays/supplementary/audit.md), [EDM audit](../studies/03-molecular-edm/supplementary/audit.md) and [cross-study audit](../project-docs/technical-audit.md) directly. Use the [release provenance](../project-docs/licensing-update.md) for external credit and terms.
