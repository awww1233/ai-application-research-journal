# Evidence-to-conclusion rules

Use this file after the official `microeco` outputs are generated. The goal is to distinguish supported findings from exploratory patterns and to avoid causal or functional overclaiming.

## 1. Evidence hierarchy

| Evidence | Required output | Supported conclusion | Do not claim |
|---|---|---|---|
| Sequencing QC and filtering | sample count, read-depth range, rarefaction plot, filtering thresholds, normalization | data are adequate for the stated analysis, or a limitation is present | “the community is healthy” |
| Alpha diversity | index, group means/medians, test, adjusted p-value, effect direction/size | “Shannon diversity was higher/lower in X than Y” | “the soil is more stable” without independent functional evidence |
| Beta diversity | distance, ordination, PERMANOVA R²/p, PERMDISP result | “community composition differed among groups” and whether dispersion contributed | “treatment caused a specific taxon to increase” from ordination alone |
| Differential abundance | taxon, effect size (log fold change/coefficient), FDR-adjusted p-value, direction, method | “X was enriched/depleted in group Y under method Z” | “X is beneficial/pathogenic/functional” from taxonomy alone |
| Environment association | correlation/Mantel/RDA/dbRDA/CCA statistic, adjusted p-value, variance explained | “community variation was associated with pH/exchangeable Al” | “pH drove the community change” without a manipulative or independent test |
| Network | nodes/edges/modules/network attributes and group-specific networks | “co-occurrence structure was more/less connected” | “X interacts with Y” or “X is a keystone causal driver” |
| Machine learning | split/validation scheme, ROC/PR or regression metrics, confusion matrix, permutation importance | “the model predicted group/response with performance X” | “the important taxa cause the response” |
| Functional prediction | database/method, predicted function, effect size | “FAPROTAX/FUNGuild predicted enrichment of function X” | “the measured function increased” without an assay |

## 2. Mandatory phrasing rules

Use:

- **“associated with”** for correlations, Mantel tests, RDA/dbRDA/CCA, and scatter fits;
- **“differed between”** for alpha/beta diversity and PERMANOVA;
- **“enriched/depleted”** for differential abundance, with effect size and adjustment;
- **“predicted”** for FAPROTAX, FUNGuild, PICRUSt2, or other functional inference;
- **“exploratory”** for co-occurrence networks and feature importance when sample size or replication is limited;
- **“no evidence of a difference”** rather than “no difference” when a test is non-significant and power is limited.

Avoid:

- “proves”, “causes”, “drives”, “improves soil health”, “beneficial microbe”, or “pathogen” unless the design and independent evidence directly support that statement;
- calling PERMANOVA significant without checking dispersion (`cal_betadisper()`);
- calling a taxon a biomarker from one differential method without corroboration;
- reporting raw p-values without the adjustment method;
- interpreting machine-learning feature importance as a mechanism.

## 3. Conclusion template for a soil-acidifier × microalgae project

Write each conclusion in one of four buckets:

### A. Supported by the current data

Example structure:

> “At day X, bacterial community composition differed among the acidifier and microalgae treatments (PERMANOVA: R² = ..., p = ...; PERMDISP: p = ...). Genus A was enriched in the microalgae treatment relative to the control (method: ..., FDR-adjusted p = ..., effect = ...). Shannon diversity was [higher/lower] in ... than in ... (test: ..., p.adj = ...).”

Only include numbers actually exported by the project.

### B. Suggestive but not sufficient for a firm claim

Use when the signal is statistically supported but replication, dispersion, method agreement, or independent validation is limited:

> “The pattern suggests that ...; however, the result was method-dependent / based on a small number of independent batches / accompanied by a dispersion difference, so it should be treated as hypothesis-generating.”

### C. Not supported

Use when the design cannot test the claim or the result is non-significant:

> “The current data did not provide evidence for ... (test, p, sample size).”

### D. Exploratory or predictive

For networks, null models, ML, and functional prediction:

> “Exploratory network analysis showed ...”; “The random-forest model predicted ... with ... performance”; “FAPROTAX predicted ...; this requires direct functional validation.”

## 4. Interaction and dose-response conclusions

- **Interaction**: claim synergy/antagonism only if the treatment design is factorial and the interaction term is tested by an appropriate official method. Report the interaction estimate, confidence interval if available, and adjusted p-value.
- **Dose response**: require at least three dose levels or an explicitly ordinal design; report the trend and effect size. Do not infer a dose response from a single treatment dose.
- **Persistence**: require multiple timepoints with independent replication; state whether the result is within the same experimental unit or across independent batches.
- **Mechanism**: use “consistent with” or “may reflect” only after reporting the measured pH/exchangeable Al/enzyme/function variables; a microbial association alone is not a mechanism.

## 5. Minimum numeric reporting checklist

Every final analysis should report:

- number of samples and number of independent experimental units;
- read-depth range and filtering/normalization;
- alpha-diversity test and adjusted p-value;
- beta-diversity distance, PERMANOVA R²/p, and PERMDISP;
- differential-abundance method, effect size, direction, and FDR;
- environment-association statistic and adjustment;
- network/ML/function definition and validation, if used;
- software versions (`R`, `microeco`, `file2meco`, and analysis packages).

If a required number is missing, the conclusion should be downgraded to “not yet reportable” rather than filled with a guessed value.
