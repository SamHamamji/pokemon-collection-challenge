import argparse

import numpy as np

import src.pokemon_map
import src.graph

parser = argparse.ArgumentParser()
parser.add_argument("--path", type=str, required=True, help="Path to the dataset")


if __name__ == "__main__":
    args = parser.parse_args()

    pokemon_map = src.pokemon_map.PokemonMap(args.path)

    adj_matrix = pokemon_map.get_grid_adjacency_matrix()
    adj_matrix = 1 - adj_matrix

    adjacency_graph = src.graph.new_digraph_from_adjacency_matrix(adj_matrix)

    shortest_path_weigths, shortest_paths = (
        src.graph.get_shortest_paths_weights_johnson(adjacency_graph)
    )

    profits_matrix = src.graph.get_profits_matrix(
        pokemon_map, shortest_path_weigths, shortest_paths
    )

    max_profit = profits_matrix.max()
    argmax_profit = np.unravel_index(profits_matrix.argmax(), profits_matrix.shape)
    print(f"Max profit: {max_profit}")
    print(f"Argmax profit: {argmax_profit}")
    print(f"Path: {shortest_paths[argmax_profit[0]][argmax_profit[1]]}")

    src.graph.plot(adjacency_graph, pokemon_map.grid.shape[1])
