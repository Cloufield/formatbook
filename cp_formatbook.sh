#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
    echo "Usage: $0 /path/to/gwaslab-v5" >&2
    exit 2
fi

root=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
data_dir=$1/src/gwaslab/data
if [ ! -d "$data_dir/headers" ] || [ ! -f "$data_dir/formatbook.json" ]; then
    echo "GWASLab v5 formatbook and header packs not found in $data_dir" >&2
    exit 2
fi

python3 "$root/scripts/check_format_jsons.py" --repo-root "$root" --strict --reserved-headers "$data_dir/headers"
python3 "$root/create_formatbook.py"
cp "$root/formatbook.json" "$data_dir/formatbook.json"
