import argparse

import src.pokemon_map
import src.graph

parser = argparse.ArgumentParser()
parser.add_argument("--data_dir", type=str, required=True)

if __name__ == "__main__":
    args = parser.parse_args()

    pokemon_map = src.pokemon_map.PokemonMap(args.data_dir)

    adj_matrix = pokemon_map.get_grid_adjacency_matrix(negative_weights=False)

    adjacency_graph = src.graph.new_digraph_from_adjacency_matrix(adj_matrix)

    src.graph.plot(adjacency_graph, pokemon_map)
