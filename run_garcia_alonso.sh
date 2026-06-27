bash src/methods/pearson_corr/run_local.sh \
	--rna resources/extended_data/garcia_alonso.h5ad \
	--tf_all resources/grn_benchmark/prior/tf_all.csv \
	--prediction output/net.h5ad --max_n_links 10000
