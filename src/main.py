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

    shortest_paths = src.graph.get_shortest_paths(adjacency_graph)
    shortest_weigths = src.graph.get_shortest_weights(adjacency_graph)

    profits_matrix = src.graph.get_profits_matrix(
        pokemon_map, shortest_weigths, shortest_paths
    )

    print(f"{shortest_paths=}")
    print(f"{shortest_weigths=}")
    print("profits_matrix\n", profits_matrix)

    src.graph.plot(adjacency_graph, pokemon_map.grid.shape[1])
