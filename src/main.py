import argparse

import src.dataset

parser = argparse.ArgumentParser()
parser.add_argument("--path", type=str, required=True, help="Path to the dataset")

if __name__ == "__main__":
    args = parser.parse_args()

    dataset = src.dataset.PokemonDataset(args.path)

    print("Dataset loaded successfully.")
    print(dataset)
