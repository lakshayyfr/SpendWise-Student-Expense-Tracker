"""Core functions for SpendWise student expense tracking."""
from pathlib import Path
import pandas as pd

COLUMNS = ["date", "category", "description", "amount"]

def load_expenses(path="data/expenses.csv"):
    file_path = Path(path)
    if not file_path.exists():
        return pd.DataFrame(columns=COLUMNS)
    df = pd.read_csv(file_path)
    if df.empty:
        return pd.DataFrame(columns=COLUMNS)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df = df.dropna(subset=["date", "amount"])
    return df

def save_expenses(df, path="data/expenses.csv"):
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    output = df.copy()
    output["date"] = pd.to_datetime(output["date"]).dt.strftime("%Y-%m-%d")
    output.to_csv(file_path, index=False)

def monthly_summary(df):
    if df.empty:
        return pd.DataFrame(columns=["category", "amount"])
    return df.groupby("category", as_index=False)["amount"].sum().sort_values("amount", ascending=False)

def total_for_month(df, year, month):
    if df.empty:
        return 0.0
    selected = df[(df["date"].dt.year == year) & (df["date"].dt.month == month)]
    return float(selected["amount"].sum())
