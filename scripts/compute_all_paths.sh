#!/bin/bash

DATA_DIR="data"

ALGORITHM="dijkstra"

for txt_file in "$DATA_DIR"/*/map.txt; do
    dir_name=$(dirname "$txt_file")
    echo "Processing $txt_file"
    python -m scripts.compute_shortest_paths --data_dir "$dir_name" --algorithm "$ALGORITHM"
done
