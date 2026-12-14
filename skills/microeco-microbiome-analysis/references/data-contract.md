# 数据契约：microeco 输入要求

本文件依据官方教程 `references/microeco_tutorial/02-basic_class.Rmd`、`04-Diversity-based_class.Rmd` 和 `08-file2meco.Rmd` 整理。

## 1. 四类核心输入

`microtable` 至少需要 `otu_table`，其他表可选但强烈建议提供。

| 对象 | 方向/格式 | 行名 | 列名 | 说明 |
|---|---|---|---|---|
| `otu_table` | feature × sample 的 `data.frame` | ASV/OTU/基因名 | 样本名 | 数值型丰度表；列名必须与 `sample_table` 行名有交集 |
| `sample_table` | sample × variable 的 `data.frame` | 样本名 | 分组、时间、处理、环境变量等 | 分组列如 `Group`、`Treatment`、`Time`、`Strain`、`Stage` |
| `tax_table` | feature × taxonomic rank 的 `data.frame` | 与 `otu_table` 行名一致 | `Kingdom`、`Phylum`、`Class`、`Order`、`Family`、`Genus`、`Species` 等 | 先用 `tidy_taxonomy()` 统一前缀 |
| `phylo_tree` | `ape::read.tree()` 读入的 Newick 树 | tip labels 与 feature 名一致 | — | 用于 UniFrac、Faith PD、betaNTI/betaNRI 等系统发育分析 |
| `env_data` | sample × variable 的 `data.frame` | 样本名 | pH、交换性 Al、CEC、SOC、OD750、生物量等 | 可并入 `sample_table`，或通过 `trans_env$new(add_data = ...)` 提供 |

## 2. 样本名与特征名

- `sample_table` 的行名必须是样本名；`otu_table` 的列名是样本名。
- `otu_table` 的行名是特征名；`tax_table` 的行名必须与 `otu_table` 行名一致。
- 不建议使用纯数字作为样本名，避免排序和匹配混乱。
- 合并不同来源的表之前，先检查样本名是否完全一致、是否有重复、是否有前后空格。

## 3. 官方示例数据

```r
library(microeco)
data(sample_info_16S)
data(otu_table_16S)
data(taxonomy_table_16S)
data(phylo_tree_16S)
data(env_data_16S)
```

官方示例来自中国内陆湿地（IW）、沿海湿地（CW）和青藏高原湿地（TW）的 16S rRNA 基因 MiSeq 数据；`sample_info_16S` 含 `SampleID`、`Group`、`Type`、`Saline`，环境因子单独在 `env_data_16S`。

## 4. QIIME 2 输入

`file2meco` 包提供 `qiime2meco()`：

```r
library(file2meco)

# 示例：使用包内示例文件
abund_file_path <- system.file("extdata", "dada2_table.qza", package = "file2meco")
sample_file_path <- system.file("extdata", "sample-metadata.tsv", package = "file2meco")
taxonomy_file_path <- system.file("extdata", "taxonomy.qza", package = "file2meco")

d1 <- qiime2meco(
  feature_table = abund_file_path,
  sample_table = sample_file_path,
  taxonomy_table = taxonomy_file_path
)
```

实际项目里把路径换成自己的 `.qza`、`.tsv` 文件，并可按需追加 `phylo_tree`、`rep_fasta` 和 `auto_tidy = TRUE`。

## 5. 常见错误

- `sample_table` 行名与 `otu_table` 列名不一致，`tidy_dataset()` 后样本被全部过滤。
- `tax_table` 没有统一前缀（如 `D_1__`、`p__`、`Phylum` 混用），导致 `plot_bar()`、`plot_diff_cladogram()` 等失败；先运行 `tidy_taxonomy()`。
- 分类表中混有 `mitochondria`、`chloroplast`，需先 `filter_pollution(taxa = c("mitochondria", "chloroplast"))`。
- 修改 `sample_table` 或 `tax_table` 后忘记重新 `tidy_dataset()`。
- 需要完整备份 R6 对象时使用 `clone(mt)`，不要直接赋值 `mt2 <- mt`。
- 需要保存到本地时使用 `saveRDS()`/`save()`，不要只依赖工作环境。

## 6. 微藻培养与土壤阻酸剂实验的元数据建议

微藻培养：

- `SampleID`、`Strain`、`Medium`、`Nutrient`（如 N/P starvation）、`CO2`、`Stage`/`Time`、`Replicate`
- 环境变量：`OD750`、`DryWeight`、`pH`、`Nitrate`、`Ammonium`、`Phosphate`、`Chlorophyll`

土壤阻酸剂：

- `SampleID`、`Amendment`（石灰/生物炭/碱性矿物/微藻形态）、`Dose`、`Time`、`SoilType`、`Replicate`
- 环境变量：`pH`、`ExchangeableAl`、`CEC`、`SOC`、`AvailableP`、`BaseCations`

环境变量建议保留原始单位和列名，后续在图中标注清楚。
