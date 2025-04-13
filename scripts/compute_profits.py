import argparse

import numpy as np
import pickle

import src.pokemon_map
import src.graph

parser = argparse.ArgumentParser()
parser.add_argument("--map", type=str, required=True)
parser.add_argument("--shortest_paths", type=str, required=True)


if __name__ == "__main__":
    args = parser.parse_args()

    pokemon_map = src.pokemon_map.PokemonMap(args.map)

    with open(args.shortest_paths, "rb") as f:
        shortest_paths = pickle.load(f)

    profits_matrix = src.graph.get_profits_matrix(pokemon_map, shortest_paths)
    profits_matrix = profits_matrix * (
        shortest_paths["lengths"] <= pokemon_map.num_days
    )

    max_profit = profits_matrix.max()
    argmax_profit = np.unravel_index(profits_matrix.argmax(), profits_matrix.shape)
    argmax_profit_path = src.graph.reconstruct_path(
        argmax_profit[0].item(), argmax_profit[1].item(), shortest_paths["predecessors"]
    )

    print(f"Max profit: {max_profit}")
    print(f"Argmax profit: {argmax_profit}")
    print(f"Path: {argmax_profit_path}")
    print(f"Path length: {len(argmax_profit_path)}")

    print(pokemon_map.__repr__([argmax_profit_path]))
