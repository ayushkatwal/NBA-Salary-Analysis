import pandas as pd
from pathlib import Path


def scrape_salary_data() -> pd.DataFrame:
    url = "https://www.basketball-reference.com/contracts/players.html"

    print(f"Scraping salary data from: {url}")

    tables = pd.read_html(url)
    df = tables[0]

    # flatten multi-level columns if basketball reference gives grouped headers
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [
            col[-1] if col[-1] else col[0]
            for col in df.columns
        ]

    # remove repeated header rows
    df = df[df["Player"] != "Player"]

    # keep only player, team, and 2025-26 salary
    df = df[["Player", "Tm", "2025-26"]]

    # rename columns
    df = df.rename(columns={
        "Tm": "Team",
        "2025-26": "Salary"
    })

   # clean salary formatting
    df["Salary"] = (
        df["Salary"]
        .astype(str)
        .replace(r"[\$,]", "", regex=True)
    )

    df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

    # drop rows without salary
    df = df.dropna(subset=["Salary"])

    # save output
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "salaries_2026.csv"
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")
    return df


if __name__ == "__main__":
    scrape_salary_data()