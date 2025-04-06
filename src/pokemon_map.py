import numpy as np


class PokemonMap:
    default_num_days = 100

    def __init__(self, data_path: str):
        self.data_path = data_path
        self.num_travellers, self.num_days, self.grid = self.load_data()

    def load_data(self):
        with open(self.data_path, "r", encoding="utf-8") as file:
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

    def get_grid_adjacency_matrix(self) -> np.ndarray:
        matrix = np.full(
            (self.grid.size, self.grid.size), fill_value=np.inf, dtype=np.float64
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

        return matrix

    def get_grid_coordinates(self, index: int) -> tuple[int, int]:
        return divmod(index, self.grid.shape[1])

    def __repr__(self):
        return "\n".join(" ".join(map(str, line)) for line in self.grid.tolist())  # type: ignore
