#!/bin/bash

# >>> conda initialize >>>
# !! Contents within this block are managed by 'conda init' !!
__conda_setup="$('/usr/local/pkgs/anaconda/bin/conda' 'shell.bash' 'hook' 2> /dev/null)"
if [ $? -eq 0 ]; then
    eval "$__conda_setup"
else
    if [ -f "/usr/local/pkgs/anaconda/etc/profile.d/conda.sh" ]; then
        . "/usr/local/pkgs/anaconda/etc/profile.d/conda.sh"
    else
        export PATH="/usr/local/pkgs/anaconda/bin:$PATH"
    fi
fi
unset __conda_setup
# <<< conda initialize <<<

conda activate genernib

usage() {
	echo "Usage: $0 --method <method> --data_path <data_path> --output_path <output_path>"
}

method=""
data_path=""
output_path=""

while [[ $# -gt 0 ]]; do
	case "$1" in
		--method)
			method="$2"
			shift 2
			;;
		--data_path)
			data_path="$2"
			shift 2
			;;
		--output_path)
			output_path="$2"
			shift 2
			;;
		-h|--help)
			usage
			exit 0
			;;
		*)
			echo "Unknown argument: $1"
			usage
			exit 1
			;;
	esac
done

if [[ -z "$method" || -z "$data_path" || -z "$output_path" ]]; then
	echo "Error: --method, --data_path, and --output_path are required."
	usage
	exit 1
fi

# actually need to move to extern/genernib
cd extern/genernib

bash src/methods/${method}/run_local.sh \
	--rna "${data_path}" \
	--tf_all ../../grn_data/resources/grn_benchmark/prior/tf_all.csv \
	--prediction "${output_path}"
