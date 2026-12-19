---
name: microeco-amplicon-analysis
description: "Analyze 16S/ITS amplicon microbiome data with the R microeco and file2meco official workflow for microalgae cultivation, soil acidifier/amendment, and soil-microalgae experiments. Use for import, preprocessing, normalization, diversity, composition, differential abundance, environmental associations, networks, machine learning, visualization, and evidence-based conclusions."
---

# microeco Amplicon Analysis

## Scope

Use this skill when a project has **amplicon microbiome data** (16S rRNA gene or ITS) and needs the official `microeco` / `file2meco` downstream workflow, especially for:

- microalgae cultivation experiments with bacterial or fungal community data;
- soil acidifier, liming, biochar, organic amendment, or acid-soil incubation experiments;
- combined microalgae × soil acidifier experiments;
- culture, bulk soil, rhizosphere, biofilm, or other compartment comparisons.

This skill starts from a feature/ASV/OTU table plus taxonomy and sample metadata. It does **not** replace QIIME 2/DADA2 raw-FASTQ processing. If the project only contains microalgae growth curves, medium chemistry, or soil pH/chemistry measurements without an amplicon table, do not force `microeco`; use an appropriate time-series or mixed-model analysis instead.

## Official local sources

The official repositories were cloned into this skill:

| Content | Local path |
|---|---|
| `microeco_tutorial` book and Rmd source | `references/sources/tutorial/` |
| Nature Protocols workflow and R scripts | `references/sources/protocol/` |
| `microeco` R package source | `references/sources/microeco/` |
| `file2meco` R package source | `references/sources/file2meco/` |

Read [references/official_source_map.md](references/official_source_map.md) before coding. For exact API and examples, consult the local official files and, in an R session, the class help pages (for example `?microtable`, `?trans_diff`, `?trans_env`). Do not invent function names, arguments, or analysis steps; if a call is not supported by the local official sources, say so and stop rather than guessing.

## Version contract

- Official Protocol requirement: **R >= 4.4.0**, `microeco >= 2.4.0`, `file2meco >= 0.9.0`.
- Cloned `microeco` package source is version 2.5.1; cloned `file2meco` source is version 1.0.0.
- The tutorial README states it was written and tested with `microeco` 2.4.0 and is generally compatible with 2.5.0. Record the actual installed versions before running a project.

## Project workflow

1. **Define the comparison and metadata.** Identify the treatment columns (for example acidifier, microalgae strain/form/dose, timepoint, replicate, block, soil batch, compartment) and environmental variables. Use [references/project_metadata_soil_microalgae.md](references/project_metadata_soil_microalgae.md) as the project metadata checklist.
2. **Import QIIME 2 results.** Use `file2meco::qiime2meco()` with the QIIME 2 feature table, taxonomy, optional rooted tree, and optional representative FASTA; attach the sample metadata and run `tidy_dataset()`. The official examples are in `references/sources/protocol/Rcode/Step2_Import_amplicon_files.R` and `references/sources/tutorial/08-file2meco.Rmd`.
3. **Preprocess and filter.** Inspect sample sums, remove unwanted taxa (for 16S, the official example removes mitochondria/chloroplast; for ITS, restrict to the intended fungal kingdom as shown in `09-Otherdata.Rmd`), rename features if needed, set factor levels, and save the cleaned `microtable` object. Follow `Step3_Preprocess_microtable.R`.
4. **Choose normalization deliberately.** The official protocol demonstrates `rarefy`, `CLR`, `rclr`, `GMPR`, `CSS`, `TMM`, `RLE`, `TSS`, `DESeq2`, and `Wrench` in `Step4_Normalization.R`. Match the normalization to the downstream method; do not copy the example rarefaction depth without checking `sample_sums()` and rarefaction curves. Record the normalization used for every analysis.
5. **Explore data and composition.** Describe sequencing depth, alpha diversity, composition, and shared/unique taxa. Official examples: `Step5`–`Step11` and tutorial chapters `03-Composition-based_class.Rmd` and `04-Diversity-based_class.Rmd`.
6. **Test group differences.** Use alpha-diversity tests, beta-diversity ordination and PERMANOVA/ANOSIM/PERMDISP, and differential-abundance methods. Use the official method examples in `Step8`, `Step10`, `Step12`–`Step15`, and `tutorial/05-Model-based_class.Rmd`.
7. **Link community variation to soil/culture variables.** Use `trans_env` for correlations, dbRDA/RDA/CCA, Mantel tests, and scatter fits. Official examples: `Step9`, `Step11`, and `Step15`. State associations as associations, not causes.
8. **Add network, null-model, functional, or machine-learning modules only when the design supports them.** Follow the official `trans_network`, `trans_nullmodel`, `trans_func`, and `trans_classifier` examples. For small sample sizes or unreplicated batches, treat networks and feature importance as exploratory.
9. **Visualize and export auditable outputs.** Save the table behind every main figure (CSV/TSV), the R object where useful, and the R session/package versions. Use the official plotting methods and preserve the plotting data.
10. **Write conclusions using the evidence rules.** Follow [references/evidence_to_conclusions.md](references/evidence_to_conclusions.md). A significant pattern is not automatically a mechanism, and machine-learning importance is not a causal effect.

## Input contract

For `microeco`, the essential tables are:

- **Feature table**: features/ASVs/OTUs in rows, samples in columns.
- **Sample table**: sample IDs in the first column (used as row names in the official import example), with treatment/design and soil/culture variables; sample names must agree with feature-table column names or be mapped with `match_table`.
- **Taxonomy table**: feature IDs in rows and taxonomic ranks in columns; run `tidy_dataset()` after changes.
- **Optional**: phylogenetic tree and representative sequences (needed for phylogenetic or sequence-based analyses).

Never edit sample names in only one table. Use `tidy_dataset()` and check that samples and features correspond before every downstream module.

## Soil-acidifier and microalgae design questions

Use the experimental design table to decide the contrast, not the other way around:

- **Acidifier effect**: compare control vs lime/biochar/organic amendment at the same timepoint.
- **Microalgae effect**: compare no-microalgae vs live microalgae or dry biomass; keep live and dry forms separate.
- **Combination/interaction**: test an interaction only when the design is factorial and the chosen model supports an interaction term.
- **Dose response**: use at least three amendment or microalgae doses and test a trend or ordinal contrast; do not infer a dose response from two levels.
- **Time or persistence**: compare timepoints and, when needed, use a repeated-measures or mixed model if the official method supports it.
- **Compartment**: keep algal culture, bulk soil, rhizosphere, and biofilm separate unless a formal comparison is intended.

## Evidence and reporting guardrails

- Always report the normalization, filtering thresholds, transformation, test, adjustment method, sample size, and package versions.
- Report effect sizes with p-values (for example PERMANOVA R², log fold change/coefficient, Mantel r, diversity difference); do not report p-values alone.
- For PERMANOVA, check `cal_betadisper()` and report dispersion; a significant PERMANOVA can reflect dispersion differences.
- For differential abundance, inspect the effect direction and FDR-adjusted significance. When possible, compare more than one method as demonstrated in `Step13_Diffabund_ASV_comp.R`, and treat method-specific taxa as method-dependent until corroborated.
- Use “associated with”, “higher/lower”, or “predicted” unless the design and independent evidence support a causal or functional claim.
- Do not call a taxon a “beneficial microbe”, “pathogen”, or “functional driver” from taxonomy alone.
- Functional databases such as FAPROTAX are **predictions**, not direct measurements.
- Networks are exploratory summaries of co-occurrence; they do not prove interaction or direction.
- Machine-learning ROC/PR, confusion matrices, and feature importance describe prediction, not causation. Check the official split/validation setup before reporting performance.

## Deliverables for an analysis project

At minimum, produce:

1. an input/QC report (sample count, read-depth range, filtering, normalization, taxonomy/kingdom handling);
2. alpha-diversity table and group comparison;
3. beta-diversity ordination, PERMANOVA/ANOSIM, and dispersion results;
4. composition and differential-abundance results with effect sizes and adjusted p-values;
5. environment-association results (correlation, dbRDA/RDA/CCA, Mantel as applicable);
6. optional network/ML/function results clearly labeled as exploratory or predictive;
7. a conclusion section separating **supported findings**, **suggestive findings**, **unsupported claims**, and **next validation experiments**.

For the detailed official workflow, read [references/amplicon_workflow.md](references/amplicon_workflow.md).


## Repository additions (this delivery)

The following folders were added when the skill was published to GitHub Pages
(`awww1233/ai-application-research-journal`):

| Path | Content |
|---|---|
| `code/` | R scripts that were actually executed (tutorial built-in dataset + protocol Step files) |
| `code/protocol_run_Rcode/` | the protocol Step scripts as run in this environment |
| `records/` | `run_manifest.csv`, `package_versions.csv`, `sessionInfo.txt` |
| `results/figures/` | the 14 key figures (tutorial + protocol) |
| `results/tables/` | 24 result tables (alpha diversity, PERMANOVA, differential abundance, environment, ML) |
| `results/README_复现报告.md` | the human-readable reproduction report (Markdown) |
| `REPRODUCTION_REPORT.html` | the self-contained offline report (all figures embedded) |

The online version of the report, with table filtering and click-to-zoom figures,
is published at:

<https://awww1233.github.io/ai-application-research-journal/amplicon/>

Scope reminder: the run above is a **method reproduction on official example
data**. It is not evidence about a real microalgae cultivation × soil acidifier
experiment. The same workflow can be applied to real 16S/ITS data when available.
