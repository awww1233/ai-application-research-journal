# microeco 官方示例复现报告

## 一、任务与边界

本项目当前没有真实实验数据，因此本次使用 `microeco` 官方示例数据完成整套扩增子下游分析，并对官方文档结果进行比对。本轮输出只说明**官方示例数据的结果和方法可复现性**，不能当作你未来微藻培养 × 土壤阻酸剂试验的真实结论。

## 二、环境与数据

- **R**：4.6.2
- **microeco**：2.5.0（CRAN 二进制，满足官方 Protocol 的 `>= 2.4.0` 要求）
- **file2meco**：0.9.1（满足 `>= 0.9.0` 要求）
- **Bioconductor**：3.24
- 官方教程与 Protocol 本地克隆位于技能目录 `C:/Users/lenovo/.codex/skills/microeco-amplicon-analysis/references/sources/`。
- 本报告只把 `microeco` 作为下游扩增子分析工具；原始 FASTQ 的质控、去噪和 ASV 推断仍应由 QIIME 2/DADA2 完成。

## 三、实际执行的流程

### 3.1 官方 Protocol 示例数据（QIIME 2 qza）

执行了官方 `microeco_protocol_v1` 的 **Step2–Step15 和 Step19–Step22**：

1. `qiime2meco()` 导入 QIIME 2 特征表、分类表、系统发育树和代表性序列；
2. `tidy_dataset()` 对齐样本与特征；
3. 去除线粒体/叶绿体，过滤低丰度特征，设置因子水平；
4. 运行 `rarefy`、`CLR`、`rclr`、`GMPR`、`CSS`、`TMM`、`RLE`、`TSS`、`DESeq2`、`Wrench` 等标准化；
5. 核心类群、Venn/交集、α 多样性、β 多样性、PERMANOVA、ANOSIM、PERMDISP；
6. ASV/Genus 差异丰度分析、跨方法交集比较、环境因子关联；
7. 随机森林分类、多模型比较和 pH 回归。

官方 Protocol 的 Step16–Step18 是可选的 SparseDOSSA2 模拟基准，不属于常规扩增子分析的必要步骤，本轮未纳入结论。

### 3.2 官方教程包内置数据

使用官方 `microeco` 包内置 `dataset`（90 样本 × 404 特征）及 `sample_info_16S`/`otu_table_16S`/`taxonomy_table_16S`/`phylo_tree_16S` 完成：

- 组成柱状图；
- α 多样性及 Wilcoxon 检验；
- β 多样性 PCoA 与 PERMANOVA；
- LEfSe 差异类群；
- 环境因子相关热图；
- Spearman 共现网络和模块属性。

## 四、与官方文档的比对

### 4.1 教程 `mt_rarefied`：α 多样性与 PERMANOVA

官方文档展示的数值来自 `docs/diversity-based-class.html`；本次运行使用相同的 `sample_info_16S`、`otu_table_16S`、`taxonomy_table_16S`、`phylo_tree_16S` 和 `rarefy_samples(sample.size = 10000)`。

| 指标 | 官方文档 | 本次运行 | 相对差异 | 判断 |
|---|---:|---:|---:|---|
| CW Observed 均值 | 2206 | 2220.47 | 0.66% | 基本一致 |
| CW Chao1 均值 | 4329 | 4380.52 | 1.19% | 基本一致 |
| CW ACE 均值 | 4518 | 4587.64 | 1.54% | 基本一致 |
| CW Shannon 均值 | 6.4 | 6.4050 | 0.08% | 一致（两位小数） |
| CW Simpson 均值 | 0.9899 | 0.98994 | 0.0036% | 一致（四位小数） |
| CW InvSimpson 均值 | 203.4 | 204.02 | 0.30% | 基本一致 |
| PERMANOVA Group R² | 0.2066 | 0.20588 | 0.35% | 基本一致 |
| PERMANOVA Group F | 11.33 | 11.2773 | 0.47% | 基本一致 |
| 成对 PERMANOVA IW vs CW F | 11.68 | 11.6640 | 0.14% | 一致 |
| 成对 PERMANOVA IW vs TW F | 10.76 | 10.7147 | 0.42% | 一致 |
| 成对 PERMANOVA CW vs TW F | 11.52 | 11.4295 | 0.79% | 一致 |

所有 PERMANOVA 的显著性均为 `p = 0.001`。差异主要来自 `microeco` 2.4.0/2.5.0 的随机抽样实现、R 4.6.2 的 RNG 环境和官方文档的四舍五入，不改变结果方向或显著性结论。完整数值见 `tables/tutorial_official_vs_observed_comparison.csv`。

### 4.2 教程 LEfSe：与官方 `Files/res_lefse.csv` 比较

官方文件前 5 个 LEfSe 特征与本次运行前 5 个特征的**集合完全一致**：

- `k__Bacteria|p__Proteobacteria`
- `k__Bacteria|p__Acidobacteria`
- `k__Bacteria|p__Acidobacteria|c__Acidobacteria`
- `k__Bacteria|p__Bacteroidetes`
- `k__Bacteria|p__Proteobacteria|c__Gammaproteobacteria`

LDA 值差异约为 0.003，P 值处于同一数量级；本次结果中 Acidobacteria 与 Acidobacteria class 的先后顺序与官方文件略有交换。整体可判为**结果层面复现**，不是逐像素或逐小数位完全一致。官方文件见 `tutorial/Files/res_lefse.csv`，本次结果见 `tables/tutorial_mt_lefse_resdiff.csv`。

### 4.3 图像与表格检查

所有选定的 PNG 均已成功生成，尺寸和非白像素比例检查显示图像非空；网络图使用 `ggraph` 重新绘制并确认非空。完整协议输出共 230 余个结果文件/图件，已保留在项目工作目录中，摘要目录只复制了关键结果。

## 五、官方示例数据的证据支持结论

### 5.1 教程内置 90 × 404 数据集

- **群落组成存在显著组间差异**：Bray-Curtis PERMANOVA 的 Group 效应为 `R² = 0.233, F = 13.216, p = 0.001`。
- **α 多样性没有显著组间差异**：Shannon 的三组 Wilcoxon 比较 FDR 调整后 `p = 0.467`（三个比较均不显著）。
- **存在多个差异类群**：Genus 水平 LEfSe 保留 65 个显著类群；例如 `Clostridium sensu stricto 13`、`Thiobacillus`、`Sphingomonas` 等在不同组中富集（具体方向见 `tables/tutorial_diff_lefse_genus.csv`）。
- **环境关联显著但只能表述为关联**：760 个“类群—环境因子”检验中，185 个原始 `p < 0.05`，111 个 FDR 调整后 `< 0.05`；最强关联包括 `Haliea` 与 Conductivity（r = 0.801）、`Candidatus Solibacter` 与 TN（r = 0.742）。
- **网络为探索性结果**：Spearman 网络包含 139 个节点、447 条边、16 个模块，平均度 6.432、平均路径长度 2.062、聚类系数 0.540、密度 0.0466、模块度 0.613。该结果支持“群落共现结构可被重建”，不支持因果互动结论。

### 5.2 Protocol 示例数据（农业土壤/根际/内生菌数据）

- **样本与预处理**：90 个样本，导入后 33,079 个特征，过滤后 33,018 个特征；测序深度 26,801–193,925 reads/sample。
- **α 多样性**：Shannon 均值 5.439，范围 1.563–7.241；Coverage 均值 0.986。
- **核心类群**：Bulk soil 437 个、Rhizosphere 386 个、Endophyte 126 个（官方定义的 occurrence 50%、mean relative abundance 0.05%）。
- **β 多样性**：根际样本的 Group 单因素 PERMANOVA `R² = 0.432, F = 3.650, p = 0.001`；双侧 PERMANOVA 中 Fertilization `R² = 0.310, p = 0.001`、Cropping `R² = 0.045, p = 0.034`、交互项 `R² = 0.077, p = 0.034`；PERMDISP `p = 0.734`，未发现离散度差异。
- **差异丰度存在明显方法依赖**：Fertilization 三组 ASV 分析中，10 种方法的唯一显著 ASV 数为 78（ancombc2）到 408（GMPR+Wilcox）不等（ALDEx2_kw 312、ALDEx2_t 199、DESeq2 294、edgeR 262、linda 347、maaslin 267、metagenomeSeq 241、Wrench+Wilcox 390）；Genus 水平 LEfSe 为 71 个显著属，Wilcox 为 74 个，GLMM-beta 为 99 个。该结果支持“多方法对照、报告方法依赖”，不支持把单一方法的全部差异类群直接当作真实生物标志物。
- **环境关联**：507 个差异类群—环境因子检验中，176 个 `p < 0.05`，102 个 FDR 调整后 `< 0.05`；最强关联包括 Rokubacteriales 与 PN（r = −0.806）、Armatimonadales 与 PN（r = 0.780）、Dokdonella 与 SOM（r = 0.753）。这些是关联，不是因果驱动。
- **机器学习**：ASV 水平 Cropping 分类 Accuracy = 70.83%（Kappa 0.417）；Genus 水平 Cropping 为 58.33%（Kappa 0.167），Fertilization 为 91.67%（Kappa 0.875）；pH 回归 RMSE = 0.1512，R² = 0.5052，MAE = 0.1372。分类/回归表现只说明预测能力，不说明特征重要性是机制。

## 六、偏差、警告与限制

- **版本差异**：克隆的 `microeco` 源码为 2.5.1，CRAN 运行版本为 2.5.0；官方教程 README 表示教程以 2.4.0 编写并一般兼容 2.5.0。数值与官方文档的微小差异与该版本/RNG 差异一致。
- **DESeq2/Wrench**：标准化阶段出现 Cook's distance 和部分 NA 系数警告，属于官方示例数据本身的模型诊断，不应忽略；在真实项目中应检查异常样本。
- **maaslin3**：首次三组 `maaslin` 运行时，Windows 临时 PNG 文件名过长导致 `png()` 失败；用短路径并设置 `plot_summary_plot = FALSE, plot_associations = FALSE` 后成功得到结果，分析数据和统计方法未改变。
- **GLMM-beta/LME**：Step14 出现模型警告，说明部分属的混合模型拟合不稳定；这些结果应作为探索性结果，不能单独作为强结论。
- **Step16–Step18**：SparseDOSSA2 模拟基准为可选模块，本轮未完成，不影响主流程结论。
- **图像检查**：本环境无法使用图像查看工具逐张目视检查；已用 PNG 尺寸、文件存在性和非白像素统计检查图像非空，并以官方文档数值/表格做结果级比对。

## 七、对真实微藻 × 土壤阻酸剂项目的应用

当前结果不能替代真实试验。待你提供真实的 16S/ITS 数据后，按同样流程应重点回答：

1. 阻酸剂是否改变 pH、交换性 Al 和微生物群落组成；
2. 微藻接种是否改变群落组成，且活藻与干生物质是否不同；
3. 阻酸剂 × 微藻交互项是否显著；
4. 是否存在剂量响应或时间持续性；
5. 哪些类群与 pH、交换性 Al、CEC、DOC、酶活等变量关联；
6. 机器学习能否基于群落预测处理或土壤指标，以及是否存在批次泄漏。

只有真实设计中有独立重复、析因处理、适当的时间点和外部验证时，才能写“协同/拮抗”或“机制”结论；否则只能写“相关”“与……一致”或“提示”。

## 八、输出文件

- `figures/`：教程与 Protocol 的关键可视化图件；
- `tables/`：α 多样性、PERMANOVA、核心类群、差异丰度、环境相关和机器学习摘要；
- `tables/tutorial_official_vs_observed_comparison.csv`：官方文档数值与本次结果的量化比对；
- `tables/protocol_key_results.csv`：Protocol 示例数据的关键统计结果；
- `tables/protocol_asv_diff_method_counts.csv`：不同差异丰度方法的显著 taxa 数；
- `tables/protocol_ml_summary.csv`：机器学习性能摘要；
- `sessionInfo.txt`、`package_versions.csv`：复现环境记录；
- `run_manifest.csv`：执行步骤和状态。

## 九、关键图件预览

### 9.1 教程内置数据

![组成分析](figures/tutorial_01_composition_phylum.png)

![α 多样性](figures/tutorial_02_alpha_shannon_wilcox.png)

![β 多样性 PCoA](figures/tutorial_03_beta_pcoa_bray.png)

![LEfSe 差异类群](figures/tutorial_04_diff_lefse.png)

![环境因子相关](figures/tutorial_05_env_correlation.png)

![共现网络](figures/tutorial_06_network_ggraph.png)

### 9.2 Protocol 示例数据

![稀释曲线](figures/protocol_01_rarefaction.png)

![PCoA](figures/protocol_02_pcoa_bray.png)

![dbRDA](figures/protocol_03_dbrda.png)

![LEfSe](figures/protocol_04_diff_lefse.png)

![环境相关](figures/protocol_05_env_correlation.png)

![ASV 分类混淆矩阵](figures/protocol_06_ml_asv_confusion.png)

![属水平施肥分类混淆矩阵](figures/protocol_07_ml_genus_fertilization_confusion.png)

![pH 回归特征重要性](figures/protocol_08_ml_ph_importance.png)
