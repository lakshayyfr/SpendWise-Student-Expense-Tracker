import json
from pathlib import Path
from datetime import date
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from expense_tracker import load_expenses, save_expenses, total_for_month, monthly_summary

st.set_page_config(page_title="SpendWise | Student Expense Tracker", page_icon="💸", layout="wide")
DATA_PATH = "data/expenses.csv"
BUDGET_PATH = Path("data/budget.json")
CATEGORIES = ["Food", "Transport", "College", "Shopping", "Entertainment", "Bills", "Health", "Other"]

st.title("💸 SpendWise")
st.caption("A simple student expense tracker with monthly budget insights.")

df = load_expenses(DATA_PATH)
if "expenses" not in st.session_state:
    st.session_state.expenses = df.copy()
df = st.session_state.expenses.copy()
df["date"] = pd.to_datetime(df["date"])

with st.sidebar:
    st.header("Navigation")
    page = st.radio("Choose a page", ["Dashboard", "Add Expense", "Manage Expenses", "Budget Settings"])
    st.divider()
    st.caption("SpendWise • Student Capstone Project")

if page == "Dashboard":
    today = date.today()
    chosen_month = st.selectbox("Month", list(range(1,13)), index=today.month-1, format_func=lambda m: date(2000,m,1).strftime("%B"))
    chosen_year = st.number_input("Year", min_value=2020, max_value=2100, value=today.year, step=1)
    month_df = df[(pd.to_datetime(df["date"]).dt.year == chosen_year) & (pd.to_datetime(df["date"]).dt.month == chosen_month)] if not df.empty else df
    total = float(month_df["amount"].sum()) if not month_df.empty else 0.0
    try:
        budget = float(json.loads(BUDGET_PATH.read_text()).get("monthly_budget", 5000))
    except Exception:
        budget = 5000.0
    remaining = budget - total
    c1,c2,c3 = st.columns(3)
    c1.metric("Total Spent", f"₹{total:,.0f}")
    c2.metric("Monthly Budget", f"₹{budget:,.0f}")
    c3.metric("Budget Remaining", f"₹{remaining:,.0f}", delta=f"{remaining:,.0f} vs budget")
    st.progress(min(max(total / budget, 0.0), 1.0) if budget > 0 else 0.0)
    left,right = st.columns(2)
    with left:
        st.subheader("Spending by Category")
        if not month_df.empty:
            summary = month_df.groupby("category")["amount"].sum().sort_values(ascending=False)
            fig, ax = plt.subplots()
            ax.pie(summary.values, labels=summary.index, autopct="%1.0f%%", startangle=90)
            ax.axis("equal")
            st.pyplot(fig)
            plt.close(fig)
        else:
            st.info("No expenses for this month yet.")
    with right:
        st.subheader("Daily Spending")
        if not month_df.empty:
            daily = month_df.groupby(pd.to_datetime(month_df["date"]).dt.day)["amount"].sum()
            fig, ax = plt.subplots()
            ax.bar(daily.index.astype(str), daily.values)
            ax.set_xlabel("Day of month")
            ax.set_ylabel("Amount (₹)")
            st.pyplot(fig)
            plt.close(fig)
        else:
            st.info("Add expenses to see your daily chart.")
    st.subheader("Recent Expenses")
    recent = month_df.sort_values("date", ascending=False).head(10).copy()
    recent["date"] = recent["date"].dt.strftime("%d-%m-%Y")
    st.dataframe(recent, use_container_width=True, hide_index=True)
    st.download_button("Download this month's CSV", month_df.to_csv(index=False).encode("utf-8"), "spendwise_monthly_expenses.csv", "text/csv")

elif page == "Add Expense":
    st.subheader("Add a new expense")
    with st.form("add_expense", clear_on_submit=True):
        expense_date = st.date_input("Date", value=date.today())
        category = st.selectbox("Category", CATEGORIES)
        description = st.text_input("Description")
        amount = st.number_input("Amount (₹)", min_value=1.0, step=10.0)
        submitted = st.form_submit_button("Add Expense")
    if submitted:
        new_row = pd.DataFrame([[pd.Timestamp(expense_date), category, description.strip(), amount]], columns=["date","category","description","amount"])
        st.session_state.expenses = pd.concat([st.session_state.expenses, new_row], ignore_index=True)
        save_expenses(st.session_state.expenses, DATA_PATH)
        st.success("Expense added!")
        st.rerun()

elif page == "Manage Expenses":
    st.subheader("Manage expenses")
    if df.empty:
        st.info("No expenses saved yet.")
    else:
        display_df = df.sort_values("date", ascending=False).copy()
        display_df["date"] = display_df["date"].dt.strftime("%d-%m-%Y")
        st.dataframe(display_df, use_container_width=True, hide_index=True)
        idx = st.number_input("Row number to delete (shown in current data order)", min_value=1, max_value=len(df), step=1)
        if st.button("Delete selected row"):
            updated = df.drop(df.index[int(idx)-1]).reset_index(drop=True)
            st.session_state.expenses = updated
            save_expenses(updated, DATA_PATH)
            st.success("Expense deleted.")
            st.rerun()

else:
    st.subheader("Monthly budget")
    try:
        current_budget = float(json.loads(BUDGET_PATH.read_text()).get("monthly_budget", 5000))
    except Exception:
        current_budget = 5000.0
    new_budget = st.number_input("Set your monthly budget (₹)", min_value=0.0, value=current_budget, step=500.0)
    if st.button("Save Budget"):
        BUDGET_PATH.parent.mkdir(parents=True, exist_ok=True)
        BUDGET_PATH.write_text(json.dumps({"monthly_budget": new_budget}, indent=2))
        st.success("Budget saved.")
