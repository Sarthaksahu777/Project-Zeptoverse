# Project Zeptoverse

**Sarthak Sahu** · Independent researcher

Public research contact [sar2tech@gmail.com](mailto:sar2tech@gmail.com).

Three computational studies of what published measurements and prospective experiments can distinguish when different physical models predict the same observable. **Independent scientific review remains pending.**

## Preprints

| Study | Research question | Current manuscript | Study materials |
|---|---|---|---|
| Belle II | What do truth weights and aggregate simulation data imply for an invisible-decay reinterpretation? | [PDF](studies/01-belle-ii/manuscript/preprint/main.pdf) · [LaTeX](studies/01-belle-ii/manuscript/preprint/) | [Study overview](studies/01-belle-ii/README.md) · [Reviewer ZIP](review-packages/01-belle-review.zip) |
| Rare Kaon Decays | When can neutral counts select an amplitude solution or reject both real branches? | [PDF](studies/02-rare-kaon-decays/manuscript/preprint/main.pdf) · [LaTeX](studies/02-rare-kaon-decays/manuscript/preprint/) | [Study overview](studies/02-rare-kaon-decays/README.md) · [Reviewer ZIP](review-packages/02-kaons-review.zip) |
| Molecular EDM | When can molecular measurements isolate the electron EDM as the assumed response model changes? | [PDF](studies/03-molecular-edm/manuscript/preprint/main.pdf) · [LaTeX](studies/03-molecular-edm/manuscript/preprint/) | [Study overview](studies/03-molecular-edm/README.md) · [Reviewer ZIP](review-packages/03-edm-review.zip) |

Each study overview links calculations, assumptions, validation and focused questions for specialists. The [Phase II reports](phase-ii/README.md) document the follow-up work, including results integrated into the Kaon and EDM papers. The [historical archive](history/README.md) links superseded manuscripts and source at their preserved Git revision.

[Reproduction guide](project-docs/reproduction.md) · [Numerical audit](project-docs/technical-audit.md) · [Review package guide](review-packages/README.md) · [Repository map](project-docs/repository-structure.md)

## Reproduce

Use 64-bit CPython 3.14.5 and PowerShell from a clean checkout. Keep assertions enabled. Each output directory must be new.

~~~powershell
python -m venv .venv
$py = ".venv/Scripts/python.exe"
& $py -m pip install -r requirements.txt
& $py -m pip check
& $py tools/verify_integration.py
& $py tools/verify_packages.py
& $py tools/check_results.py
& $py tools/audit_belle.py
& $py tools/audit_kaons.py
& $py tools/audit_edm.py
~~~

The study checks use separate implementations with shared inputs. To regenerate the public calculations, compare the plots and rebuild the manuscripts, run the following commands. The last command requires XeLaTeX.

~~~powershell
& $py tools/replay.py replay-public
& $py phase-ii/replay.py replay-phase2
& $py tools/check_figures.py replay-public replay-phase2
& $py tools/build_preprints.py replay-preprints
~~~

Public replay covers the truth-weight calculation, stored scan summaries, kaon fit and trials, molecular calculations and follow-up tables. Full Belle mode and response checks require additional inputs. The original posterior chains and scan fits are outside the public replay. See [setup, optional inputs and tolerances](project-docs/reproduction.md) and [scientific limitations](project-docs/limitations.md).

## Authorship and citation

Sarthak Sahu directed the research and is responsible for the interpretation. AI tools assisted with literature exploration, hypothesis development, mathematics, implementation, debugging, simulations, data analysis, figures and manuscript preparation. [Full disclosure](project-docs/AI-use-disclosure.md)

Cite Sarthak Sahu, the individual paper title and the exact Git commit. Cite the original experimental releases separately. See [citation metadata](CITATION.cff), the [MIT License](LICENSE) and [release provenance and external rights](project-docs/licensing-update.md).

[Technical feedback](CONTRIBUTING.md) · [Change record](CHANGELOG.md)
