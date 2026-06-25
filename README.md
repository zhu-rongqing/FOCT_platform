# FOCT Platform

FOCT Platform is a Streamlit application for machine learning experiment data analysis.

## Current Features

- Upload CSV, Excel, and JSON files
- Preview datasets and inspect missing values
- Save basic cleaned datasets
- Build 2D line charts with one or more Y series
- Create experiment metadata records
- Evaluate regression predictions with MAE, MSE, RMSE, and R2
- Export lightweight CSV and HTML reports

## Start

```powershell
cd C:\Users\25731\Desktop\FOCT_platform
.\.venv\Scripts\Activate.ps1
python -m streamlit run app.py
```

If the virtual environment is not active, this also works when dependencies are installed globally:

```powershell
python -m streamlit run app.py
```

## First Workflow

1. Open Data Management and upload a CSV or Excel file.
2. Open Data Analysis to inspect shape, types, missing cells, and numeric stats.
3. Open Line Charts, choose an X column and one or more Y columns, then view the 2D chart.
4. Open Experiment Management to create a record for the dataset and model notes.
5. Open Report Export to create a simple CSV or HTML summary.
