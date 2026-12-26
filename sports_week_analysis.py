"""Sports Week Results: a beginner-friendly Python and Pandas project.

Student: Zobia Riaz (Roll No 24), Data Science, 5th Semester
University of Malakand. Instructor: Mr Adnan Bacha

Run:  python sports_week_analysis.py
      python sports_week_analysis.py another_file.csv
"""
import sys
from pathlib import Path

import pandas as pd

from html_report import build_report
from pdf_report import build_pdf

# ---------- Settings (variables, a list and a dictionary) ----------
FOLDER = Path(__file__).parent
COLUMNS = ["event", "player", "department", "position", "points"]  # list
TEXT_COLUMNS = ["event", "player", "department"]
POINTS_FOR_POSITION = {1: 10, 2: 8, 3: 6}                          # dictionary
POSITION_FOR_POINTS = {10: 1, 8: 2, 6: 3}


def load_data(path):
    """Read the CSV file and check that it has the columns we need."""
    if not path.exists():
        sys.exit(f"Error: file not found: {path}")
    data = pd.read_csv(path)

    # Accept column names such as " Event " or "PLAYER".
    data.columns = [name.strip().lower() for name in data.columns]

    missing = []
    for column in COLUMNS:  # loop
        if column not in data.columns:
            missing.append(column)
    if missing:
        sys.exit(f"Error: missing columns: {', '.join(missing)}")
    return data[COLUMNS]


def explore_data(data):
    """Take a first look at the raw data."""
    print("\n--- First 5 rows: head() ---")
    print(data.head())
    print("\n--- Column information: info() ---")
    data.info()
    print("\n--- Number summary: describe() ---")
    print(data.describe())


def clean_data(data):
    """Fix text, data types, missing values and duplicates."""
    data = data.copy()
    print("\n--- Cleaning ---")
    print("Missing values before cleaning:", int(data.isna().sum().sum()))

    # 1. Remove extra spaces and use the same capital letters everywhere.
    for column in TEXT_COLUMNS:
        data[column] = data[column].astype("string").str.strip().str.title()
        data[column] = data[column].replace("", pd.NA)
    # title() turns "100m" into "100M", so change it back.
    data["event"] = data["event"].str.replace(r"(\d+)M\b", r"\1m", regex=True)

    # 2. Turn position and points into numbers. Bad values become missing.
    for column in ["position", "points"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    # 3. Keep only valid positions (1, 2, 3) and points (10, 8, 6).
    data["position"] = data["position"].where(data["position"].isin(list(POINTS_FOR_POSITION)))
    data["points"] = data["points"].where(data["points"].isin(list(POSITION_FOR_POINTS)))

    # 4. Position and points depend on each other, so one can fill the other.
    data["points"] = data["points"].fillna(data["position"].map(POINTS_FOR_POSITION))
    data["position"] = data["position"].fillna(data["points"].map(POSITION_FOR_POINTS))

    # 5. Remove rows that still have missing values, then duplicate rows.
    rows_before = len(data)
    data = data.dropna()
    print("Rows removed (missing values):", rows_before - len(data))

    rows_before = len(data)
    data = data.drop_duplicates(subset=["event", "player", "department"])
    print("Rows removed (duplicates):", rows_before - len(data))

    data = data.astype({"position": int, "points": int}).reset_index(drop=True)
    print("Clean rows:", len(data))
    return data


def get_category(position):
    """Give each result a performance category (if / elif / else)."""
    if position == 1:
        return "Winner"
    elif position == 2:
        return "Runner-up"
    else:
        return "Third Place"


def department_standings(data):
    """Question 1: rank departments by total points."""
    table = data.groupby("department", as_index=False).agg(
        total_points=("points", "sum"),
        average_points=("points", "mean"),
        entries=("player", "count"),
    )
    # Filtering: count the winners (1st places) in each department.
    winners = data[data["position"] == 1].groupby("department").size()
    table["first_places"] = table["department"].map(winners).fillna(0).astype(int)

    table["average_points"] = table["average_points"].round(2)
    table = table.sort_values(
        ["total_points", "first_places", "department"], ascending=[False, False, True]
    )
    # Departments with equal points and equal 1st places share a rank.
    scores = list(zip(table["total_points"], table["first_places"]))
    table.insert(0, "rank", [scores.index(score) + 1 for score in scores])
    return table


def top_scorers(data):
    """Question 2: find the highest-scoring player, or players if tied."""
    totals = data.groupby(["player", "department"], as_index=False).agg(
        total_points=("points", "sum"),
        events_played=("event", "nunique"),
    )
    highest = totals["total_points"].max()
    best = totals[totals["total_points"] == highest]
    return best.sort_values(["department", "player"])


def events_per_department(data):
    """Question 3: how many different events did each department play?"""
    table = data.groupby("department", as_index=False).agg(
        number_of_events=("event", "nunique"),
        events=("event", lambda names: ", ".join(sorted(names.unique()))),
    )
    return table.sort_values(["number_of_events", "department"], ascending=[False, True])


def save_csv(table, filename):
    table.to_csv(FOLDER / filename, index=False)
    print("Saved", filename)


def search_menu(data):
    """Let the user look up one department. Wrong input is handled safely."""
    departments = sorted(data["department"].unique())
    while True:
        print("\nSee a department's results:")
        for number, name in enumerate(departments, start=1):
            print(f"  {number}. {name}")
        try:
            choice = input("Enter a number (or q to quit): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if choice == "q":
            break
        elif choice in [str(n) for n in range(1, len(departments) + 1)]:
            name = departments[int(choice) - 1]
            results = data[data["department"] == name]  # filtering
            print(results.sort_values("points", ascending=False).to_string(index=False))
        else:
            print(f"Invalid input. Type a number from 1 to {len(departments)}, or q.")


def main():
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    else:
        path = FOLDER / "sports_week_results.csv"

    raw = load_data(path)
    explore_data(raw)

    data = clean_data(raw)
    if data.empty:
        sys.exit("Error: no valid records left after cleaning.")
    data["performance_category"] = data["position"].apply(get_category)

    standings = department_standings(data)
    scorers = top_scorers(data)
    events = events_per_department(data)

    print("\n--- Question 1: Department standings ---")
    print(standings.to_string(index=False))

    print("\n--- Question 2: Top scorer ---")
    if len(scorers) == 1:
        print("The top-scoring player is:")
    else:
        print(f"{len(scorers)} players are tied for the highest score:")
    print(scorers.to_string(index=False))

    print("\n--- Question 3: Events per department ---")
    print(events.to_string(index=False))

    print("\n--- Exporting ---")
    save_csv(data, "cleaned_sports_week_results.csv")
    save_csv(standings, "department_standings.csv")
    save_csv(scorers, "top_scorers.csv")
    save_csv(events, "events_per_department.csv")
    build_report(FOLDER / "index.html", data, standings, scorers, events)
    print("Saved index.html")
    build_pdf(FOLDER / "sports_week_report.pdf", data, standings, scorers, events)
    print("Saved sports_week_report.pdf")

    search_menu(data)


if __name__ == "__main__":
    main()
