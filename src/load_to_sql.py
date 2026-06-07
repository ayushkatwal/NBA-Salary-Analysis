import pandas as pd
import sqlite3
from pathlib import Path


PROCESSED_DIR = Path("data/processed")
DB_PATH = Path("nba_salary.db")


def load_dataset():
    dataset_path = PROCESSED_DIR / "final_dataset.csv"

    df = pd.read_csv(dataset_path)

    return df


def load_to_sql():
    print("Loading processed dataset...")

    df = load_dataset()

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("Connecting to SQLite database...")

    conn = sqlite3.connect(DB_PATH)

    table_name = "player_salary_analysis"

    print(f"Writing data to table: {table_name}")

    df.to_sql(
        table_name,
        conn,
        if_exists="replace",
        index=False
    )

    print("Database successfully created.")
    print(f"Database path: {DB_PATH}")
    print(f"Table name: {table_name}")

    # verification query
    verification_query = f"""
    SELECT Player, Team, Salary
    FROM {table_name}
    LIMIT 5;
    """

    preview_df = pd.read_sql_query(
        verification_query,
        conn
    )

    print("\nPreview:")
    print(preview_df)

    conn.close()

    print("\nSQLite connection closed.")


if __name__ == "__main__":
    load_to_sql()