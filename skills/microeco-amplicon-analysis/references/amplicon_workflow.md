# Official microeco amplicon workflow

This reference is a navigation and execution guide built from the cloned official `microeco_tutorial` and `microeco_protocol_v1` repositories. Use the official files for the exact code; the snippets below show the function patterns and the source of each pattern.

## 0. What `microeco` does and does not do

The official Protocol starts from QIIME 2 outputs and focuses on downstream statistical analysis, visualization, network analysis, machine learning, and multi-omics. Raw FASTQ quality control, primer removal, ASV inference, and taxonomy assignment must be produced first with QIIME 2/DADA2 (or another upstream pipeline). After that, use `file2meco::qiime2meco()` to import the feature table, taxonomy, optional tree/representative sequences, and sample metadata.

## 1. Environment and input check

Use the official requirements:

- R >= 4.4.0 for the Nature Protocols workflow.
- `microeco >= 2.4.0`.
- `file2meco >= 0.9.0`.

The official `Step1_Install_packages.R` installs the packages and then tests versions. In a project, record the actual session info before analysis. The cloned package source is `microeco` 2.5.1 and `file2meco` 1.0.0.

Input files:

- QIIME 2 feature table `.qza`, taxonomy `.qza`, optional rooted tree `.qza`, optional representative sequences `.qza`;
- sample metadata (Excel/CSV/TSV/data.frame) with unique sample IDs;
- sample IDs must match the feature-table column names, or use `match_table` as documented in `references/sources/file2meco/man/qiime2meco.Rd`.

## 2. Import with `file2meco`

Official source: `sources/protocol/Rcode/Step2_Import_amplicon_files.R` and `sources/tutorial/08-file2meco.Rmd`.

Official pattern:

```r
library(microeco)
library(file2meco)
library(readxl)

tmp <- "Input/1.Amplicon/QIIME2_qza"

tmp_microtable <- qiime2meco(
  feature_table = file.path(tmp, "feature_table_filter.qza"),
  taxonomy_table = file.path(tmp, "taxonomy.qza"),
  phylo_tree = file.path(tmp, "rooted_tree.qza"),
  rep_fasta = file.path(tmp, "sequences_filter.qza")
)

tmp_sample <- as.data.frame(
  read_excel("Input/1.Amplicon/Sample_info.xlsx", col_names = TRUE),
  stringsAsFactors = FALSE
)
rownames(tmp_sample) <- tmp_sample[, 1]
tmp_microtable$sample_table <- tmp_sample
tmp_microtable$tidy_dataset()
```

The official script also shows importing `sample_table` directly inside `qiime2meco()` and using `match_table` when sample names differ. Follow the help page for `qiime2meco` for the exact argument behavior.

## 3. Clean and tidy the `microtable`

Official source: `sources/protocol/Rcode/Step3_Preprocess_microtable.R` and `sources/tutorial/02-basic_class.Rmd`.

Official pattern:

```r
tmp_microtable <- clone(amplicon_16S_microtable_raw)

# 16S example: retain Archaea and Bacteria
tmp_microtable$tax_table %<>% base::subset(
  Kingdom == "k__Archaea" | Kingdom == "k__Bacteria"
)

# 16S example: remove mitochondria and chloroplast
tmp_microtable$filter_pollution(taxa = c("mitochondria", "chloroplast"))
tmp_microtable$tidy_dataset()

# optional feature naming
tmp_microtable$rename_taxa(newname_prefix = "ASV_")
```

For ITS/fungi, use the official fungi example in `sources/tutorial/09-Otherdata.Rmd` instead of the 16S kingdom filter. After filtering, inspect `tmp_microtable$sample_sums()` and set factor levels explicitly for ordered group labels. The official example also notes that if sequence data were generated in batches, batch correction can be considered (the comment points to ConQuR); decide this before downstream comparisons and document it.

## 4. Normalization

Official source: `sources/protocol/Rcode/Step4_Normalization.R`.

The protocol demonstrates `trans_norm` with `rarefy`, `CLR`, `rclr`, `GMPR`, `CSS`, `TMM`, `RLE`, `TSS`, `DESeq2`, and `Wrench`. The following is an official pattern, not a universal recommendation:

```r
tmp <- trans_norm$new(dataset = tmp_microtable)
amplicon_16S_microtable_rarefy <- tmp$norm(method = "rarefy", sample.size = 20000)
amplicon_16S_microtable_CLR <- tmp$norm(method = "CLR")
```

The `sample.size = 20000` value is specific to the official example, whose sample sums were above 20,000. For a real project, use `sample_sums()` and rarefaction curves to choose and justify a depth, or use an appropriate non-rarefaction method for the downstream test. The official protocol does not declare one normalization universally best; keep the analysis-specific choice explicit.

## 5. Composition, core taxa, and intersections

Official sources: `sources/tutorial/03-Composition-based_class.Rmd`, `sources/protocol/Rcode/Step5_Coretaxa_calc.R`, `Step6_Coretaxa_intersection.R`.

Official composition pattern:

```r
tmp_microtable$cal_abund(rel = TRUE)
t1 <- trans_abund$new(
  dataset = tmp_microtable,
  taxrank = "Phylum",
  ntaxa = 8,
  groupmean = "Group"   # replace with the project group column
)
g1 <- t1$plot_bar(others_color = "grey70", legend_text_italic = FALSE)
```

The tutorial shows bar, alluvial, box, heatmap, line, pie, donut, radar, ternary, and nested bar plots. For shared/unique taxa, the official `trans_venn` example merges samples by a grouping column, computes intersections, and can convert the intersection table back into a `microtable` for composition plotting. Use `trans_venn` as shown in `Step6`/`03-Composition-based_class.Rmd`; do not interpret a Venn diagram alone as a statistical test.

## 6. Alpha diversity

Official sources: `sources/protocol/Rcode/Step7_AlphaDiversity_calc.R`, `Step8_AlphaDiversity_diff.R`, `Step9_AlphaDiversity_envcor.R`.

Official actions:

```r
tmp_microtable$cal_alphadiv()
write.csv(tmp_microtable$alpha_diversity, "AlphaDiv_metrics.csv")

tmp <- trans_alpha$new(
  dataset = tmp_microtable,
  group = "Group"       # replace with the project group column
)
tmp$cal_diff(method = "wilcox", measure = "Shannon")
print(tmp$res_diff)
g1 <- tmp$plot_alpha(measure = "Shannon")
```

The official examples demonstrate `wilcox`, `anova`, `KW_dunn`, `t.test`, `lm`, and `lme` (with `formula`), plus `by_group` and `by_ID` for grouped or paired designs. `trans_rarefy` produces rarefaction curves. Use the methods that match the design and inspect `tmp$res_diff` before plotting.

## 7. Beta diversity

Official sources: `sources/protocol/Rcode/Step10_BetaDiversity_withoutEnv.R` and `Step11_BetaDiversity_withEnv.R`; `sources/tutorial/04-Diversity-based_class.Rmd`.

Official pattern:

```r
tmp_microtable$cal_betadiv(method = "bray", unifrac = TRUE)

t1 <- trans_beta$new(
  dataset = tmp_microtable,
  group = "Group",       # replace with the project group column
  measure = "bray"
)
t1$cal_ordination(method = "PCoA", ncomp = 2)
g1 <- t1$plot_ordination(
  plot_color = "Group",
  plot_shape = "Group",
  plot_type = c("point", "ellipse")
)
```

The official scripts also demonstrate Aitchison distance, Jaccard, weighted/unweighted UniFrac, NMDS, PCA, DCA, within/between-group distances, `cal_manova()`, `cal_anosim()`, and `cal_betadisper()`. For a factorial soil × microalgae design, the official two-way PERMANOVA example is in `Step10` (`manova_set = "Cropping*Fertilization"`); replace those names with the actual design columns. A significant PERMANOVA must be read together with `cal_betadisper()` and an ordination plot.

## 8. Differential abundance

Official sources: `sources/protocol/Rcode/Step12_Diffabund_ASV.R`, `Step13_Diffabund_ASV_comp.R`, `Step14_Diffabund_highlevel.R`, `Step15_Diffabund_Env_correlation.R`; `sources/tutorial/05-Model-based_class.Rmd`.

Official pattern:

```r
tmp <- trans_diff$new(
  dataset = tmp_microtable,
  method = "ancombc2",
  group = "Group",       # replace with the project group column
  taxa_level = "Genus",
  filter_thres = 0.001
)
write.csv(tmp$res_diff, "Diff_abund_ancombc2.csv")
tmp$plot_diff_bar(...)
tmp$plot_diff_abund(...)
```

The protocol demonstrates `metastat`, `metagenomeSeq`, `ALDEx2_t`, `ALDEx2_kw`, `DESeq2`, `edgeR`, `ancombc2`, `linda`, `maaslin`, `wilcox` (including after GMPR/Wrench normalization), `lefse`, `anova`, `KW_dunn`, `rf`, `lm`, `lme`, and `glmm_beta`. Method support and valid formulas differ; read `?trans_diff` and compare with the exact official script before using a method. The official `Step13` compares significant taxa across methods with `trans_venn`; report method agreement and method-specific findings separately.

## 9. Environmental associations

Official sources: `Step9`, `Step11`, `Step15`, and `sources/tutorial/06-Explainable_class.Rmd`.

Official patterns:

```r
t1 <- trans_env$new(
  dataset = tmp_microtable,
  env_cols = env_cols,       # integer column indices or names in sample_table
  standardize = TRUE
)
t1$cal_cor(
  use_data = "Genus",
  p_adjust_method = "fdr"
)
t1$plot_cor()

t1$cal_ordination(method = "dbRDA", use_measure = "bray")
t1$cal_ordination_anova()
t1$cal_ordination_envfit()
t1$plot_ordination(plot_color = "Group", plot_shape = "Group")

t1$cal_mantel(use_measure = "bray")
print(t1$res_mantel)
```

The tutorial also demonstrates RDA, CCA, `plot_scatterfit`, `res_ordination_terms`, `res_ordination_axis`, and Mantel plots. These outputs describe associations and variance partitioning; do not write causal claims from them.

## 10. Network analysis

Official sources: `sources/tutorial/15-Pipeline.Rmd`, `sources/tutorial/11-meconetcomp.Rmd`, `sources/tutorial/06-Explainable_class.Rmd`.

Official pipeline pattern:

```r
t1 <- trans_network$new(
  dataset = tmp_microtable,
  cor_method = "spearman",
  filter_thres = 0.001
)
t1$cal_network(COR_p_thres = 0.05, COR_cut = 0.6)
t1$cal_module()
t1$cal_network_attr()
t1$get_node_table()
t1$get_edge_table()
t1$plot_network()
```

The official network-comparison tutorial (`11-meconetcomp.Rmd`) clones the dataset, subsets groups, computes networks separately, and compares network modules, node/edge properties, and intersections. Network results are exploratory co-occurrence summaries; with small sample sizes or few independent batches they are unstable.

## 11. Machine learning

Official sources: `Step19`–`Step22` and `sources/tutorial/05-Model-based_class.Rmd`, `06-Explainable_class.Rmd`.

Official classification/regression pattern:

```r
t1 <- trans_classifier$new(
  dataset = tmp_microtable,
  y.response = "Group",      # classification example
  x.predictors = "Genus"
)
t1$cal_split(prop.train = 3/4)
t1$set_trainControl()
t1$cal_train(method = "rf")
t1$cal_predict()
t1$cal_ROC(input = "pred")
t1$plot_ROC()
t1$plot_confusionMatrix()
t1$cal_feature_imp(rf_feature_sig = TRUE)
```

The official regression example uses a continuous response (`y.response = "pH"`) in `Step22_ML_Regress_Genus.R`. For soil acidifier projects, a continuous soil variable can be used as `y.response` only if it is a numeric column in `sample_table`; verify the help page for `trans_classifier`. Performance and feature importance are predictions/associations, not causal mechanisms. The official example uses `cal_split(prop.train = 3/4)`; with batch, block, or repeated-measure structure, verify whether this random split is appropriate and avoid leakage across independent experimental units.

## 12. Optional modules

- **Functional prediction**: `trans_func$new(dataset)` then `cal_func(prok_database = "FAPROTAX")` and `cal_func_FR(...)`; see `15-Pipeline.Rmd`. For fungi, see `09-Otherdata.Rmd` for FungalTraits/FUNGuild options. Functional profiles are predictions.
- **Null-model analysis**: see `14-Other_examples.Rmd` for `trans_nullmodel` and `cal_ses_betampd`.
- **Differential-method benchmarking**: `Step16`–`Step18` simulate communities and compare power/FDR; use only as an optional method benchmark, not as a substitute for real experimental replication.

## 13. Official protocol step-to-script map

| Protocol step | Main purpose | Official script |
|---|---|---|
| 1 | Install and verify packages | `Step1_Install_packages.R` |
| 2 | Import QIIME 2 amplicon data | `Step2_Import_amplicon_files.R` |
| 3 | Clean and tidy `microtable` | `Step3_Preprocess_microtable.R` |
| 4 | Normalization | `Step4_Normalization.R` |
| 5–6 | Core taxa and intersections | `Step5_Coretaxa_calc.R`, `Step6_Coretaxa_intersection.R` |
| 7–9 | Alpha diversity and environment correlation | `Step7`, `Step8`, `Step9` |
| 10–11 | Beta diversity, PERMANOVA, ordination, Mantel | `Step10`, `Step11` |
| 12–15 | Differential abundance and environment links | `Step12`, `Step13`, `Step14`, `Step15` |
| 16–18 | Optional differential-method simulation | `Step16`, `Step17`, `Step18` |
| 19–22 | Machine learning classification and regression | `Step19`, `Step20`, `Step21`, `Step22` |

Always verify the current function help and the official code before running a project. The tutorial README explicitly recommends searching by class name (for example `?microtable`), not by an individual internal method, when looking up help.
