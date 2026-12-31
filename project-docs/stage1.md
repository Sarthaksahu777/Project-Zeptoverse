> Historical build record. For current paper versions, checks and licensing see [release provenance](licensing-update.md).

# Stage 1 · Fresh-clone audit

The public baseline was [645fa955981a5fe5ebcfe4b0152830b4e396c1de](https://github.com/Sarthaksahu777/Project-Zeptoverse/commit/645fa955981a5fe5ebcfe4b0152830b4e396c1de). The test used an empty temporary directory, separate HTTPS clones and a new virtual environment per clone. The baseline ran unmodified. Before publication the repeat and final clones received the candidate changes, with the same input data as the public baseline. No archives, original fit workspaces, external PDF downloads or custom drive letters were used by the replay. Pip used its wheel cache. These are independent installations on the same Windows machine, not a cross-platform replication.

## Commands and software

PowerShell commands for a new run follow. Use new output folders each time. The final pre-push checkout used git clone -c core.autocrlf=false to preserve the baseline bytes before applying the changes. The new .gitattributes preserves them on ordinary clones. In the audit the directories were named initial, repeat and final. The follow-up run used ../initial-phase2 and ../repeat-phase2. The corrected Phase I runs used ../repeat-fixed and ../final-phase1.

```powershell
git clone https://github.com/Sarthaksahu777/Project-Zeptoverse.git final
Set-Location final
python -m venv .venv
$py = ".venv/Scripts/python.exe"
& $py -m pip install -r requirements.txt
& $py -m pip check
& $py -m pip freeze
& $py tools/verify_integration.py
& $py tools/check_results.py
& $py tools/replay.py ../final-phase1
& $py phase-ii/replay.py ../final-phase2
& $py tools/check_figures.py ../final-phase1 ../final-phase2
& $py tools/build_preprints.py ../final-build
```

CPython 3.14.5, MiKTeX 25.12, XeLaTeX, Cambria and Calibri. The PDF tools are separate from pip. The dependency check reported no broken requirements. Installed versions from pip freeze follow.

```text
contourpy==1.4.0
cycler==0.12.1
fonttools==4.69.1
kiwisolver==1.5.1
matplotlib==3.11.0
mistune==3.2.1
numpy==2.4.6
packaging==26.4
pillow==13.0.0
pyparsing==3.3.4
pypdf==7.4.2
python-dateutil==4.0.0
scipy==1.18.1
tzdata==2026.6
```

## Failures and fixes

- On the initial checkout Git converted seven LF files to CRLF. The first failing manifest entry was phase-ii/K/counts.csv. Rather than relax the byte checks, the repository now disables automatic text conversion for tracked files. The Phase II input files and their internal manifest retain their original bytes.
- The original default replay printed both “Skipped kaon input replay” and “Skipped Belle archive checks”. Its success covered the molecular calculations and plot generation. An intermediate edit still skipped the kaon stage and had a malformed newline in the unused reader. The corrected reader validates the included numeric matrix with the original SHA-256 before fitting. A new output directory was used for the corrected run.
- The initial bibliography layout gave two underfull lines. Left-aligned references resolved them. MiKTeX printed a local package update reminder. No update or downloaded TeX extension was needed.

## Numerical evidence

| Calculation | Observed result | Evidence and scope |
|---|---|---|
| Belle truth ratios | 44.6446 and 12.7718 | Independent numerical integration at the [rounded mode tuples](../studies/01-belle-ii/supplementary/preprint.md), using [bin edges and SM integrals](../phase-ii/B/inputs.npz). Absolute tolerance 0.00005. |
| Belle search | 37 crossings in 30,000 trials | Recomputed from retained maxima. The two narrow cap tails are 0.00096552 and 0.00221752. |
| Kaon likelihood | 21 categories, fitted charged rate 9.5803 in units of 10⁻¹¹ | [NA62 transcription](../phase-ii/K/counts.csv), matching the digest of the 21 by 8 numerical matrix. Four CSV comparisons passed. |
| Kaon simulations | 250,000 rows matched | At neutral rate 5.9 the rejection fractions are 0.22616 and 0.70640. Cut 111 gives empirical error 0.0207725 and integrated risk 0.02086881 in the separate classification study. |
| Molecular calculations | Five scripts, skin.csv and isotopes.csv | The two-source estimate is −9.95970 ± 8.21069 U. The conditional energy is 197.906 TeV. Rank witness 1.26846%, nominal crossover 3.06749 U. |
| Follow-up studies | Nine scripts, seven matched comparison tables | B/ranks, B/anchor, D/matrix, D/design, D/nuclear, K/final and K/robust. Both runs used the same public inputs. |

The public replay prints “Skipped archive-only Belle scores, response allocations and limits”. It does not repeat the original chains, scan fits, event reconstruction or experimental calibrations. The optional NA62 PDF extraction and private archive route were outside this audit. The [reproduction guide](reproduction.md) specifies the numerical tolerances. A replay checks the encoded model and cannot validate the experimental assumptions.

## Publication and integrity checks

The plot check compares 16 Phase I and 10 Phase II files byte for byte, including supplementary plots. Phase I figures use stored products, with separately regenerated numerical outputs compared where available. Different font or plotting versions may change file bytes.

All three papers were compiled twice in clean build directories. The new running titles, repository links, equations, figures, references, tables, author credit and disclosure were inspected across 4, 4 and 5 rendered pages. The scientific displays, tables and numerical text were compared to the original review edition. The current preprints supersede the presentation recorded in the [historical migration inventory](migration.md). Its hashes refer to the input packages. SHA256SUMS.txt covers the current checkout.

The review covers files intended for public distribution. The [source attribution](provenance.md) and [rights notice](../LICENSE) still apply. No new third-party datasets were added. The public calculations read the existing derived grids and credited category table. Historical acquisition utilities and logs may refer to older workspaces. They are unnecessary for these commands.
