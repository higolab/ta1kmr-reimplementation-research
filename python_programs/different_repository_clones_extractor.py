import pandas as pd
import re
import os
from argparse import ArgumentParser

from clone_pair_info import DATA_PATH

def count_all_clone_pair(df: pd.DataFrame) -> int:
    return len(df)

def main(lang: str) -> None:
    # ===クローンペア保存先===
    CLONE_PAIR_PATH = os.path.join(DATA_PATH, f"{lang}_top10_results", f"{lang}_top10_raw.csv")

    # ===クローンペアの読み込み===
    df_clone_pair = pd.read_csv(CLONE_PAIR_PATH, header=None)

    # ===全部の数を出力===
    print(f"# of all repositories clone pairs: {count_all_clone_pair(df_clone_pair)}")

    # ===ライブラリ、クライアント併せた結果を出力===
    # パスからリポジトリ名を抽出する正規表現を作成
    repo_name_regex = re.compile(r".*/(libraries|clients)/([^/]+)/.*")

    # 0列目と4列目に正規表現を適用してリポジトリ名、ライブラリ/クライアントの類型を抽出して
    # 新しい列として追加
    df_clone_pair.insert(0, "repo1", df_clone_pair[0].map(
        lambda x: repo_name_regex.search(x).group(2) if isinstance(x, str) and repo_name_regex.search(x) else x
        ))
    print(df_clone_pair.head())
    df_clone_pair.insert(2, "category1", df_clone_pair[0].map(
        lambda x: repo_name_regex.search(x).group(1) if isinstance(x, str) and repo_name_regex.search(x) else x
        ))
    print(df_clone_pair.head())
    df_clone_pair.insert(5, "repo2", df_clone_pair[3].map(
        lambda x: repo_name_regex.search(x).group(2) if isinstance(x, str) and repo_name_regex.search(x) else x
        ))
    df_clone_pair.insert(7, "category2", df_clone_pair[3].map(
        lambda x: repo_name_regex.search(x).group(1) if isinstance(x, str) and repo_name_regex.search(x) else x
        ))

    filtered_df_clone_pair = df_clone_pair[df_clone_pair["repo1"] != df_clone_pair["repo2"]]

    print(f"# of different repository clone pairs: {len(filtered_df_clone_pair)}")

    different_repo_clone_pair_path = os.path.join(DATA_PATH, f"{lang}_top10_results", "different_repository_clones.csv")
    filtered_df_clone_pair.to_csv(different_repo_clone_pair_path, index=False, header=False)
    print(f"Saved to {different_repo_clone_pair_path}")
    # ===ライブラリとクライアントの組み合わせのみ出力===
    filtered_df_cl_clone_pair = filtered_df_clone_pair[filtered_df_clone_pair["category1"] != filtered_df_clone_pair["category2"]]

    print(f"# of different repository & category clone pairs: {len(filtered_df_cl_clone_pair)}")

    # 左がライブラリ、右がクライアントになるように並び替え
    left_cols = filtered_df_cl_clone_pair.columns[0:5]
    right_cols = filtered_df_cl_clone_pair.columns[5:10]

    swap_rows = (
        (filtered_df_cl_clone_pair["category1"] == "clients") &
        (filtered_df_cl_clone_pair["category2"] == "libraries")
    )

    # 一時退避
    tmp = filtered_df_cl_clone_pair.loc[swap_rows, left_cols].copy()
    filtered_df_cl_clone_pair.loc[swap_rows, left_cols] = filtered_df_cl_clone_pair.loc[swap_rows, right_cols].values
    filtered_df_cl_clone_pair.loc[swap_rows, right_cols] = tmp.values

    different_category_clone_pair_path = os.path.join(DATA_PATH, f"{lang}_top10_results", "different_category_clones.csv")
    filtered_df_cl_clone_pair.to_csv(different_category_clone_pair_path, index=False, header=False)
    print(f"Saved to {different_category_clone_pair_path}")

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--lang", choices=["python", "java"])
    args = parser.parse_args()

    main(lang=args.lang)