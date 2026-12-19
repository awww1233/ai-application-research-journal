e <- new.env(); load('Output/1.Amplicon/Stage2_amplicon_microtable/amplicon_16S_microtable.RData', envir=e)
x <- e$amplicon_16S_microtable
cat('samples', nrow(x$sample_table), 'features', nrow(x$otu_table), '\n')
cat('sample sums range:', paste(range(x$sample_sums()), collapse=' - '), '\n')
cat('tax ranks:', paste(colnames(x$tax_table), collapse=', '), '\n')
print(table(x$sample_table$Compartment))
print(table(x$sample_table$Fertilization))
