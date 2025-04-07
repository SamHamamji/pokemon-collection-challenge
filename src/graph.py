import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

import src.pokemon_map


def plot(graph: nx.Graph, num_cols: int):
    layout = {
        i: (i % num_cols, num_cols - i // num_cols)
        for i in range(graph.number_of_nodes())
    }

    nx.draw(
        graph,
        pos=layout,
        with_labels=True,
        node_size=1000,
        arrowsize=30,
        arrows=True,
        connectionstyle="arc3, rad = 0.1",
    )
    nx.draw_networkx_edge_labels(
        graph,
        pos=layout,
        edge_labels={(i, j): str(graph[i][j]["weight"]) for i, j in graph.edges()},
        label_pos=0.7,
    )
    plt.show()


def new_digraph_from_adjacency_matrix(matrix: np.ndarray) -> nx.DiGraph:
    graph = nx.DiGraph()
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            if matrix[i, j] in [np.inf, -np.inf, np.nan]:
                continue
            graph.add_edge(i, j, weight=matrix[i, j])
    return graph


def get_shortest_paths_weights_johnson(graph: nx.DiGraph):
    shortest_paths_raw: dict[int, dict[int, list[int]]] = nx.shortest_paths.johnson(
        graph
    )  # type: ignore

    shortest_paths: list[list[list[int]]] = [
        [path for _, path in sorted(source_paths.items())]
        for _, source_paths in sorted(shortest_paths_raw.items())
    ]

    shortest_path_weights = [
        [
            (sum(graph[path[i]][path[i + 1]]["weight"] for i in range(len(path) - 1)))
            for path in source_paths
        ]
        for source_paths in shortest_paths
    ]

    return np.array(shortest_path_weights), shortest_paths


def get_shortest_paths_weights_dijkstra(graph: nx.DiGraph):
    shortest_paths_raw: list[
        tuple[int, tuple[dict[int, float], dict[int, list[int]]]]
    ] = sorted(nx.shortest_paths.all_pairs_dijkstra(graph), key=lambda x: x[0])

    shortest_path_weigths = [
        [weight for _, weight in sorted(weight_dict.items())]
        for _, (weight_dict, _) in shortest_paths_raw
    ]

    shortest_paths: list[list[list[int]]] = [
        [path for _, path in sorted(path_dict.items())]
        for _, (_, path_dict) in shortest_paths_raw
    ]

    return np.array(shortest_path_weigths), shortest_paths


def get_profits_matrix(
    pokemon_map: src.pokemon_map.PokemonMap,
    path_weights: np.ndarray,
    paths: list[list[list[int]]],
) -> np.ndarray:
    profits = np.full(path_weights.shape, np.inf)
    for source in range(path_weights.shape[0]):
        for target in range(path_weights.shape[1]):
            source_coordinates = pokemon_map.get_grid_coordinates(source)
            source_is_1 = pokemon_map.grid[source_coordinates] == 1
            profits[source, target] = (
                len(paths[source][target])
                - path_weights[source, target]
                - (0 if source_is_1 else 1)
            )
    return profits
