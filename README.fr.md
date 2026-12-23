[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25136498.svg)](https://doi.org/10.5281/zenodo.25136498)    [![License](https://img.shields.io/github/license/M0ht3p/ProjectTIGER)](https://github.com/M0ht3p/ProjectTIGER/blob/main/LICENSE)

# Project TIGER (Transcriptomic & Immune Gut Evaluation Reproducible)

Pipeline Python reproductible explorant les différences d'expression génique transcriptomique et immunitaire entre des échantillons atteints de la maladie de Crohn et des échantillons témoins à partir de jeux de données publics.

## Question de recherche et jeu de données
- **Jeu de données :** GSE315737
- **Question :** Quels gènes ou voies immunitaires diffèrent significativement entre les échantillons de maladie de Crohn et les échantillons non-MICI / témoins, et dans quelle mesure ces caractéristiques permettent-elles de séparer les groupes ?

## Structure du dépôt
* `src/config.py` — Chemins du projet et identifiant de série GEO (`GSE315737`).
* `src/01_download_and_clean.py` — Extrait l'archive brute, analyse `<Scan_Attributes>`, `<NGS_Processing_Attributes>` et `<Code_Summary>` (`RTS_ID,Count`), puis exporte `data/processed/GSE315737_sample_metadata.csv` et `data/processed/GSE315737_raw_counts.csv`.
* `src/02_qc_and_normalize.py` — Effectue un contrôle qualité (QC) de base des échantillons (filtrage des échantillons vides) et calcule les valeurs $\log_2(\text{count} + 1)$ enregistrées dans `data/processed/GSE315737_log2_counts.csv`.
* `src/03_differential_expression.py` — Calcule les statistiques descriptives au niveau des sondes (`mean_log2`, `std_log2`, comparaison des groupes à expression élevée vs faible) et enregistre `results/GSE315737_top_probes.csv`.
* `src/04_visualize.py` — Génère des graphiques récapitulatifs dans `results/figures/` (`GSE315737_top15_probes`)
* `src/05_annotate_probes.py` — Associe les identifiants de sondes (`RTS_ID`) à `data/annotations/Hs_R_NGS_WTA_v1.0.pkc` pour ajouter les annotations de gènes (`SystematicName`, `Accessions`, etc.) et exporte `results/GSE315737_top_probes_annotated.csv`.
* `src/06_attach_geo_metadata.py` — Récupère les titres d'échantillons GEO pour les identifiants `GSM`, identifie les préfixes d'iléon (`435-2`, `436-21`), les segments (`CD45`, `panCK`, `SMA`, `Full ROI`) et les contrôles hors iléon (`No Template Control`, `MsBrain_Control`, `HuPancreas_Control`), et enregistre `data/processed/GSE315737_sample_metadata_geo.csv`.
* `src/07_compare_ileum_segment.py` — Compare l'expression moyenne en `log2` des sondes entre `435-2` et `436-21` à l'intérieur d'un même segment d'iléon (`CD45` par défaut), hors contrôles, et enregistre `results/GSE315737_<SEGMENT>_435-2_vs_436-21.csv`.

## Installation et utilisation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Utiliser directement le wrapper CLI
python tiger-cli-wrapper.py --help
python tiger-cli-wrapper.py status
python tiger-cli-wrapper.py list
python tiger-cli-wrapper.py run
python tiger-cli-wrapper.py run --from 5 --to 7
python tiger-cli-wrapper.py step 7 --segment CD45

# Optionnel : si l'installation modifiable fonctionne dans votre environnement Python, vous pouvez utiliser `tiger` directement
# pip install --no-build-isolation --no-deps -e .
# tiger --help
