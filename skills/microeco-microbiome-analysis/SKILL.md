---
name: microeco-microbiome-analysis
description: Analyze microalgae cultivation and soil acidification-amendment microbiome experiments with the official microeco R package. Use for 16S/ITS feature tables, microtable objects, alpha/beta diversity, differential abundance, networks, environmental drivers, machine learning, functional prediction, visualization, and evidence-based conclusions.
---

# microeco Microbiome Analysis

Use this skill for downstream microbiome analysis of microalgae cultivation, soil acidification amendment, or related 16S/ITS/metagenomic experiments with `microeco` (v2.5.x).

## Scope and boundary

- `microeco` is a downstream analysis package. It does not perform raw FASTQ QC, ASV denoising, or taxonomic assignment. Obtain a feature table, taxonomy, optional tree, and metadata from QIIME 2, DADA2, mothur, or another upstream pipeline first.
- The official tutorial is cloned at `references/microeco_tutorial/`; the package source is at `references/microeco/`. The tutorial is written and tested with microeco v2.5.0; the cloned package source is v2.5.1.
- Do not invent functions, arguments, or statistical thresholds. Before using an unfamiliar class or method, verify it in the cloned tutorial Rmd or use `?microtable`, `?trans_alpha`, `?trans_beta`, `?trans_diff`, `?trans_env`, `?trans_network`, `?trans_nullmodel`, `?trans_classifier`, or `?trans_func` in R.
- Correlation, network, and machine-learning results are associations or predictions, not proof of causation. Do not claim causality from a network edge or a Mantel correlation.

## Default workflow

1. Read `references/data-contract.md` and inspect the user's tables. Reconcile sample IDs before any analysis.
2. Read `references/workflow.md` for the official-example code. Start with `microtable$new()` or `file2meco::qiime2meco()`.
3. Preprocess: `tidy_taxonomy()`, remove mitochondria/chloroplast with `filter_pollution()`, run `tidy_dataset()`, optionally `filter_taxa()`, then choose `rarefy_samples()` or `trans_norm`.
4. Explore: `cal_abund()` + `trans_abund`; `cal_alphadiv()` + `trans_alpha`; `cal_betadiv()` + `trans_beta`.
5. Test group differences: `trans_diff` (`wilcox`, `anova`, `KW`, `KW_dunn`, `lefse`, `ancombc2`, `linda`, etc.). Report the chosen method and p-value adjustment.
6. Link environment: `trans_env` (db-RDA/RDA, `cal_ordination_anova()`, `cal_ordination_envfit()`, `cal_mantel()`, `cal_cor()`).
7. Optional: `trans_network`, `trans_nullmodel`, `trans_classifier`, `trans_func`.
8. Write conclusions only from returned result tables/objects; follow `references/conclusions.md`.

## Domain mapping

- **Microalgae cultivation:** group by strain, medium, nutrient regime (N/P starvation), CO2, growth phase/time; include OD750, dry weight, pH, nitrate, ammonium, phosphate, and chlorophyll as environmental variables. Typical questions: community succession across growth phases, strain-specific taxa, and correlation with biomass/pH.
- **Soil acidification amendment:** group by amendment type, dose, and incubation time; include pH, exchangeable Al, CEC, SOC, available P, and base cations. Typical questions: taxa responding to pH/Al, community divergence among amendments, network stability, and assembly processes.
- **Both:** use `trans_env` for drivers and `trans_diff` for biomarkers; interpret against the experimental design and report effect sizes.

## Execution rules

- Work in the user's project directory; write outputs to `results/` with figures (`ggsave`) and tables (`write.table`/`write.csv`).
- Use `set.seed()` and record package versions (`sessionInfo()`), rarefaction depth, filters, and method choices.
- If R/Rscript is unavailable, say so and provide the exact script and installation steps; do not claim the analysis ran.
- For QIIME 2 imports, `file2meco::qiime2meco()` requires feature table, sample metadata, taxonomy, and optional tree/rep_fasta.
- For the official example data, use `data(sample_info_16S)`, `data(otu_table_16S)`, `data(taxonomy_table_16S)`, `data(phylo_tree_16S)`, and `data(env_data_16S)` from `microeco`.

## References

- `references/workflow.md` — complete preprocessing, exploration, analysis, and visualization workflow with official code.
- `references/conclusions.md` — how to turn `microeco` result objects into defensible conclusions and reporting text.
- `references/data-contract.md` — input table requirements and common errors.
- `references/microeco_tutorial/` — full official tutorial Rmd/HTML files.
- `references/microeco/` — package source and help files.
