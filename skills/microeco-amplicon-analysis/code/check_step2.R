e <- new.env()
load('Output/1.Amplicon/Stage2_amplicon_microtable/amplicon_16S_microtable_raw.RData', envir=e)
x <- e$amplicon_16S_microtable_raw
cat('samples', nrow(x$sample_table), 'features', nrow(x$otu_table), '\n')
cat('sample columns:', paste(colnames(x$sample_table), collapse=', '), '\n')
cat('sample sums range:', paste(range(x$sample_sums()), collapse=' - '), '\n')
cat('tax ranks:', paste(colnames(x$tax_table), collapse=', '), '\n')
