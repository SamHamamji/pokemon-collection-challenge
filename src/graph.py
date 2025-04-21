import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

import src.pokemon_map


def plot(graph: nx.Graph, pokemon_map: src.pokemon_map.PokemonMap):
    num_cols = pokemon_map.grid.shape[1]
    layout = {
        i: (i % num_cols, num_cols - i // num_cols)
        for i in range(graph.number_of_nodes())
    }

    flattened_grid = pokemon_map.grid.flatten()
    colored_nodes = [
        i for i in range(graph.number_of_nodes()) if flattened_grid[i] == 1
    ]

    node_colors = [
        "dodgerblue" if node in colored_nodes else "lightblue" for node in graph.nodes()
    ]

    nx.draw(
        graph,
        pos=layout,
        with_labels=True,
        node_color=node_colors,
        node_size=2000,
        arrowsize=40,
        font_size=20,
        arrows=True,
        connectionstyle="arc3, rad = 0.1",
    )
    nx.draw_networkx_edge_labels(
        graph,
        pos=layout,
        edge_labels={(i, j): str(int(graph[i][j]["weight"])) for i, j in graph.edges()},
        label_pos=0.65,
        bbox={"alpha": 0.0},
        font_size=14,
    )
    plt.tight_layout()
    plt.show()


def new_digraph_from_adjacency_matrix(matrix: np.ndarray) -> nx.DiGraph:
    graph = nx.DiGraph()
    for i in range(matrix.shape[0]):
        values = matrix[i]
        indices = np.where(np.isfinite(values))[0]
        graph.add_edges_from([(i, j, {"weight": values[j]}) for j in indices])

    return graph


def get_shortest_paths_weights_johnson(graph: nx.DiGraph):
    shortest_paths_raw: dict[int, dict[int, list[int]]] = nx.shortest_paths.johnson(
        graph
    )  # type: ignore

    shortest_path_weights = np.full(
        (graph.number_of_nodes(), graph.number_of_nodes()), np.nan
    )
    shortest_path_predecessors = np.full(
        (graph.number_of_nodes(), graph.number_of_nodes()), -1, dtype=int
    )
    shortest_path_lengths = np.full(
        (graph.number_of_nodes(), graph.number_of_nodes()), -1, dtype=int
    )

    for source, target_paths in shortest_paths_raw.items():
        for target, path in target_paths.items():
            shortest_path_weights[source, target] = sum(
                graph[path[i]][path[i + 1]]["weight"] for i in range(len(path) - 1)
            )
            shortest_path_lengths[source, target] = len(path)
            if source == target:
                shortest_path_predecessors[source, target] = source
            else:
                shortest_path_predecessors[source, target] = path[-2]

    return {
        "weights": shortest_path_weights,
        "lengths": shortest_path_lengths,
        "predecessors": shortest_path_predecessors,
    }


def get_shortest_paths_weights_dijkstra(graph: nx.DiGraph):
    shortest_paths_raw = nx.shortest_paths.all_pairs_dijkstra(graph)

    shortest_path_weights = np.full(
        (graph.number_of_nodes(), graph.number_of_nodes()), np.nan
    )
    shortest_path_predecessors = np.full(
        (graph.number_of_nodes(), graph.number_of_nodes()), -1, dtype=int
    )
    shortest_path_lengths = np.full(
        (graph.number_of_nodes(), graph.number_of_nodes()), -1, dtype=int
    )

    for source, (target_weights, target_paths) in shortest_paths_raw:
        for target, path in target_paths.items():
            shortest_path_lengths[source, target] = len(path)
            if source == target:
                shortest_path_predecessors[source, target] = source
            else:
                shortest_path_predecessors[source, target] = path[-2]

        for target, weight in target_weights.items():
            shortest_path_weights[source, target] = weight

    return {
        "weights": shortest_path_weights,
        "lengths": shortest_path_lengths,
        "predecessors": shortest_path_predecessors,
    }


def reconstruct_path(source: int, target: int, predecessors: np.ndarray) -> list[int]:
    path = [target]
    while target != source:
        target = predecessors[source, target].item()
        path.append(target)
    path.reverse()
    return path


def get_profits_matrix(
    pokemon_map: src.pokemon_map.PokemonMap, shortest_paths: dict[str, np.ndarray]
) -> np.ndarray:
    grid_size = pokemon_map.grid.size
    flattened_grid = pokemon_map.grid.flatten()
    path_predecessors = shortest_paths["predecessors"]

    profits = np.full((grid_size, grid_size), 0, dtype=np.int64)
    computed_profits = np.full((grid_size, grid_size), 0, dtype=np.bool)
    profits[np.diag_indices(grid_size, ndim=2)] = flattened_grid
    computed_profits[np.diag_indices(grid_size, ndim=2)] = True

    while not np.all(computed_profits):
        sources, targets = np.where(~computed_profits)
        preds = path_predecessors[sources, targets]

        valid_mask = computed_profits[sources, preds]

        valid_sources = sources[valid_mask]
        valid_targets = targets[valid_mask]
        valid_preds = preds[valid_mask]

        profits[valid_sources, valid_targets] = (
            profits[valid_sources, valid_preds] + flattened_grid[valid_targets]
        )
        computed_profits[valid_sources, valid_targets] = True

    return profits
