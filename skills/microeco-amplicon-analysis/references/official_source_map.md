# Official source map

All paths below are relative to the skill folder. Read the relevant official file before writing or changing code. Do not infer an API from memory.

| Need | Official local source |
|---|---|
| Install and dependency requirements | `references/sources/protocol/Rcode/Step1_Install_packages.R`; `references/sources/protocol/README.md` |
| QIIME 2 `.qza` import | `references/sources/protocol/Rcode/Step2_Import_amplicon_files.R`; `references/sources/tutorial/08-file2meco.Rmd`; `references/sources/file2meco/man/qiime2meco.Rd` |
| Constructing a `microtable` object | `references/sources/tutorial/02-basic_class.Rmd`; `references/sources/microeco/R/microtable.R` |
| Cleaning, filtering, renaming, factor levels | `references/sources/protocol/Rcode/Step3_Preprocess_microtable.R`; `references/sources/tutorial/02-basic_class.Rmd` |
| Normalization methods | `references/sources/protocol/Rcode/Step4_Normalization.R`; `references/sources/microeco/R/trans_norm.R` |
| Core taxa and Venn/intersection | `references/sources/protocol/Rcode/Step5_Coretaxa_calc.R`; `Step6_Coretaxa_intersection.R`; `references/sources/tutorial/03-Composition-based_class.Rmd` |
| Composition visualization (`trans_abund`) | `references/sources/tutorial/03-Composition-based_class.Rmd` |
| Alpha diversity and tests | `references/sources/protocol/Rcode/Step7_AlphaDiversity_calc.R`; `Step8_AlphaDiversity_diff.R`; `Step9_AlphaDiversity_envcor.R`; `references/sources/tutorial/04-Diversity-based_class.Rmd` |
| Beta diversity, ordination, PERMANOVA, PERMDISP | `references/sources/protocol/Rcode/Step10_BetaDiversity_withoutEnv.R`; `Step11_BetaDiversity_withEnv.R`; `references/sources/tutorial/04-Diversity-based_class.Rmd` |
| Differential abundance | `references/sources/protocol/Rcode/Step12_Diffabund_ASV.R`; `Step13_Diffabund_ASV_comp.R`; `Step14_Diffabund_highlevel.R`; `Step15_Diffabund_Env_correlation.R`; `references/sources/tutorial/05-Model-based_class.Rmd` |
| Differential-method simulation benchmark (optional) | `references/sources/protocol/Rcode/Step16_Diffabund_simulate_data.R`; `Step17_Diffabund_simulate_test.R`; `Step18_Diffabund_simulate_vis.R` |
| Environmental factors, RDA/dbRDA/CCA, Mantel, scatter fits | `references/sources/protocol/Rcode/Step11_BetaDiversity_withEnv.R`; `Step15_Diffabund_Env_correlation.R`; `references/sources/tutorial/06-Explainable_class.Rmd` |
| Machine learning classification/regression | `references/sources/protocol/Rcode/Step19_ML_Classifi_ASV.R`; `Step20_ML_Classifi_Genus.R`; `Step21_ML_Classifi_Genus_mulimodel.R`; `Step22_ML_Regress_Genus.R`; `references/sources/tutorial/05-Model-based_class.Rmd` and `06-Explainable_class.Rmd` |
| Co-occurrence network and network comparison | `references/sources/tutorial/15-Pipeline.Rmd`; `references/sources/tutorial/11-meconetcomp.Rmd`; `references/sources/tutorial/06-Explainable_class.Rmd` |
| Null-model analysis | `references/sources/tutorial/14-Other_examples.Rmd`; `references/sources/tutorial/05-Model-based_class.Rmd` |
| Functional prediction (`trans_func`) | `references/sources/tutorial/15-Pipeline.Rmd`; `references/sources/tutorial/06-Explainable_class.Rmd`; `references/sources/tutorial/09-Otherdata.Rmd` |
| ITS/fungi workflow | `references/sources/tutorial/09-Otherdata.Rmd` |
| Method-chaining and canonical minimal pipeline | `references/sources/tutorial/15-Pipeline.Rmd` |
| Version compatibility and citation | `references/sources/tutorial/README.md`; `references/sources/protocol/README.md`; `references/sources/microeco/DESCRIPTION`; `references/sources/file2meco/DESCRIPTION` |

The official tutorial is a bookdown project. Its source chapters are the `*.Rmd` files in `references/sources/tutorial/`; the rendered HTML is in `references/sources/tutorial/docs/` in the full local clone. Prefer the Rmd source when checking code. The GitHub copy of this skill keeps the Rmd sources, `Files/` result tables, package sources, and the amplicon Protocol example, while omitting the heavy rendered `docs/`, `Images/`, and `basic_files/` directories plus the non-amplicon Protocol inputs. The full local clone remains the primary reference.

The Nature Protocols program is in `references/sources/protocol/Rcode/` and its amplicon example inputs are in `references/sources/protocol/Input/1.Amplicon/`.

For a new project, start from the official code and adapt only the paths and the names of project metadata columns. Do not copy the example's treatment labels (`Cropping`, `Fertilization`, `Compartment`) into a project unless those are the actual column names.
