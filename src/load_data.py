from pathlib import Path
import sqlite3

import pandas as pd

RAW_DIR = Path("data/raw")
DB_PATH = Path("data/olist.db")


def table_name(csv_path: Path) -> str:
    """olist_orders_dataset.csv -> orders"""
    name = csv_path.stem
    name = name.removeprefix("olist_").removesuffix("_dataset")
    return name


def main() -> None:
    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in {RAW_DIR.resolve()}")

    with sqlite3.connect(DB_PATH) as conn:
        for csv_path in csv_files:
            df = pd.read_csv(csv_path)
            name = table_name(csv_path)
            df.to_sql(name, conn, if_exists="replace", index=False)
            print(f"{name}: {len(df):,} rows, {len(df.columns)} columns")


if __name__ == "__main__":
    main()