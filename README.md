# Business Intelligence Platform

A Django web app that turns a CSV or Excel sales file into KPIs, a category chart, unusual-transaction flags, a 30-day revenue forecast and a PDF report.

![BI dashboard with sample data](docs/dashboard.png)

*The screenshot uses made-up sample data.*

## Features

- Upload `.csv`, `.xlsx` or `.xls` files
- Cleaning with Pandas: removes duplicate rows, trims column names, fills missing numbers with the median
- Total sales, net profit and average discount
- Sales by category, drawn with Chart.js
- Unusual transactions found with Isolation Forest (Sales and Profit)
- 30-day forecast with Linear Regression
- PDF summary report with ReportLab
- A file that can’t be analysed shows an error and is not kept

## How it works

```
Upload -> Pandas cleaning -> KPIs + Isolation Forest + Linear Regression -> Dashboard -> PDF report
```

## Tech stack

Python, Django, Pandas, NumPy, scikit-learn, ReportLab, Chart.js, Bootstrap 5, SQLite

## Run locally (Windows PowerShell)

```powershell
git clone https://github.com/RushiDoke/AI-Powered-Business-Intelligence-Platform.git
cd AI-Powered-Business-Intelligence-Platform
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r Requirements.txt
$env:DEBUG="True"
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000 and choose **Upload Data**.

## Expected columns

| Column | Used for |
|---|---|
| `Sales` | Totals, chart, anomalies, forecast |
| `Profit` | Net profit, anomalies |
| `Discount` | Average discount, as a fraction (0.1 means 10%) |
| `Order Date` | Forecast (needs more than 10 different dates) |
| `Category` | Sales by category (needs `Sales` too) |

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `DEBUG` | `False` | Set to `True` for local development |
| `SECRET_KEY` | development placeholder | Set a long random value when deploying |
| `ALLOWED_HOSTS` | `127.0.0.1,localhost` | Comma-separated host names |

## Limitations

- No login: anyone who can open the app can upload and view data
- Only the most recently uploaded file is analysed
- The forecast is a simple straight-line baseline, not a full time-series model
- Anomaly detection assumes about 2% of rows are unusual
- No automated tests yet
- Built as a portfolio project, not for sensitive business data

## Author

**Rushikesh Doke**, [GitHub](https://github.com/RushiDoke)