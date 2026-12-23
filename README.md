*Si vous êtes francophone ou parlez français, vous pouvez lire ce guide dans [README.fr.md](README.fr.md)*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25136498.svg)](https://doi.org/10.5281/zenodo.25136498)    [![License](https://img.shields.io/github/license/M0ht3p/ProjectTIGER)](https://github.com/M0ht3p/ProjectTIGER/blob/main/LICENSE)

# Project TIGER (Transcriptomic & Immune Gut Evaluation Reproducible)

Reproducible Python pipeline exploring transcriptomic and immune gene-expression differences between Crohn's disease and control samples using public datasets.

## Research Question & Dataset
- **Dataset:** GSE315737
- **Question:** Which genes or immune pathways differ significantly between Crohn's disease samples and non-IBD/control samples, and how well do those features separate the groups?

## Repository Structure
* `src/config.py` — Project paths and GEO series accession (`GSE315737`).
* `src/01_download_and_clean.py` — Extracts the raw archive, parses `<Scan_Attributes>`, `<NGS_Processing_Attributes>`, and `<Code_Summary>` (`RTS_ID,Count`), and exports `data/processed/GSE315737_sample_metadata.csv` and `data/processed/GSE315737_raw_counts.csv`.
* `src/02_qc_and_normalize.py` — Performs basic sample QC (filtering empty samples) and computes $\log_2(\text{count} + 1)$ values saved to `data/processed/GSE315737_log2_counts.csv`.
* `src/03_differential_expression.py` — Computes probe-level summary statistics (`mean_log2`, `std_log2`, high- vs. low-expression group comparison) and saves `results/GSE315737_top_probes.csv`.
* `src/04_visualize.py` — Generates summary plots in `results/figures/` (`GSE315737_top15_probes`)
* `src/05_annotate_probes.py` — Maps probe identifiers (`RTS_ID`) against `data/annotations/Hs_R_NGS_WTA_v1.0.pkc` to add gene annotations (`SystematicName`, `Accessions`, etc.) and exports `results/GSE315737_top_probes_annotated.csv`.
* `src/06_attach_geo_metadata.py` — Fetches GEO sample titles for `GSM` accessions, parses ileum subject prefixes (`435-2`, `436-21`), segments (`CD45`, `panCK`, `SMA`, `Full ROI`), and non-ileum controls (`No Template Control`, `MsBrain_Control`, `HuPancreas_Control`), and saves `data/processed/GSE315737_sample_metadata_geo.csv`.
* `src/07_compare_ileum_seg.py` — Compares mean `log2` probe expression between `435-2` and `436-21` within a chosen ileum segment (default `CD45`), excluding controls, and saves `results/GSE315737_<SEGMENT>_435-2_vs_436-21.csv`.

## Setup & Usage
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run the CLI wrapper directly
python tiger-cli-wrapper.py --help
python tiger-cli-wrapper.py status
python tiger-cli-wrapper.py list
python tiger-cli-wrapper.py run
python tiger-cli-wrapper.py run --from 5 --to 7
python tiger-cli-wrapper.py step 7 --segment CD45

# Optional: if editable install works in your Python environment, you can run `tiger` directly
# pip install --no-build-isolation --no-deps -e .
# tiger --help
