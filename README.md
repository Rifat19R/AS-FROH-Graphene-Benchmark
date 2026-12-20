# Anchor-only field extrapolation of valence eigenvalues in AB bilayer graphene

Supporting code and processed benchmark data for the retrospective study by Md. Rifat Khandaker, Rajib Nandee and Mohammad Asaduzzaman Chowdhury.

## Scope

The study estimates the first eight Kohn–Sham eigenvalues at +0.20 V/Å using two DFT anchors at 0 and −0.05 V/Å. AS-FROH is a study-specific reduced-Hamiltonian predictor. Q2 is a post hoc, symmetry-informed comparator, defined after target inspection. This is not prospective or blind validation.

| Predictor | Mean per-k RMSE (meV), Fermi-referenced |
|---|---:|
| Zero-field persistence (B0) | 4.87 |
| Negative-field persistence (Bnear, historical label) | 4.62 |
| Linear eigenvalue extrapolation (B6) | 5.88 |
| AS-FROH | 3.27 |
| Q2 | 1.39 |

Q2 is lower at 306 of 308 valid points and in 36 of 37 symmetry groups. Neither method is reliable at K/K′. Sixteen negative-field anchor wavefunction files were empty and excluded from predictor scoring. No algorithmic novelty, AS-FROH superiority over Q2, computational speed-up, or general field-transferability is established.

## Reproduce the processed-data results

Use Python 3.12 in a clean virtual environment. The pinned NumPy and Matplotlib requirements are those used to test this portable package; the original DFT and inference environment was different.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/verify_processed.py
python -m tests.test_predictor
python scripts/reproduce_comparison_figures.py
python scripts/reproduce_sensitivity_figure.py
python scripts/reproduce_shift_figure.py
```

Generated figures are written to `generated/`. Figures 1, 2, 4, 5 and 6 can be redrawn using the deposited scores and sensitivity records. Figure 3 is retained as the original plot; its regeneration requires the separately retained original k-coordinate array. The shift figure is a new drawing using the original numerical values, not a pixel-identical export.

## Repository contents

- `src/asfroh.py`: extracted numerical kernel; accepts aligned anchor coefficient matrices and anchor eigenvalues.
- `tests/`: five synthetic numerical tests (not independent physical validation).
- `data/`: unchanged selected CSV, JSON, NPY and NPZ records from the original evidence archive; see [data dictionary](data/README.md).
- `scripts/`: portable processed-score checks and figure-generation scripts.
- `figures/`: publication-related plots, in PNG and PDF.
- `provenance/`: field and geometry evidence, source mapping, limits and file checksums.

## Reproducibility boundary

The repository does not contain raw QE wavefunctions, original anchor/target eigenvalue arrays, or complete QE input/output files. It supports checking statistics already computed and synthetic testing of the numerical kernel. It does **not** independently reproduce the reference DFT calculations, wavefunction-based inference on the original system, or the original full validation pipeline. Original input/output and wavefunction files are retained separately by the authors, subject to redistribution rights. Finite-field convergence remains untested. See [provenance](provenance/README.md) for interpretation and data origin.

## Citation

Use the author and title metadata in `CITATION.cff`. Add the actual ChemRxiv and archival DOI after they are assigned. No DOI has been inserted in advance.


## Licence

Author-owned source code in `src/`, `scripts/` and `tests/` is licensed under the [MIT License](LICENSE). Author-owned processed datasets, figures and research documentation are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-DATA). Please cite the associated research when reusing these materials.

Third-party software, publications, pseudopotentials and any third-party material embedded in the records retain their original rights and are not relicensed by this repository.
