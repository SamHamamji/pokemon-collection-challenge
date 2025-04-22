import argparse
import pickle

import numpy as np

import src.pokemon_map
import src.graph

parser = argparse.ArgumentParser()
parser.add_argument("--data_dir", type=str, required=True)
parser.add_argument(
    "--algorithm", type=str, choices=["johnson", "dijkstra"], required=True
)


if __name__ == "__main__":
    args = parser.parse_args()

    pokemon_map = src.pokemon_map.PokemonMap(args.data_dir)
    paths_path = f"{args.data_dir}/shortest_paths_{args.algorithm}.pkl"

    with open(paths_path, "rb") as f:
        shortest_paths: dict[str, np.ndarray] = pickle.load(f)

    initial_grid = pokemon_map.grid.copy()
    argmax_profits_paths = []
    for i in range(pokemon_map.num_travellers):
        profits_matrix = src.graph.get_profits_matrix(pokemon_map, shortest_paths) * (
            shortest_paths["lengths"] <= pokemon_map.num_days
        )

        argmax_profits = tuple(
            map(
                int,
                np.unravel_index(
                    profits_matrix.argmax(axis=None), profits_matrix.shape
                ),
            )
        )

        path = src.graph.reconstruct_path(
            argmax_profits[0],
            argmax_profits[1],
            shortest_paths["predecessors"],
        )
        path_coords = list(map(pokemon_map.get_grid_coordinates, path))
        argmax_profits_paths.append(path)

        source = path_coords[0]
        target = path_coords[-1]
        pokemons = src.pokemon_map.get_profit(pokemon_map, path)
        print(
            f"Path {i} ({source}-->{target}): profit={profits_matrix[argmax_profits]}, length={len(path)}, pokemons={pokemons}"
        )
        pokemon_map.grid[*zip(*path_coords)] = 0

    pokemon_map.grid = initial_grid
    print(pokemon_map.__repr__(*argmax_profits_paths))
    total_profit = src.pokemon_map.get_profit(pokemon_map, *argmax_profits_paths)
    print("Total profit:", total_profit)
