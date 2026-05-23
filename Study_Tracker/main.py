try:
    import pandas as pd
except ModuleNotFoundError as e:
    raise ModuleNotFoundError(
        "pandas is not installed. Install it with: pip install -r requirements.txt"
    ) from e

import matplotlib.pyplot as plt
from datetime import datetime
import os

FILE_NAME = "study_data.csv"

EXPECTED_COLUMNS = ["Date", "Subject", "Hours"]


def _ensure_csv_schema():
    """Ensure CSV has a header row with Date/Subject/Hours.

    If study_data.csv exists but is malformed (e.g., missing headers), this
    function recreates it so stats/graph work.
    """
    if not os.path.exists(FILE_NAME):
        df = pd.DataFrame(columns=EXPECTED_COLUMNS)
        df.to_csv(FILE_NAME, index=False)
        return

    # Validate current schema
    try:
        df = pd.read_csv(FILE_NAME)
    except Exception:
        df = None

    if df is None or not set(EXPECTED_COLUMNS).issubset(set(df.columns)):
        # Recreate malformed CSV
        df = pd.DataFrame(columns=EXPECTED_COLUMNS)
        df.to_csv(FILE_NAME, index=False)


def add_session():
    _ensure_csv_schema()

    subject = input("Enter subject name: ")
    hours = float(input("Enter study hours: "))
    date = datetime.now().strftime("%Y-%m-%d")

    new_data = pd.DataFrame({
        "Date": [date],
        "Subject": [subject],
        "Hours": [hours],
    })

    # Append without header (CSV already has header)
    new_data.to_csv(FILE_NAME, mode="a", header=False, index=False)
    print("Study session added successfully!")


def view_sessions():
    _ensure_csv_schema()
    df = pd.read_csv(FILE_NAME)
    print(df)


def _validate_and_clean():
    df = pd.read_csv(FILE_NAME)
    if not set(EXPECTED_COLUMNS).issubset(set(df.columns)):
        print(
            f"\nCSV schema mismatch in {FILE_NAME}. Expected columns {EXPECTED_COLUMNS}, got {list(df.columns)}."
        )
        print("Fix: delete/repair study_data.csv or restart and use option 1.")
        return None

    df["Hours"] = pd.to_numeric(df["Hours"], errors="coerce")
    df = df.dropna(subset=["Hours"])
    return df


def show_statistics():
    _ensure_csv_schema()
    df = _validate_and_clean()
    if df is None:
        return

    if df.empty:
        print("\nNo valid study sessions found to compute statistics.")
        return

    total_hours = df["Hours"].sum()
    print(f"\nTotal Study Hours: {total_hours}")

    subject_stats = df.groupby("Subject")["Hours"].sum().sort_values(ascending=False)
    print("\nSubject-wise Hours:")
    print(subject_stats)


def generate_graph():
    _ensure_csv_schema()
    df = _validate_and_clean()
    if df is None:
        return

    if df.empty:
        print("\nNo valid study sessions found to generate a graph.")
        return

    subject_stats = df.groupby("Subject")["Hours"].sum().sort_values(ascending=False)

    ax = subject_stats.plot(kind="bar")
    ax.set_title("Study Hours by Subject")
    ax.set_xlabel("Subject")
    ax.set_ylabel("Hours")

    plt.tight_layout()
    plt.show()


while True:
    print("\n--- Study Tracker ---")
    print("1. Add Study Session")
    print("2. View Sessions")
    print("3. Show Statistics")
    print("4. Generate Graph")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_session()
    elif choice == "2":
        view_sessions()
    elif choice == "3":
        show_statistics()
    elif choice == "4":
        generate_graph()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")

