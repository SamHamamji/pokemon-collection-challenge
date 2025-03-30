import argparse


import src.pokemon_map
import src.graph

parser = argparse.ArgumentParser()
parser.add_argument("--path", type=str, required=True, help="Path to the dataset")


if __name__ == "__main__":
    args = parser.parse_args()

    pokemon_map = src.pokemon_map.PokemonMap(args.path)

    adj_matrix = pokemon_map.get_grid_adjacency_matrix()

    adjacency_graph = src.graph.create_digraph_from_adjacency_matrix(adj_matrix)

    print(f"{pokemon_map.grid=}")
    print(f"{adjacency_graph.edges(data=True)=}")
    print(f"{pokemon_map.grid.shape=}")
    print(f"{adj_matrix.shape=}")

    src.graph.plot(adjacency_graph, pokemon_map.grid.shape[1])
