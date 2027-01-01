# Reproducing the review editions

Use the environment setup below. For the current three manuscripts run the following from the repository root. This requires XeLaTeX with Latin Modern text and Computer Modern mathematics. The shared layout resolves figures from each study. Each references.tex uses numbered LaTeX bibliography entries. The builder runs three passes to resolve cross-references and any contents links in scratch space and retains the distributed PDFs.

    & ./.venv/Scripts/python.exe tools/build_preprints.py replay-preprints

For the masthead and conceptual diagram, run python assets/overview/overview.py in a scratch checkout. The phase-specific instructions below also cover earlier drafts.

## Numerical reproduction

Run from the repository root in PowerShell. The [root setup](../README.md) uses a fresh environment and the pinned [requirements](../requirements.txt). The tested interpreter is 64-bit CPython 3.14.5 on Windows 10. Keep Python assertions enabled. The replay sets one OpenBLAS thread, UTF-8 mode and the noninteractive Matplotlib backend. Each replay destination must be new.

## Public inputs for all three studies

```powershell
$python = ".\.venv\Scripts\python.exe"
& $python -m pip check
& $python tools/verify_integration.py
& $python tools/check_results.py
& $python tools/audit_belle.py
& $python tools/audit_kaons.py
& $python tools/audit_edm.py
& $python tools/verify_packages.py
& $python tools/figures.py replay-plots
& $python tools/replay.py replay-local
```

The [review packages](../review-packages/README.md) are standalone snapshots. The package check validates their internal manifests and compares papers, source files, printed figures, study scripts and data to this checkout. The kaon and EDM audits independently evaluate selected quantities on retained inputs. The two replay commands regenerate the underlying calculations within the scope described below.

The plot command reads the checked-in products and writes eight PDF and PNG pairs to study subdirectories. The default replay copies sources to scratch space, recomputes the five molecular calculations, fits the included NA62 category table, regenerates the trials, checks Belle truth weights by quadrature and rebuilds plots from retained products. The [audit](technical-audit.md) distinguishes regenerated quantities from archive-only checks. A successful replay ends with **Replay passed**. Check the skip messages to identify its scope.

## Additional inputs

For the kaon study put [NA62 Table 4](https://arxiv.org/pdf/2412.12015v2#page=19) and [NA62 Table 3](https://arxiv.org/pdf/2607.16413v2#page=13) in one directory as the full papers named 2412.12015.pdf and 2607.16413.pdf. Match the [recorded hashes](../studies/02-rare-kaon-decays/literature/source-index.csv). Substitute your directory for the example. The included phase-ii/K/counts.csv must match the same matrix digest as the PDF route. Extraction is sensitive to PDF revisions and text layout.

```powershell
& $python tools/replay.py replay-papers --pdfs ../na62-papers
```

For custodians of the original records, the following commands use the parent of the ZV workspaces. The archive audit compares every listed unpacked file and corresponding ZIP member to the original manifest. Compare its two output CSVs to the versions in project-docs. The replay checks the archive hashes before reading selected inputs.

```powershell
& $python tools/archive_audit.py ../archive-parent replay-audit
& $python tools/replay.py replay-archives --sources ../archive-parent
& $python tools/audit_belle.py replay-archives/01-belle-ii
```

The independent quadrature check uses 96 Gauss-Legendre nodes per bin and compares the SM integrals against the distributed grid. With the archive replay folder, it also checks the exact MAP tuples, folded ratios and synthetic cell allocations. Run from a fresh checkout with the pinned versions and Python assertions enabled. See the [audit record](technical-audit.md).

The archive path adds Belle II mode scores, folded weights, paired synthetic response constraints and approximate limits. It uses archived NA62 text for the kaon stage. All three kaon routes compare four CSVs and the full simulated trial matrix. The archived Belle posterior and grid production are outside this replay. The [Belle supplement](../studies/01-belle-ii/supplementary/) documents the separate production environment. The historical import script writes into study directories and is unnecessary for verification.

Log comparisons use relative tolerance 1e-5 and absolute tolerance 1e-7 for kaons and molecules. The CSV tolerance is 1e-6 relative and 1e-7 absolute. Simulation rows use NumPy assert_allclose with absolute tolerance 1e-7 and default relative tolerance. Belle scores and support summaries use relative tolerance 1e-6. See [replay.py](../tools/replay.py) for individual tests and [check_results.py](../tools/check_results.py) for rounding allowances. Optimization and random streams can change across platforms.

## Compile the historical Phase I drafts

Use the exact revision in the [historical archive](../history/README.md) in a separate detached checkout before running the historical commands.

The tested setup uses MiKTeX 25.12, XeLaTeX, Cambria and Calibri. Packages are listed in each main.tex preamble. The adjacent figures directory is required. These commands replace local compiled PDFs. Use a scratch checkout to retain the recorded PDF hashes.

```powershell
foreach ($folder in Get-ChildItem studies/*/manuscript -Directory) {
    Push-Location $folder.FullName
    try {
        xelatex --disable-installer -interaction=nonstopmode -halt-on-error main.tex
        if ($LASTEXITCODE) { throw "XeLaTeX failed" }
    } finally { Pop-Location }
}
```

PDF metadata can vary between builds. The [snapshot manifest](../SHA256SUMS.txt) covers the distributed bytes, excluding itself. Keep the checkout's original line endings when checking hashes.

## Phase II numerical studies and historical manuscript drafts

Obtain the historical drafts from the [archive](../history/README.md) before rebuilding them. The public Phase II calculations run from the current checkout.

Run from the repository root. Use a fresh destination.

```powershell
& $python phase-ii/replay.py replay-phase-ii
& $python tools/verify_integration.py
```

The Phase II runner copies the numerical inputs to scratch space and runs all nine calculation, validation and plotting stages. Seven final tables are compared at relative tolerance 1e-6 and absolute tolerance 1e-8. The original Phase II manifest remains within that directory. The root manifest covers the integrated snapshot and excludes itself.

For manuscript compilation use the following command in each revised source directory. It writes auxiliary files and PDFs, so use a scratch checkout when verifying distributed file hashes.

```powershell
foreach ($file in Get-ChildItem studies/*/manuscript/*/main.tex) {
    Push-Location $file.Directory.FullName
    try {
        xelatex --disable-installer -interaction=nonstopmode -halt-on-error main.tex
        if ($LASTEXITCODE) { throw "XeLaTeX failed" }
        xelatex --disable-installer -interaction=nonstopmode -halt-on-error main.tex
        if ($LASTEXITCODE) { throw "XeLaTeX second pass failed" }
    } finally { Pop-Location }
}
```

The revised drafts use Cambria, Calibri and Consolas. The tested MiKTeX environment is 25.12. Tables use longtable and array in addition to the packages listed in the preamble. All relative figure directories are required. The historical manuscript directories remain the original versions. Numerical scripts use the pinned requirements, while the manuscript build uses system TeX packages and fonts.
