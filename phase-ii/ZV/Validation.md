# Reproduction and validation

## Preserved baseline

The [Phase I repository](https://github.com/Sarthaksahu777/Project-Zeptoverse/tree/01f77fbdbfac6633b34426012bde9c99127228ec) remained on main at 01f77fbdbfac6633b34426012bde9c99127228ec. All five archives, 643 manifest entries and the 123 distributed snapshot checksums passed. The distributed numerical checks passed. The [archive hashes](archives.csv) and [file index](archive-files.csv) identify the original inputs. The old Belle audit, follow-up and closure are successive records. Use the closure for corrected scan and fixed-mass results. The early kaon and prior-unit diagnostics are retained in Phase I as historical checks. The original reports remain in ZV_Study1_closure, ZV_Studies23/K and ZV_Studies23/D. No original file was used as a Phase II output.

## Run the calculations

Extract to a new directory. In PowerShell at its root, use CPython 3.14.5 on 64-bit Windows, the tested interpreter. Install the pinned [requirements](../requirements.txt). Keep assertions enabled.

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe replay.py rerun

The destination must be new. Only B/inputs.npz and K/counts.csv are copied as numerical inputs. D uses coefficients in its scripts. No network, Monte Carlo seeds, GPU or third-party fit workspace is needed. The numerical designs use deterministic Poisson integration and optimization. LP and SVD results can vary with solver, BLAS, tolerance and platform. Calculations can take several minutes. Python, package versions and steps are specified in [replay.py](../replay.py). To rebuild the combined HTML run Python on render.py from the package root. Pass the full path of a Chrome executable as the optional first argument to print the PDF. The HTML links to local evidence files and the PDF retains external and section links. The optional [scale script](../D/scale.py) reads the matrix produced by response.py.

The fresh replay passed the seven comparison tables B/ranks, B/anchor, D/matrix, D/design, D/nuclear, K/final and K/robust at relative tolerance 10⁻⁶ and absolute tolerance 10⁻⁸. The package includes run logs beside each script. The logs in ZV are the independent numerical checks. The PDF and PNG graphics come from [plots.py](plots.py). To verify distributed bytes run the following in the extracted directory.

    python verify.py

## Inputs, assumptions and checks

- **K.** counts.csv is the Phase I transcription of public NA62 tables. The study reports the table identifiers. Only the aggregate counts, reference yields and background enter the Phase II calculation. x0 is the earlier category fit. Fixed alternative y = 5.9, nominal cutoff α = 0.05. The dual optimization uses decreasing smoothing from 0.1 to 0.00001, two support points, bounded numerical search and a final unsmoothed bound. The null parameters in the verification span all real t. Fractional rejection entries define probabilities, with zero rejection outside the stored count box. The power envelopes concern tests designed in advance. The tiny gaps measure numerical optimization slack, not physics or statistical uncertainty.
- **K validation.** design.py supplies bounds.csv, stress.csv, unprefixed NPZ and power-prefixed CSV files for the initial optimized search. Use final.csv, sensitivity.csv, test-prefixed NPZ and curve-prefixed CSV after block refinement. The six-case calculation uses robust.csv and robust-prefixed NPZ. [crosscheck.py](crosscheck.py) uses rounded independent rate constants, alternative matrix constructions and direct SciPy probabilities. [validate.py](validate.py) uses PMF recursion and the explicit two-point upper bounds, checking all six size curves over retained grid points. It omits grid points only where at least one marginal probability below the count ceiling is ≤10⁻¹⁴. All four robust bounds were reproduced to better than 10⁻⁹ in the overlap calculation. Analytical interpolation margins are in the pad column. This is a numerical check rather than machine-verified real arithmetic.
- **D.** matrix.csv columns give charge, mass, ratio, three scalar-model columns and both potential and hybrid dipole columns. design.csv spans measurement correlations, Yb SD and unmatched Ba shifts. Eqs. B7 and B8, the phase conventions and intervening assumptions are in the report. The alternative ratio calculation uses published frequency coefficients. The different density model is solved on a shared adaptive radial integrator with a finer independent quadrature grid. Convergence of integration does not validate nuclear dynamics.
- **B.** The original closure path passed to extract.py is needed only to regenerate inputs.npz. In a scratch copy run Python with bytecode disabled and argument E:/ZV_Study1_closure. The snapshot contains support from repo/models/knunu_model_bkx.json, bin edges, SM integrals and selected line values. The matched-anchor example uses constructed nonnegative diagonal entries, not measured errors. Analytic continuation proves an exact functional statement. Finite singular-value thresholds are diagnostics only.
- **Literature.** search.py, chain.py, papers.py and index.py are retrieval records, separate from the numerical workflow. For a new search use a separate working copy with an empty cache directory, internet access and pdftotext. Do not overwrite the date-specific ledgers. Provider metadata can change. The local cache and original source PDFs are excluded from the package.

## Failed attempts and corrections

1. An initial aggregate-count prototype selected momentum columns from the historical CSV. Its sum was inconsistent with 84 observed candidates. The corrected code selects zero-based columns 3, 4 and 6 and checks all three totals before inference. Early results were quarantined in the local cache. A dense primal LP was also slow. The final search uses positive-part dual smoothing, blockwise LP refinement and separate bounds.
2. A two-location rule controlled the selected null points but overshot 5% elsewhere. For e = 4, f = 1 its unscaled grid peak was about 5.88%. Global scaling reduced achievable power to 69.75%. The refined feasible rule reaches 82.07%. The first global-scaling results remain in bounds.csv. The small gap originally desired was treated as an optimization goal, not an assumption.
3. An early six-case block fit did not pass the final combined bound check in the highest exposure case. That trial produced no accepted four-case table. The final fit uses two stressed dual points and an extra numerical margin below 5%. Direct independent checks passed. The earlier failed check alone cannot identify its exact cause.
4. Solving molecular normal equations gave a weight discrepancy of 6.8 × 10⁻⁶ in an ill-conditioned stress. The alternative check now solves the whitened rectangular system by least squares. Direct contrast and alternative solutions agreed within the retained tolerance. The reduced finite-nucleus model omits many-body correlations.
5. Some publisher pages or metadata endpoints rejected requests. Naive forward searches with arXiv strings returned unrelated records. The index instead uses INSPIRE record identifiers and separate DOI lookups, with DataCite for Zenodo. It is a search aid, not a claim that every indexed document was examined.

## Closure

This local package is separate from publication drafts. It contains no fresh event data or unrestricted global fits. The authors of the external measurements and theories retain attribution. No submission, release or repository integration is implied.
