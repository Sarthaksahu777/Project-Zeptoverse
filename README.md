# Project Zeptoverse

Three independent studies ask which conclusions about rare decays and electric dipole moments survive changes in statistical assumptions. Each starts with published measurements and examines a different loss of information between a physical model and an observable.

| Research question | Main finding | Paper |
|---|---|---|
| [Belle II](studies/01-belle-ii/) · Can a released response determine reweighting precision? | The fitted truth weights exceed the stated bound of five. The released cell sums leave simulation variance undetermined. | [PDF](studies/01-belle-ii/manuscript/main.pdf) |
| [NA62 and KOTO](studies/02-rare-kaon-decays/) · Can a neutral measurement identify a charged-rate solution? | Under the design assumptions, selecting one of two real solutions is easier than rejecting both when neither holds. | [PDF](studies/02-rare-kaon-decays/manuscript/main.pdf) |
| [Molecular EDMs](studies/03-molecular-edm/) · When can molecules isolate the electron dipole? | Two precise measurements lose electron identifiability when proton and neutron scalar couplings vary independently. | [PDF](studies/03-molecular-edm/manuscript/main.pdf) |

**Research drafts · 30 December 2026.** The studies share no joint fit. None establishes a new particle, an EDM detection or a source-independent mass exclusion.

[Reproduction guide](project-docs/reproduction.md) · [Contributions and prior work](project-docs/overview.md) · [Validation and status](project-docs/status.md)

## Check the reported results

From the repository root on Windows with Python 3.14.5, run the following in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tools/check_results.py
```

The check reads the retained arrays and tests both scan domains, direct crossings, classification and rejection rates, the dipole precision crossover and singularity witnesses. Expect **Distributed result checks passed**. The [replay guide](project-docs/reproduction.md) explains how to rebuild figures, run fresh calculations and compile the papers.

## Navigate the evidence

Each study has a manuscript with LaTeX source, a supplementary guide with a numerical index, analysis code in `src`, products in `data`, paired PDF and PNG figures, literature records and validation logs. Start with the supplement for the connection between a result and its inputs.

[Response and scan supplement](studies/01-belle-ii/supplementary/) · [Kaon supplement](studies/02-rare-kaon-decays/supplementary/) · [Dipole supplement](studies/03-molecular-edm/supplementary/)

The [tools](tools/) operate across studies. [Archive hashes](project-docs/archives.csv) and a [file inventory](project-docs/archive-files.csv) identify the original research records. The repository distributes derived tables, simulations and project code. External workspaces, chain archives, third-party papers and experimental releases stay with their sources. No redistribution rights are implied. No project-wide license has been selected.

## Citation and publication

Cite the individual manuscript title, Project Zeptoverse, draft date and exact Git revision used. Cite the original measurement, software and theory papers for their respective inputs. Author information, persistent identifiers and publication venues are pending. No submission or release was made in this preparation.
