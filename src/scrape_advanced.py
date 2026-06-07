import pandas as pd
from pathlib import Path
import unicodedata


def scrape_advanced_stats(season: int = 2026) -> pd.DataFrame:

    # scrape advanced stats from basketball reference from the 2025-26 NBA season

    url = f"https://www.basketball-reference.com/leagues/NBA_{season}_advanced.html"

    print(f"Scraping per-game stats from: {url}")

    tables = pd.read_html(url)
    df = tables[0]

    # remove repeated header rows inside the table
    df = df[df["Player"] != "Player"]

    # remove ranking column if it exists
    if "Rk" in df.columns:
        df = df.drop(columns=["Rk"])
    
    if "Awards" in df.columns:
        df = df.drop(columns=["Awards"])

    # detect team column name
    team_col = "Tm" if "Tm" in df.columns else "Team"

    # convert numeric columns
    for col in df.columns:
        if col not in ["Player", "Player_clean", "Team", "Tm", "Pos"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # handle traded players
    # basketball reference uses 2TM, 3TM, 4TM, etc. for combined rows
    multi_team_mask = df[team_col].astype(str).str.contains(r"^\d+TM$", regex=True)

    multi_team_players = df.loc[multi_team_mask, "Player"].unique()

    # keep the combined multi-team row and remove individual team rows for those players
    df = df[
        multi_team_mask
        | ~df["Player"].isin(multi_team_players)
    ]

    # save output
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / f"advanced_{season}.csv"
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"Saved per-game stats to: {output_path}")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")
    print(f"Multi-team players cleaned: {len(multi_team_players)}")

    return df


if __name__ == "__main__":
    scrape_advanced_stats(2026)