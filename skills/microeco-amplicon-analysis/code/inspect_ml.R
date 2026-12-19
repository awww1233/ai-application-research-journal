suppressPackageStartupMessages(library(microeco))
files <- c('Classification_ASV_model_rf_train_predict.RData','Classification_Genus_Cropping_model_rf_train_predict.RData','Classification_Genus_Fertilization_model_rf_train_predict.RData','Regression_Genus_pH_model_rf_train_predict.RData')
out <- list()
for (f in files) {
  e <- new.env(); load(file.path('Output/1.Amplicon/Stage7_Machine_learning', f), envir=e)
  objname <- ls(e)[1]; obj <- e[[objname]]
  cat('\n###', f, 'object', objname, '\n')
  cat('slots:', paste(ls(obj), collapse=', '), '\n')
  if (!is.null(obj$res_confusion_stats)) { cat('confusion_stats:\n'); print(obj$res_confusion_stats) }
  if (!is.null(obj$res_regression_stats)) { cat('regression_stats:\n'); print(obj$res_regression_stats) }
  cat('confusion table:\n'); print(obj$res_confusion_fit$table)
}
cat('ML_SLOT_INSPECT_OK\n')
