# read the unstructured data from all h5ad files in given directory
import scanpy as sc
import os

# directory = "resources/grn_benchmark/inference_data"  # specify the directory containing h5ad files
directory = "output"  # specify the directory containing h5ad files
h5ad_files = [f for f in os.listdir(directory) if f.endswith('.h5ad')]
for h5ad_file in h5ad_files:
    adata = sc.read_h5ad(f"{directory}/{h5ad_file}")
    print(f'Unstructured data from {h5ad_file}: {adata.uns.items()}')
