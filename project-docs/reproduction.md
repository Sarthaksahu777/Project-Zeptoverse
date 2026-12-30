# Reproduction guide

Run from the repository root in PowerShell. The [root setup](../README.md) uses a fresh environment and the pinned [requirements](../requirements.txt). The tested interpreter is 64-bit CPython 3.14.5 on Windows 10. Keep Python assertions enabled. The replay sets one OpenBLAS thread, UTF-8 mode and the noninteractive Matplotlib backend. Each replay destination must be new.

## Included products and molecular calculation

```powershell
$python = ".\.venv\Scripts\python.exe"
& $python -m pip check
& $python tools/verify.py
& $python tools/check_results.py
& $python tools/figures.py replay-plots
& $python tools/replay.py replay-local
```

The plot command reads the checked-in products and writes eight PDF and PNG pairs to study subdirectories. The default replay copies sources to scratch space, recomputes the five molecular calculations, compares logs and CSVs, explicitly skips the unavailable input stages and rebuilds plots from the retained products. A successful replay ends with **Replay passed**. Check the skip messages to identify its scope.

## Additional inputs

For the kaon study put [NA62 Table 4](https://arxiv.org/pdf/2412.12015v2#page=19) and [NA62 Table 3](https://arxiv.org/pdf/2607.16413v2#page=13) in one directory as the full papers named 2412.12015.pdf and 2607.16413.pdf. Match the [recorded hashes](../studies/02-rare-kaon-decays/literature/source-index.csv). Substitute your directory for the example. Extraction is sensitive to PDF revisions and text layout.

```powershell
& $python tools/replay.py replay-papers --pdfs E:/ZV_Studies23/K/refs
```

For custodians of the original records, the following commands use the parent of the ZV workspaces. The archive audit compares every listed unpacked file and corresponding ZIP member to the original manifest. Compare its two output CSVs to the versions in project-docs. The replay checks the archive hashes before reading selected inputs.

```powershell
& $python tools/archive_audit.py E:/ replay-audit
& $python tools/replay.py replay-archives --sources E:/
```

The archive path adds Belle II mode scores, folded weights, paired synthetic response constraints and approximate limits. It uses archived NA62 text for the kaon stage. Both kaon routes compare four CSVs and the full simulated trial matrix. The archived Belle posterior and grid production are outside this replay. The [Belle supplement](../studies/01-belle-ii/supplementary/) documents the separate production environment. The historical import script writes into study directories and is unnecessary for verification.

Log comparisons use relative tolerance 1e-5 and absolute tolerance 1e-7 for kaons and molecules. The CSV tolerance is 1e-6 relative and 1e-7 absolute. Simulation rows use NumPy assert_allclose with absolute tolerance 1e-7 and default relative tolerance. Belle scores and support summaries use relative tolerance 1e-6. See [replay.py](../tools/replay.py) for individual tests and [check_results.py](../tools/check_results.py) for rounding allowances. Optimization and random streams can change across platforms.

## Compile the three papers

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
