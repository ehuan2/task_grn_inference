# read the unstructured data from all h5ad files in given directory
import scanpy as sc
import os

# directory = "resources/grn_benchmark/inference_data"  # specify the directory containing h5ad files
directory = "output"  # specify the directory containing h5ad files
h5ad_files = [f for f in os.listdir(directory) if f.endswith('.h5ad')]
for h5ad_file in h5ad_files:
    adata = sc.read_h5ad(f"{directory}/{h5ad_file}")
    print(f'Unstructured data from {h5ad_file}: {adata.uns.items()}')

is_grn_file = True
limit = 1000

if is_grn_file:
    grn = adata.uns['prediction']

    # print to a tsv file where we have:
    # TF  Target  Regulation
    tsv_file = f"{directory}/{h5ad_file.replace('.h5ad', '_grn.tsv')}"
    with open(tsv_file, 'w') as f:
        f.write("TF\tTarget\tRegulation\n")

        # grn is a df of source, target, weight
        # let's cap at the limit
        for i in range(min(limit, grn.shape[0])):
            f.write(f"{grn.iloc[i, 0]}\t{grn.iloc[i, 1]}\t{grn.iloc[i, 2]}\n")

