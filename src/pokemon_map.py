import colorama
import os

import numpy as np

colorama.init(autoreset=True)

default_color_list = [
    colorama.Back.RED,
    colorama.Back.GREEN,
    colorama.Back.YELLOW,
    colorama.Back.BLUE,
    colorama.Back.MAGENTA,
    colorama.Back.CYAN,
]


class PokemonMap:
    default_num_days = 100

    def __init__(self, data_dir: str):
        self.map_file = os.path.join(data_dir, "map.txt")
        self.num_travellers, self.num_days, self.grid = self.load_data()

    def load_data(self):
        with open(self.map_file, "r", encoding="utf-8") as file:
            header, grid = file.read().split("\n", maxsplit=1)

        split_header = header.split()
        num_travellers = int(split_header[2])
        num_days = (
            int(split_header[3]) if len(split_header) > 3 else self.default_num_days
        )
        grid = np.array(
            [[0 if char == "." else 1 for char in line] for line in grid.splitlines()]
        )

        return num_travellers, num_days, grid

    def _is_valid(self, index: tuple[int, int]) -> bool:
        return 0 <= index[0] < self.grid.shape[0] and 0 <= index[1] < self.grid.shape[1]

    def _get_adjacency_index(self, row: int, col: int) -> int:
        return row * self.grid.shape[1] + col

    def get_grid_adjacency_matrix(self, negative_weights: bool) -> np.ndarray:
        matrix = np.full(
            (self.grid.size, self.grid.size), fill_value=np.nan, dtype=np.float64
        )

        for row in range(self.grid.shape[0]):
            for col in range(self.grid.shape[1]):
                adj_index = self._get_adjacency_index(row, col)

                neighbors = (
                    (row - 1, col),
                    (row + 1, col),
                    (row, col - 1),
                    (row, col + 1),
                )
                for neighbor in neighbors:
                    if self._is_valid(neighbor):
                        neighbor_index = self._get_adjacency_index(
                            neighbor[0], neighbor[1]
                        )
                        matrix[neighbor_index, adj_index] = self.grid[row, col]

        matrix = 1 - matrix

        if negative_weights:
            epsilon = 0.01
            bottom_right_indices = np.triu(np.ones_like(matrix, dtype=bool), k=0)
            pokemon_indices = matrix == 0

            matrix[pokemon_indices * bottom_right_indices] = -epsilon
            matrix[pokemon_indices * ~bottom_right_indices] = epsilon

        return matrix

    def get_grid_coordinates(self, index: int | np.number) -> tuple[int, int]:
        if isinstance(index, np.number):
            index = int(index)
        return divmod(index, self.grid.shape[1])

    def __repr__(self, *paths: list[int]):
        if paths is None:
            paths = []

        path_map = {}
        for i, path in enumerate(paths):
            color = default_color_list[i % len(default_color_list)]
            for node in path:
                coords = self.get_grid_coordinates(node)
                path_map[coords] = color

        output_lines = []
        for r, row in enumerate(self.grid):
            line = ""
            for c, val in enumerate(row):
                char = "." if val == 0 else "X"
                color = path_map.get((r, c), "")
                line += f"{color}{char}{colorama.Style.RESET_ALL}"
            output_lines.append(line)

        return "\n".join(
            [
                f"MxN={self.grid.shape}, T={self.num_travellers}, D={self.num_days}",
                *output_lines,
            ]
        )


def get_profit(pokemon_map: PokemonMap, *paths: list[int]) -> int:
    collected_pokemons = set()
    for path in paths:
        for node in path:
            if pokemon_map.grid[pokemon_map.get_grid_coordinates(node)]:
                collected_pokemons.add(node)

    return len(collected_pokemons)
