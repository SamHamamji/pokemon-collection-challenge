import numpy as np


class PokemonDataset:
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

    def __repr__(self):
        return "\n".join(" ".join(map(str, line)) for line in self.grid.tolist())
