#!/bin/bash

DATA_DIR="data"

ALGORITHM="johnson"

for txt_file in "$DATA_DIR"/*.txt; do
    base_name=$(basename "$txt_file" .txt)    
    output_file="${DATA_DIR}/${base_name}_paths.pkl"
    echo "Processing $txt_file to $output_file"
    python -m scripts.compute_shortest_paths --map "$txt_file" --shortest_paths "$output_file" --algorithm "$ALGORITHM"
done
