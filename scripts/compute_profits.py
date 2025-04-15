import argparse
import pickle

import numpy as np

import src.pokemon_map
import src.graph

parser = argparse.ArgumentParser()
parser.add_argument("--data_dir", type=str, required=True)


if __name__ == "__main__":
    args = parser.parse_args()

    pokemon_map = src.pokemon_map.PokemonMap(args.data_dir)
    paths_path = f"{args.data_dir}/shortest_paths.pkl"

    with open(paths_path, "rb") as f:
        shortest_paths: dict[str, np.ndarray] = pickle.load(f)

    profits_matrix = src.graph.get_profits_matrix(pokemon_map, shortest_paths)
    profits_matrix = profits_matrix * (
        shortest_paths["lengths"] <= pokemon_map.num_days
    )

    argmax_profits = np.unravel_index(
        profits_matrix.argsort(axis=None)[::-1][: pokemon_map.num_travellers],
        profits_matrix.shape,
    )
    max_profits = profits_matrix[argmax_profits]

    argmax_profits_paths = []
    for i in range(len(argmax_profits[0])):
        path = src.graph.reconstruct_path(
            argmax_profits[0][i],
            argmax_profits[1][i],
            shortest_paths["predecessors"],
        )
        argmax_profits_paths.append(path)

        source = pokemon_map.get_grid_coordinates(argmax_profits[0][i])
        target = pokemon_map.get_grid_coordinates(argmax_profits[1][i])
        pokemons = src.pokemon_map.get_collected_pokemons(pokemon_map, path)
        print(
            f"Path {i} ({source}-->{target}): profit={max_profits[i]}, length={len(argmax_profits_paths[i])}, pokemons={pokemons}"
        )

    print(pokemon_map.__repr__(*argmax_profits_paths))
