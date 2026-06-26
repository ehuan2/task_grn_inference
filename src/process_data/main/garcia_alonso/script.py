import anndata as ad
import sys
meta = {
    'resource_dir': './',
}

sys.path.append(meta['resource_dir'])
from helper_data import wrapper_large_perturbation_data

def add_metadata(adata):
    adata.uns['dataset_summary'] = 'Human germ cell from Garcia Alonso'
    adata.uns['dataset_description'] = 'TODO'
    adata.uns['data_reference'] = "TODO"
    adata.uns['data_url'] = 'TODO'
    adata.uns['dataset_id'] = 'garcia_alonso'
    adata.uns['dataset_name'] = 'Garcia Alonso'
    adata.uns['dataset_organism'] = 'human'
    adata.uns['normalization_id'] = 'lognorm'
    return adata


if __name__ == "__main__":
    adata = ad.read_h5ad('../../resources/grn_benchmark/inference_data/garcia_alonso.h5ad')
    
    # replace the var index with gene_symbols if it exists
    print(f'Original var columns: {adata.var.columns}')
    print(f'Original var index: {adata.var.index}')
    
    adata.var.index = adata.var['gene_symbols'] if 'gene_symbols' in adata.var.columns else adata.var.index
    wrapper_large_perturbation_data(
        adata,
        covariates=[], 
        split_func=None,
        qc_perturbation_effect=False,
        add_metadata=add_metadata,
        save_name='garcia_alonso'
    )

    print(f"Unstructured data from garcia_alonso.h5ad: {adata.uns.items()}")
    # print the layers
    print(f"Layers from garcia_alonso.h5ad: {adata.layers.keys()}")

