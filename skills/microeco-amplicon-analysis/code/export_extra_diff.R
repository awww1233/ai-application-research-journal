suppressPackageStartupMessages({library(microeco); library(magrittr)})
outdir <- 'Output/1.Amplicon/Stage6_Diff_abund'
for (nm in c('ALDEx2_kw','DESeq2','edgeR')) {
  f <- file.path(outdir, paste0('ASV_Fertilization_', nm, '.RData'))
  e <- new.env(); load(f, envir=e)
  obj <- e[[ls(e)[1]]]
  df <- obj$res_diff
  write.csv(df, file.path(outdir, paste0('Diff_abund_test_ASV_singlefactor_threegroups_', nm, '.csv')))
  cat(nm, nrow(df), 'rows\n')
}
cat('EXTRA_DIFF_CSV_OK\n')
