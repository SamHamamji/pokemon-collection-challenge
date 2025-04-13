#!/bin/bash

DATA_DIR="data"

ALGORITHM="dijkstra"

for txt_file in "$DATA_DIR"/maps/*.txt; do
    base_name=$(basename "$txt_file" .txt)    
    output_file="${DATA_DIR}/paths/${base_name}.pkl"
    echo "Processing $txt_file to $output_file"
    python -m scripts.compute_shortest_paths --map "$txt_file" --shortest_paths "$output_file" --algorithm "$ALGORITHM"
done
