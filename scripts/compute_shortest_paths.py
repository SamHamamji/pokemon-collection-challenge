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
    "--algorithm", type=str, choices=["johnson", "dijkstra", "all"], required=True
)


if __name__ == "__main__":
    args = parser.parse_args()

    algorithms = (
        [args.algorithm] if args.algorithm != "all" else ["dijkstra", "johnson"]
    )
    pokemon_map = src.pokemon_map.PokemonMap(args.data_dir)

    for algorithm in algorithms:
        is_johnson = algorithm == "johnson"

        print(f"Building adjacency matrix ({algorithm})")
        adj_matrix = pokemon_map.get_grid_adjacency_matrix(negative_weights=is_johnson)

        print(f"Building graph ({algorithm})")
        adjacency_graph = src.graph.new_digraph_from_adjacency_matrix(adj_matrix)

        print(f"Getting shortest paths ({algorithm})")
        shortest_paths_fn = (
            src.graph.get_shortest_paths_weights_johnson
            if is_johnson
            else src.graph.get_shortest_paths_weights_dijkstra
        )

        shortest_paths = shortest_paths_fn(adjacency_graph)

        paths_path = f"{args.data_dir}/shortest_paths_{algorithm}.pkl"
        with open(paths_path, "wb") as f:
            pickle.dump(shortest_paths, f)
