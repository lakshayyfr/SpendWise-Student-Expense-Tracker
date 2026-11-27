# SpendWise — Student Expense Tracker

SpendWise is a beginner-friendly Python capstone project that helps students record expenses, monitor a monthly budget, and understand spending patterns through charts.

## Features
- Add expenses with date, category, description, and amount
- View monthly total, budget, and remaining amount
- Category-wise pie chart and daily spending chart
- Manage and delete saved expenses
- Download monthly expense data as CSV
- Local CSV and JSON storage

## Technologies
Python, Streamlit, Pandas, Matplotlib, CSV, JSON

## Project Structure
```text
SpendWise_Student_Expense_Tracker/
├── app.py
├── expense_tracker.py
├── requirements.txt
├── README.md
├── data/
│   ├── expenses.csv
│   └── budget.json
├── outputs/
│   ├── monthly_summary.csv
│   └── summary.txt
├── ss/
│   └── dashboard.png
└── docs/
    ├── SpendWise_Project_Report.pdf
    └── GitHub_Upload_Guide.md
```

## Run the project
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Ubuntu/WSL: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
The app normally opens at `http://localhost:8501`.

## Sample data
`data/expenses.csv` contains fictional sample expenses for demonstration. Replace it with your own test data if needed. Do not upload personal financial information.

## Capstone workflow
1. Load expense records from CSV.
2. Validate date and amount fields.
3. Calculate monthly and category totals.
4. Display summary metrics and charts.
5. Save expense records locally and allow CSV export.

## Author
Lakshay Saini | B.Tech CSE (AI & ML) | K.R. Mangalam University

## Evidence
The ss folder contains actual demonstration screenshots from separate snapshots; outputs contains original sample results.
