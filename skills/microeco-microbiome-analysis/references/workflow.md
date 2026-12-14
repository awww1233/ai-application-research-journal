# microeco 完整分析工作流

本文件只使用 `references/microeco_tutorial/` 中出现的类、函数和参数示例。官方教程以 microeco v2.5.0 编写；当前克隆的包源码为 v2.5.1。教程没有保证所有参数在所有版本中完全不变，运行前建议在 R 中查看 `?microtable`、`?trans_alpha` 等帮助页。

## 0. 分析边界

`microeco` 做的是**下游分析**：输入是 feature table（ASV/OTU/基因）、taxonomy、可选系统发育树和样本元数据。原始 FASTQ 的质控、去噪、ASV 生成和物种注释应由 DADA2、QIIME 2、mothur 等上游工具完成。

## 1. 载入包与官方示例数据

```r
library(microeco)
library(magrittr)
library(ggplot2)

set.seed(123)
theme_set(theme_bw())

data(sample_info_16S)
data(otu_table_16S)
data(taxonomy_table_16S)
data(phylo_tree_16S)
data(env_data_16S)
```

## 2. 建立 microtable 对象

### 2.1 从 data.frame 建立

```r
mt <- microtable$new(
  sample_table = sample_info_16S,
  otu_table = otu_table_16S,
  tax_table = taxonomy_table_16S,
  phylo_tree = phylo_tree_16S
)
mt
```

要点（教程 `02-basic_class.Rmd`）：

- `otu_table` 必须是 feature × sample；行名是 feature，列名是 sample。
- `sample_table` 的行名是 sample 名，必须与 `otu_table` 列名有交集。
- `tax_table` 的行名必须与 `otu_table` 行名一致。
- `phylo_tree` 可选；使用 UniFrac、Faith PD、betaNTI/betaNRI 时需要。

### 2.2 从 QIIME 2 输出导入

```r
library(file2meco)

# 示例：官方示例文件
abund_file_path <- system.file("extdata", "dada2_table.qza", package = "file2meco")
sample_file_path <- system.file("extdata", "sample-metadata.tsv", package = "file2meco")
taxonomy_file_path <- system.file("extdata", "taxonomy.qza", package = "file2meco")

d1 <- qiime2meco(
  feature_table = abund_file_path,
  sample_table = sample_file_path,
  taxonomy_table = taxonomy_file_path
)
```

实际项目可追加 `phylo_tree`、`rep_fasta`、`auto_tidy = TRUE`，参数名见 `?qiime2meco`。

## 3. 数据预处理

### 3.1 统一分类前缀

```r
taxonomy_table_16S %<>% tidy_taxonomy
```

`tidy_taxonomy()` 会清理 `NA`、`unidentified`、`unknown` 等，并统一门/纲/目/科/属/种前缀。

### 3.2 过滤污染类群与整理数据

```r
mt$filter_pollution(taxa = c("mitochondria", "chloroplast"))
mt$tidy_dataset()
```

### 3.3 过滤低丰度/低出现率特征

```r
test <- clone(mt)
test$filter_taxa(rel_abund = 0.0001, freq = 0.1)
test
```

### 3.4 稀释或归一化

```r
mt_rarefied <- clone(mt)
mt_rarefied$sample_sums() %>% range
mt_rarefied$rarefy_samples(sample.size = 10000)
mt_rarefied$sample_sums() %>% range
```

官方说明：microeco 2.5.0 起 `trans_norm` 的 `replace` 默认是 `FALSE`，即无放回稀释；需要旧行为时显式 `replace = TRUE`。

`trans_norm` 还提供 CLR、RCLR、TSS、GMPR、CSS 等方法：

```r
tmp <- trans_norm$new(dataset = mt)
mt_clr <- tmp$norm(method = "clr")
mt_TSS <- tmp$norm(method = "TSS")
mt_GMPR <- tmp$norm(method = "GMPR")
mt_CSS <- tmp$norm(method = "CSS")
```

选择建议：多样性分析常用稀释；差异丰度分析可根据方法选择 CLR、TSS、GMPR、CSS 等。不要默认“必须稀释”。

## 4. 组成与丰度可视化

```r
mt_rarefied$cal_abund()

t_abund <- trans_abund$new(
  dataset = mt_rarefied,
  taxrank = "Phylum",
  ntaxa = 8,
  groupmean = "Group"
)
t_abund$plot_bar(
  others_color = "grey70",
  facet = "Group",
  xtext_keep = FALSE,
  legend_text_italic = FALSE
)
```

其他官方示例：

```r
t_abund_genus <- trans_abund$new(dataset = mt_rarefied, taxrank = "Genus", ntaxa = 8)
t_abund_genus$plot_bar(bar_full = FALSE, use_alluvium = TRUE, clustering = TRUE,
  xtext_angle = 30, xtext_size = 3, color_values = RColorBrewer::brewer.pal(8, "Set2"))

t_abund_genus$plot_heatmap(facet = "Group", xtext_keep = FALSE, withmargin = FALSE,
  plot_breaks = c(0.01, 0.1, 1, 10))
```

## 5. Alpha 多样性

```r
mt_rarefied$cal_alphadiv(PD = FALSE)

t_alpha <- trans_alpha$new(dataset = mt_rarefied, group = "Group")
t_alpha$cal_diff(method = "KW_dunn")
t_alpha$res_diff
t_alpha$plot_alpha(measure = "Shannon")
```

官方支持的方法包括 `KW`、`KW_dunn`、`wilcox`、`t.test`、`anova`、`lme`、`scheirerRayHare`。多组比较时 `KW_dunn` 可用；两组比较可用 `wilcox` 或 `t.test`；多因素设计可用 `formula`：

```r
t_alpha$cal_diff(method = "anova", formula = "Group+Type")
```

## 6. Beta 多样性与排序

```r
mt_rarefied$cal_betadiv(unifrac = FALSE)

t_beta <- trans_beta$new(dataset = mt_rarefied, group = "Group", measure = "bray")
t_beta$cal_ordination(method = "PCoA")
t_beta$plot_ordination(
  plot_color = "Group",
  plot_shape = "Group",
  plot_type = c("point", "ellipse")
)

t_beta$cal_manova(manova_all = TRUE)
t_beta$res_manova

t_beta$cal_group_distance(within_group = TRUE)
t_beta$cal_group_distance_diff(method = "wilcox")
t_beta$plot_group_distance(add = "mean")
```

官方支持 PCoA、NMDS、PCA、DCA、PLS-DA（教程 `04-Diversity-based_class.Rmd`）。`cal_manova()` 基于 `vegan::adonis2`，可做整体或成对 PERMANOVA：

```r
t_beta$cal_manova(manova_all = FALSE)
t_beta$res_manova
```

## 7. 差异丰度分析

官方强调：不同差异丰度方法可能得到不一致结果，应报告方法并谨慎解释（教程 `05-Model-based_class.Rmd` 引用 Nearing et al. 2022）。

```r
t_diff <- trans_diff$new(
  dataset = mt_rarefied,
  method = "ancombc2",
  group = "Group",
  taxa_level = "OTU",
  filter_thres = 0.01
)
t_diff$plot_diff_bar(
  keep_full_name = TRUE,
  heatmap_cell = "P.adj",
  heatmap_sig = "Significance",
  heatmap_x = "Factors",
  heatmap_y = "Taxa"
)
t_diff$plot_diff_abund(use_number = 1:20, add_sig = TRUE)
```

其他官方示例：

```r
t_diff_lefse <- trans_diff$new(dataset = mt, method = "lefse", group = "Group",
  alpha = 0.01, lefse_subgroup = NULL)
t_diff_lefse$plot_diff_bar(threshold = 4)
t_diff_lefse$plot_diff_abund(use_number = 1:30)

t_diff_wilcox <- trans_diff$new(dataset = mt, method = "wilcox", group = "Group",
  taxa_level = "Genus", filter_thres = 0.001)
t_diff_wilcox$plot_diff_abund()

t_diff_linda <- trans_diff$new(dataset = mt, method = "linda", group = "Group",
  taxa_level = "OTU", filter_thres = 0.001)
t_diff_linda$plot_diff_bar(keep_full_name = TRUE)
```

## 8. 环境因子驱动分析

```r
t_env <- trans_env$new(
  dataset = mt_rarefied,
  add_data = env_data_16S[, 4:11]
)

# 环境变量组间差异
t_env$cal_diff(group = "Group", method = "KW_dunn")
t_env$plot_diff(measure = "pH", add_sig = TRUE)

# db-RDA / RDA
t_env$cal_ordination(method = "dbRDA", use_measure = "bray")
t_env$cal_ordination_anova()
t_env$cal_ordination_envfit()
t_env$plot_ordination(plot_color = "Group")

# Mantel 检验
t_env$cal_mantel(use_measure = "bray")
t_env$res_mantel

# 环境因子与类群相关性
t_env$cal_cor(use_data = "Genus", p_adjust_method = "fdr", p_adjust_type = "Env")
t_env$plot_cor()
```

官方说明：`cal_ordination_anova()` 检查排序模型显著性；`cal_ordination_envfit()` 给出各环境变量的贡献；`cal_mantel(partial_mantel = TRUE)` 可做偏 Mantel。

## 9. 共现网络

```r
t_net <- trans_network$new(
  dataset = mt_rarefied,
  cor_method = "spearman",
  filter_thres = 0.001
)
t_net$cal_network(COR_p_thres = 0.01, COR_cut = 0.7)
t_net$cal_module(method = "cluster_fast_greedy")
t_net$cal_network_attr()
t_net$res_network_attr
t_net$save_network(filepath = "network.gexf")
t_net$plot_network()
```

官方说明：`COR_optimization = TRUE` 可基于 RMT 理论自动选择阈值；`save_network()` 生成可用 Gephi 打开的 `network.gexf`。网络是相关性结构，不等同于因果互作。

## 10. 群落构建与零模型

```r
t_null <- trans_nullmodel$new(
  mt_rarefied,
  filter_thres = 0.0005,
  add_data = env_data_16S
)
t_null$cal_ses_betamntd(runs = 500, abundance.weighted = TRUE, null.model = "taxa.labels")
t_null$cal_rcbray(runs = 1000)
t_null$cal_process(use_betamntd = TRUE)
t_null$res_process
```

官方教程给出的判定规则（`05-Model-based_class.Rmd`）：

- `|βNTI| > 2`：选择作用；`βNTI > 2` 为异质选择，`βNTI < -2` 为同质选择。
- `|RCbray| > 0.95` 视为显著。
- `|βNTI| < 2` 且 `RCbray > +0.95`：扩散限制与漂变共同作用。
- `|βNTI| < 2` 且 `RCbray < -0.95`：均质化扩散。
- `|βNTI| < 2` 且 `|RCbray| < 0.95`：漂变单独作用。

## 11. 机器学习

```r
# 分类示例
t_cls <- trans_classifier$new(
  dataset = mt_rarefied,
  y.response = "Group",
  x.predictors = "Genus"
)
t_cls$cal_split(prop.train = 3/4)
t_cls$set_trainControl()
t_cls$cal_train(method = "rf")
t_cls$cal_predict()
t_cls$plot_confusionMatrix()
t_cls$cal_ROC()
t_cls$plot_ROC()
```

连续变量回归示例（官方教程 `05-Model-based_class.Rmd`）：

```r
t_cls_reg <- trans_classifier$new(dataset = mt_rarefied, y.response = "pH", x.predictors = "Genus")
t_cls_reg$cal_split(prop.train = 3/4)
t_cls_reg$set_trainControl()
t_cls_reg$cal_train()
t_cls_reg$cal_predict()
t_cls_reg$cal_feature_imp()
```

## 12. 功能预测

```r
t_func <- trans_func$new(mt_rarefied)
t_func$cal_func(prok_database = "FAPROTAX")
t_func$cal_func_FR(abundance_weighted = FALSE, perc = FALSE, adj_tax = FALSE)
t_func$plot_func_FR()
```

官方说明：功能预测依赖数据库和分类注释，适合假设生成；不能替代宏基因组、宏转录组或实测功能基因。

## 13. 保存结果与可重复性

```r
# 保存基础表与多样性
mt$save_table(dirpath = "results/basic_files", sep = ",")
mt$save_abund(dirpath = "results/taxa_abund")
mt$save_alphadiv(dirpath = "results/alpha_diversity")
mt$save_betadiv(dirpath = "results/beta_diversity")

# 保存图形
ggsave("results/alpha_shannon.pdf", t_alpha$plot_alpha(measure = "Shannon"), width = 6, height = 5)
ggsave("results/beta_pcoa.pdf", t_beta$plot_ordination(plot_color = "Group"), width = 7, height = 6)

sessionInfo()
```

报告中至少记录：上游流程与版本、特征表过滤阈值、稀释深度或归一化方法、分类数据库版本、Alpha/Beta 指标、PERMANOVA 的 R² 与 p 值、差异丰度方法及 p 校正、环境变量变换、网络相关方法与阈值、零模型运行次数。
