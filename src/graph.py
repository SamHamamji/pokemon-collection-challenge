import matplotlib.pyplot as plt
import networkx as nx
import numpy as np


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


def create_digraph_from_adjacency_matrix(matrix: np.ndarray) -> nx.DiGraph:
    graph = nx.DiGraph()
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            if matrix[i, j] in [np.inf, -np.inf, np.nan]:
                continue
            graph.add_edge(i, j, weight=matrix[i, j])
    return graph
