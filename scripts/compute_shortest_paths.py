import argparse
import pickle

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
    paths_path = f"{args.data_dir}/shortest_paths.pkl"

    adj_matrix = pokemon_map.get_grid_adjacency_matrix()
    adj_matrix = 1 - adj_matrix

    adjacency_graph = src.graph.new_digraph_from_adjacency_matrix(adj_matrix)

    shortest_paths_fn = (
        src.graph.get_shortest_paths_weights_johnson
        if args.algorithm == "johnson"
        else src.graph.get_shortest_paths_weights_dijkstra
    )

    shortest_paths = shortest_paths_fn(adjacency_graph)

    with open(paths_path, "wb") as f:
        pickle.dump(shortest_paths, f)
