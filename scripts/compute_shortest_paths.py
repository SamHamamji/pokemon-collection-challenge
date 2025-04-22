import argparse
import pickle

import networkx as nx

import src.pokemon_map
import src.graph

nx.config.backends.parallel.active = True  # type: ignore
nxp_config = nx.config.backends.parallel  # type: ignore
nxp_config.n_jobs = 12

parser = argparse.ArgumentParser()
parser.add_argument("--data_dir", type=str, required=True)
parser.add_argument(
    "--algorithm", type=str, choices=["johnson", "dijkstra"], required=True
)


if __name__ == "__main__":
    args = parser.parse_args()
    is_johnson = args.algorithm == "johnson"

    pokemon_map = src.pokemon_map.PokemonMap(args.data_dir)
    paths_path = f"{args.data_dir}/shortest_paths_{args.algorithm}.pkl"

    print("Building adjacency matrix")
    adj_matrix = pokemon_map.get_grid_adjacency_matrix(negative_weights=is_johnson)

    print("Building graph")
    adjacency_graph = src.graph.new_digraph_from_adjacency_matrix(adj_matrix)

    print("Getting shortest paths")
    shortest_paths_fn = (
        src.graph.get_shortest_paths_weights_johnson
        if is_johnson
        else src.graph.get_shortest_paths_weights_dijkstra
    )

    shortest_paths = shortest_paths_fn(adjacency_graph)

    with open(paths_path, "wb") as f:
        pickle.dump(shortest_paths, f)
