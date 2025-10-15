import pandas as pd
import os
from argparse import ArgumentParser

from clone_pair_info import DATA_PATH

def main(lang: str) -> None:
    DIFFERENT_CATEGORY_CLONE_PATH = os.path.join(DATA_PATH, f"{lang}_top10_results", "different_category_clones.csv")

    df_different_category = pd.read_csv(DIFFERENT_CATEGORY_CLONE_PATH, header=None)

    library_name_counts = df_different_category[0].value_counts()
    print(f"Library name counts: {library_name_counts}")

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--lang", choices=["python", "java"])
    args = parser.parse_args()

    main(lang=args.lang)