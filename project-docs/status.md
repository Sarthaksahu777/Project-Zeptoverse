> Historical record. The [current review edition](overview.md) credits Sarthak Sahu. Earlier authorship and upload status below refer to the original stage.

# Validation and handover · 30 December 2026

Recovered main at a6c789f with an untracked replay driver, no configured remote, curated inputs and unpopulated publication directories. Preserved that history and the original research workspaces. The configured origin is the requested GitHub repository. It was already public and advertised no refs on inspection. No push, visibility change, submission or public release was made. Use `git rev-parse HEAD` to identify the checked-out snapshot.

## Evidence checked

| Check | Outcome and scope |
|---|---|
| Original records | Five ZIP hashes and 643 manifest entries agreed with the unpacked originals and archived members. The rebuilt inventories match the two retained CSVs. |
| Distributed checks | Both scan windows and caps, direct interval, nine calibration rates, posterior histogram normalization, count cut, ten power groups, dipole intercept, precision crossover and two singularity witnesses passed. |
| Archive replay | Both Belle mode weight and score checks, paired counts and row budgets, four variance diagnostics and twelve limits passed. Four kaon CSVs, 250,000 trial rows, two molecular CSVs and numerical logs matched within the documented tolerances. |
| Separate PDF replay | Extracted NA62 rows directly from the two preserved PDFs. The matrix digest, four CSVs and trial array passed. |
| Default replay | Molecules and plots passed without external inputs. Kaon extraction and Belle archive checks were explicitly skipped. |
| Figures and manuscripts | Eight vector plots and eight PNGs matched archive replay byte for byte. Three XeLaTeX builds produced 10, 6 and 7 pages. No missing glyphs or overfull boxes were reported. |
| Provenance | Supplementary indexes match numerical passages and table rows to the original reports. They include identifiers and equation numbers. New displays restate the corresponding derivations. Source matching and selected recalculations do not constitute an independent derivation of every number. |

The [URL audit](links.csv) records HTTP results. Three direct requests returned 403. The [Crossref record](https://api.crossref.org/works/10.1103/ggtk-gkx4) and DataCite records for [146803](https://api.datacite.org/dois/10.17182/hepdata.146803) and [166082](https://api.datacite.org/dois/10.17182/hepdata.166082) resolved. A successful request checks reachability only. The file inventories refer to private archive paths, not downloadable repository paths.

## Publication assessment

- **Belle II** is suitable for technical review as a conditional statistical audit. Confirm the production prior, strength domain and simulation covariance before extrapolating to experimental calibration. The posterior and full toy fits were retained from the original investigation. No independent production rerun is claimed.
- **Rare kaons** is suitable for review as a sensitivity study. The charged reconstruction and design simulations replayed. Missing nuisance correlations, assumed theory inputs and incomplete composite-null calibration constrain interpretation.
- **Molecular EDMs** is suitable for review as a response and conditioning analysis. The reduced numerical model replayed. A physical design recommendation requires isotope-specific matrix elements, uncertainty correlations and realistic measurement yields.

All three papers are unsigned drafts. Author review, contributor attribution, licensing, permission to distribute and venue-specific disclosures remain open. Computational assistance in this preparation included adapting the existing reports to LaTeX, editing exposition, preparing plots and writing verification code. No journal or preprint service was selected.

## Material changes

The original reports remain untouched. Visual review identified a cropped peak in the kaon count plot. Its vertical range now follows the maximum predictive probability. Both kaon figures were checked again using replayed data. Standalone papers use scoped titles, explicit equations, figure captions and selected references. Plotting now accepts retained products without the raw experimental workspaces. The score check omits an unrelated archive-key print. The kaon parser uses a matrix digest in place of a second private CSV. The initial failed scan, prior unit diagnostics and superseded kaon logs are retained for auditing only. See the [replay guide](reproduction.md) for environment boundaries.
