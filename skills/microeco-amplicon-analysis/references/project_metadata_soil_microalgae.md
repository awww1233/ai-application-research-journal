# Project metadata for microalgae and soil-acidifier experiments

This is a project-level metadata checklist, not a new `microeco` API. `microeco` accepts any column names in `sample_table`; the names below are recommended for this research theme so that the same design can be reused across experiments. The official Protocol example itself uses `SampleID`, `Group`, `Cropping`, `Fertilization`, `Compartment`, and numeric soil variables such as `pH`, `NO3`, `NH4`, `TN`, `SOM`, `AP`, `AK`, `EC`, `MN`, and `MC` in `Input/1.Amplicon/Sample_info.xlsx`.

## 1. Sample-table rules from the official workflow

- Put the unique sample ID in the first column; the official `Step2` sets row names from that first column.
- Keep sample IDs identical to the feature-table column names, or supply `match_table` to `qiime2meco()`.
- Use one row per sequenced sample. Do not duplicate a sample ID for multiple timepoints; create a new ID with a clear suffix.
- Use numeric columns for pH, exchangeable Al, CEC, organic matter, read depth covariates, growth metrics, and other quantitative variables.
- Use character/factor columns for treatment, microalgae strain, amendment type, timepoint, compartment, block, and batch.
- Set factor levels explicitly when group order matters (the official `Step3` example uses `factor(..., levels = ...)`).
- Keep missing values as `NA`; do not encode missing values as zeros unless zero is the actual measured value.
- Preserve raw metadata and a data dictionary; record units, method, detection limit, and transformation for each variable.

## 2. Recommended design columns

Use only the columns that fit the actual experiment, but keep names stable across projects:

| Column | Type | Purpose / example |
|---|---|---|
| `sample_id` | character | unique sample identifier |
| `treatment` | factor | combined treatment label (for example control, lime, biochar, microalgae, microalgae+lime) |
| `acidifier_type` | factor | lime, dolomite, biochar, organic material, industrial by-product, or none |
| `acidifier_dose` | numeric/factor | applied rate; preserve the original unit in the data dictionary |
| `microalgae_strain` | factor | strain/consortium identifier |
| `microalgae_form` | factor | live culture, dry biomass, supernatant, or none |
| `microalgae_dose` | numeric/factor | inoculum or biomass dose |
| `timepoint` | factor/numeric | incubation or sampling day |
| `replicate` | factor | biological replicate ID |
| `block` | factor | randomized block or experimental batch |
| `soil_batch` | factor | independent soil collection/batch |
| `compartment` | factor | algal culture, bulk soil, rhizosphere, biofilm, or other compartment |
| `cultivation_system` | factor | flask, shaker, photobioreactor, soil incubation, pot, etc. |
| `sequencing_batch` | factor | library preparation or sequencing batch |
| `dna_batch` | factor | DNA extraction batch |

## 3. Recommended response/covariate columns

### Soil and amendment chemistry

`pH`, `pH_method`, `exchangeable_Al`, `exchangeable_acidity`, `CEC`, `base_saturation`, `organic_matter`, `organic_carbon`, `DOC`, `available_P`, `total_N`, `mineral_N`, `EC`, `soil_moisture`, `bulk_density`, `clay`, `silt`, `sand`, `liming_equivalence`, `ash_content`, `fixed_carbon`, `surface_area`, `heavy_metal_flag`, `PAH_flag`.

### Microalgae cultivation and monitoring

`OD680`, `dry_weight`, `chlorophyll_a`, `carotenoid`, `culture_pH`, `temperature`, `light_intensity`, `photoperiod`, `CO2`, `dissolved_O2`, `medium_N`, `medium_P`, `exopolysaccharide`, `IAA`, `contamination_flag`.

### Soil biology and function

`microbial_biomass_C`, `soil_respiration`, `dehydrogenase`, `beta_glucosidase`, `acid_phosphatase`, `alkaline_phosphatase`, `arylsulfatase`, `urease`, `crop_yield`, `root_biomass`, `plant_N`, `plant_P`, `plant_Al`, `research_site`.

These names are only metadata suggestions. `microeco` does not interpret them automatically; pass the relevant column names to `group`, `by_group`, `env_cols`, `formula`, `y.response`, or `x.predictors`. For exact column-index examples, see the official Protocol's `env_cols = 7:19` in `Step11` and `Step15`; in a new project, prefer named columns or verify the indices before running.

## 4. Analysis questions and matching microeco modules

| Research question | Design requirement | Official module/pattern |
|---|---|---|
| Does the acidifier change community composition? | control vs acidifier at the same timepoint | `trans_alpha`, `trans_beta`, `trans_diff` |
| Does microalgae inoculation change the community? | no-microalgae vs microalgae, with live/dry form separated | `trans_alpha`, `trans_beta`, `trans_diff` |
| Is there an acidifier × microalgae interaction? | factorial design with independent replicates | formula-based `trans_alpha` / `trans_diff`; `trans_beta$cal_manova(manova_set = "...")` |
| Is there a dose response? | at least three doses or an ordinal dose variable | `trans_alpha` / `trans_diff` with dose as numeric/ordered factor; inspect trend and effect size |
| Does the effect persist? | multiple timepoints with repeated sampling or independent batches | `by_group = "timepoint"`; `lme`/`glmm_beta` only when the official formula example fits the design |
| Which taxa correlate with pH or exchangeable Al? | numeric environmental variables in `sample_table` | `trans_env`, `cal_cor`, `plot_scatterfit`, RDA/dbRDA/CCA |
| Are community differences linked to soil variables? | env table + beta-diversity table | `Step11_BetaDiversity_withEnv.R` |
| Which taxa predict a treatment or pH? | adequate sample size and independent validation | `trans_classifier` (official examples use `rf`, `svmRadial`, `xgbLinear` etc. in `cal_caretList`) |

## 5. Design cautions

- A treatment label is not a replicate. Keep biological replicates and experimental blocks visible in the sample table.
- Do not pool microalgae culture and soil samples into one group unless the compartment comparison is explicitly part of the question.
- Do not treat repeated measurements from the same pot or flask as independent samples; use the official grouped/paired or mixed-model examples only after checking that the design matches.
- Keep `microalgae_form` separate (live vs dry biomass vs supernatant), because the official experimental literature treats these as different interventions.
- For ITS, use the official fungi chapter; do not apply the 16S Archaea/Bacteria filter.
- If the project has no amplicon table, use this skill only for the metadata/analysis design discussion, not for forcing a microeco workflow.
