import pandas as pd
from pathlib import Path

# Path to Excel file
# FILE_PATH = Path("data/internship_log.xlsx")
FILE_PATH = Path(__file__).resolve().parents[2] / "data" / "internship_log.xlsx"


def load_data():
    """
    Load internship log data.
    If file doesn't exist, create an empty one with required columns.
    """
    if not FILE_PATH.exists():
        df = pd.DataFrame(columns=[
            "week_no",
            "start_date",
            "end_date",
            "project",
            "description",
            "tools",
            "department"
        ])
        df.to_excel(FILE_PATH, index=False)

    return pd.read_excel(FILE_PATH)


def save_data(df):
    """
    Save DataFrame back to Excel.
    """
    df.to_excel(FILE_PATH, index=False)


def get_all_logs():
    """
    Return all internship logs as list of dictionaries.
    """
    df = load_data()
    return df.to_dict(orient="records")


def add_log(entry: dict):
    """
    Add a new internship log entry.
    """
    df = load_data()
    df = pd.concat([df, pd.DataFrame([entry])], ignore_index=True)
    save_data(df)
    return {"status": "success", "message": "Log added successfully"}