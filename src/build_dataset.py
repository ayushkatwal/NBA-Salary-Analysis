import pandas as pd
from pathlib import Path
import unicodedata


RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")


def clean_player_name(name):
    #normalize player names
    if pd.isna(name):
        return name

    name = str(name).strip()

    name = (
        unicodedata.normalize("NFKD", name)
        .encode("ascii", "ignore")
        .decode("utf-8")
    )

    return name


def clean_salary_column(df):
    # ensures salary is numeric
    df["Salary"] = (
        df["Salary"]
        .astype(str)
        .replace(r"[\$,]", "", regex=True)
    )

    df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

    return df


def load_raw_data():
    per_game = pd.read_csv(RAW_DIR / "per_game_2026.csv")
    advanced = pd.read_csv(RAW_DIR / "advanced_2026.csv")
    salaries = pd.read_csv(RAW_DIR / "salaries_2026.csv")

    return per_game, advanced, salaries


def build_dataset():
    print("Loading raw datasets...")

    per_game, advanced, salaries = load_raw_data()

    print(f"Per-game rows: {per_game.shape[0]}, columns: {per_game.shape[1]}")
    print(f"Advanced rows: {advanced.shape[0]}, columns: {advanced.shape[1]}")
    print(f"Salary rows: {salaries.shape[0]}, columns: {salaries.shape[1]}")

    # create clean merge keys
    per_game["Player_key"] = per_game["Player"].apply(clean_player_name)
    advanced["Player_key"] = advanced["Player"].apply(clean_player_name)
    salaries["Player_key"] = salaries["Player"].apply(clean_player_name)

    # clean salary
    salaries = clean_salary_column(salaries)

    # rename overlapping columns before merging
    per_game = per_game.rename(columns={
        "Player": "Player_per_game",
        "Team": "Team_per_game",
        "Tm": "Team_per_game"
    })

    advanced = advanced.rename(columns={
        "Player": "Player_advanced",
        "Team": "Team_advanced",
        "Tm": "Team_advanced"
    })

    salaries = salaries.rename(columns={
        "Player": "Player_salary",
        "Team": "Team_salary"
    })

    # merge per-game and advanced stats
    df = per_game.merge(
        advanced,
        on="Player_key",
        how="inner",
        suffixes=("_per_game", "_advanced")
    )

    # merge salary data
    df = df.merge(
        salaries,
        left_on=["Player_key", "Team_per_game"],
        right_on=["Player_key", "Team_salary"],
        how="inner"
    )

    print(f"Merged rows: {df.shape[0]}, columns: {df.shape[1]}")

    # create one clean player column
    if "Player_per_game" in df.columns:
        df["Player"] = df["Player_per_game"]
    elif "Player_salary" in df.columns:
        df["Player"] = df["Player_salary"]
    elif "Player_advanced" in df.columns:
        df["Player"] = df["Player_advanced"]

    # create one clean team column
    if "Team_salary" in df.columns:
        df["Team"] = df["Team_salary"]
    elif "Team_per_game" in df.columns:
        df["Team"] = df["Team_per_game"]
    elif "Team_advanced" in df.columns:
        df["Team"] = df["Team_advanced"]

    # drop duplicate advanced columns that are already in per-game stats
    advanced_duplicate_columns = [
        "Age_advanced",
        "Pos_advanced",
        "G_advanced",
        "GS_advanced",
        "MP_advanced"
    ]

    df = df.drop(
        columns=[col for col in advanced_duplicate_columns if col in df.columns],
        errors="ignore"
    )

    # rename per-game duplicate columns to clean names
    rename_map = {
        "Age_per_game": "Age",
        "Pos_per_game": "Pos",
        "G_per_game": "G",
        "GS_per_game": "GS",
        "MP_per_game": "MPG",
        "FG_per_game": "FG",
        "FGA_per_game": "FGA",
        "FG%_per_game": "FG%",
        "3P_per_game": "3P",
        "3PA_per_game": "3PA",
        "3P%_per_game": "3P%",
        "2P_per_game": "2P",
        "2PA_per_game": "2PA",
        "2P%_per_game": "2P%",
        "eFG%_per_game": "eFG%",
        "FT_per_game": "FT",
        "FTA_per_game": "FTA",
        "FT%_per_game": "FT%",
        "ORB_per_game": "ORB",
        "DRB_per_game": "DRB",
        "TRB_per_game": "TRB",
        "AST_per_game": "AST",
        "STL_per_game": "STL",
        "BLK_per_game": "BLK",
        "TOV_per_game": "TOV",
        "PF_per_game": "PF",
        "PTS_per_game": "PTS"
    }

    df = df.rename(columns=rename_map)

    # feature engineering

    # PRABS = Points + Rebounds + Assists + Blocks + Steals
    if all(col in df.columns for col in ["PTS", "TRB", "AST", "BLK", "STL"]):
        df["PRABS"] = (
            df["PTS"] +
            df["TRB"] +
            df["AST"] +
            df["BLK"] +
            df["STL"]
        ).round(1)

    # Cost per PRABS
    if "PRABS" in df.columns:
        df["SalaryPerPRABS"] = (
            df["Salary"] /
            df["PRABS"].replace(0, float("nan"))
        ).round(1)

    # Cost per WS
    if "WS" in df.columns:
        df["SalaryPerWinShare"] = (
            df["Salary"] /
            df["WS"].replace(0, float("nan"))
        ).round(1)

    # Cost per BPM
    if "BPM" in df.columns:
        df["SalaryPerBPM"] = (
            df["Salary"] /
            df["BPM"].replace(0, float("nan"))
        ).round(1)

    # Cost per Point
    if "PTS" in df.columns:
        df["SalaryPerPoint"] = (
            df["Salary"] /
            df["PTS"].replace(0, float("nan"))
        ).round(1)

    # Salary per 36 minutes
    if all(col in df.columns for col in ["Salary", "MPG"]):
        df["SalaryPer36"] = (
            df["Salary"] /
            (df["MPG"].replace(0, float("nan")) * 36)
        ).round(1)

    # Cost per True Shooting %
    if "TS%" in df.columns:
        ts_percent = (df["TS%"] * 100).replace(0, float("nan"))

        df["SalaryPerTS"] = (
            df["Salary"] /
            ts_percent
        ).round(1)


    # remove rows missing salary
    df = df.dropna(subset=["Salary"])

    # remove duplicate/unnecessary merge columns
    columns_to_drop = [
        "Player_key",
        "Player_per_game",
        "Player_advanced",
        "Player_salary",
        "Player_x",
        "Player_y",
        "Team_per_game",
        "Team_advanced",
        "Team_salary"
    ]

    df = df.drop(
        columns=[col for col in columns_to_drop if col in df.columns],
        errors="ignore"
    )

    # remove any duplicated columns that may still exist
    df = df.loc[:, ~df.columns.duplicated()]

    # move important columns to the front
    front_columns = ["Player", "Team", "Salary"]

    remaining_columns = [
        col for col in df.columns
        if col not in front_columns
    ]

    df = df[front_columns + remaining_columns]

    # save processed dataset
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    output_path = PROCESSED_DIR / "final_dataset.csv"

    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"Saved processed dataset to: {output_path}")
    print(f"Final rows: {df.shape[0]}")
    print(f"Final columns: {df.shape[1]}")

    return df


if __name__ == "__main__":
    build_dataset()