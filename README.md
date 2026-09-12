# 📊 Business Intelligence Platform

> **Turn raw business data into actionable insights with Django, Pandas, Machine Learning, and interactive visualization.**

A full-stack **Business Intelligence (BI) web application** that allows users to upload CSV/Excel datasets, automatically clean and analyze the data, calculate business KPIs, detect unusual transactions with Machine Learning, forecast near-term revenue, visualize category performance, and export an analytical PDF report.

---

## ✨ Highlights

| Capability | Implementation |
|---|---|
| 📥 Data Import | CSV, XLSX, XLS |
| 🧹 Data Cleaning | Pandas + NumPy |
| 📈 KPI Analytics | Sales, Profit, Average Discount |
| 📊 Visualization | Chart.js |
| 🤖 Anomaly Detection | Scikit-learn `IsolationForest` |
| 🔮 Revenue Forecasting | Scikit-learn `LinearRegression` |
| 📄 Report Generation | ReportLab PDF |
| 🌐 Web Framework | Django |
| 🗄️ Database | SQLite |
| 🎨 UI | Bootstrap 5 |

---

## 🎯 Project Goal

Business data is often available in spreadsheets but is difficult to interpret quickly.

This project provides a simple workflow:

```text
Raw CSV / Excel
      │
      ▼
┌─────────────────┐
│   Data Upload   │
└────────┬────────┘
         ▼
┌─────────────────┐
│ Data Cleaning   │
│ • Duplicates    │
│ • Column cleanup│
│ • Missing values│
└────────┬────────┘
         ▼
┌─────────────────┐
│ Data Analytics  │
│ • KPIs          │
│ • Categories    │
└────────┬────────┘
         ├──────────────────┐
         ▼                  ▼
┌─────────────────┐  ┌─────────────────┐
│ ML Anomaly      │  │ Revenue         │
│ Detection       │  │ Forecasting     │
└────────┬────────┘  └────────┬────────┘
         └──────────┬──────────┘
                    ▼
          ┌──────────────────┐
          │ Interactive      │
          │ BI Dashboard     │
          └────────┬─────────┘
                   ▼
          ┌──────────────────┐
          │ PDF Report       │
          └──────────────────┘
```

---

## 🚀 Features

### 📥 Dataset Upload

Upload business datasets directly from the web interface.

Supported formats:

- `.csv`
- `.xlsx`
- `.xls`

Uploaded files are stored using Django's `FileField`.

---

### 🧹 Automated Data Cleaning

The analysis service performs basic preprocessing before generating insights:

- Removes duplicate rows
- Trims whitespace from column names
- Detects numeric columns automatically
- Replaces missing numeric values with their column median

This creates a cleaner input for downstream analytics and ML processing.

---

### 📈 Business KPI Dashboard

The dashboard calculates and displays:

- **Total Sales**
- **Net Profit**
- **Average Discount**
- **30-Day Predictive Forecast**

Example dashboard layout:

```text
┌──────────────┬──────────────┬──────────────┬──────────────┐
│ Total Sales  │ Net Profit   │ 30-Day       │ Avg Discount │
│              │              │ Forecast     │              │
├──────────────┴──────────────┴──────────────┴──────────────┤
│                                                          │
│                 Sales by Category                        │
│                                                          │
├───────────────────────────────────────────┬──────────────┤
│                                           │ AI Anomaly   │
│                                           │ Detection    │
└───────────────────────────────────────────┴──────────────┘
```

---

### 📊 Sales Visualization

The platform aggregates sales by the `Category` column and renders an interactive bar chart using **Chart.js**.

This makes it easier to compare revenue contribution across business categories.

---

### 🤖 AI-Powered Anomaly Detection

The application uses Scikit-learn's **Isolation Forest** algorithm to identify unusual transactions.

The model currently analyzes:

```text
Sales
Profit
```

Configuration:

```python
IsolationForest(
    contamination=0.02,
    random_state=42
)
```

The dashboard displays up to the **five highest-sales transactions** identified as anomalies.

> **Note:** The anomaly detector is intended as a portfolio/project demonstration and should be validated and tuned against domain-specific business data before production use.

---

### 🔮 30-Day Revenue Forecast

When `Order Date` and `Sales` are available, the platform:

1. Converts order dates into datetime values.
2. Aggregates sales by day.
3. Creates a numerical day index.
4. Trains a Linear Regression model.
5. Predicts sales for the next 30 days.
6. Sums the predicted daily values into the dashboard forecast.

Current model:

```text
Historical Daily Sales
        │
        ▼
   Day Index ──────► Linear Regression
                          │
                          ▼
                    Next 30 Days
                          │
                          ▼
                   Forecast Total
```

> **Note:** Linear Regression is intentionally simple here. More advanced time-series approaches could improve forecasting performance for real-world data.

---

### 📄 PDF Report Generation

Users can export an analytical PDF report directly from the dashboard.

The report includes:

- Dataset name
- Total Sales
- Net Profit
- Average Discount
- 30-Day Forecast
- Anomaly Detection Summary

Generated report:

```text
Business_Intelligence_Report.pdf
```

---

## 🛠️ Tech Stack

### Backend

- **Python**
- **Django**
- **SQLite**

### Data & Machine Learning

- **Pandas**
- **NumPy**
- **Scikit-learn**
  - Isolation Forest
  - Linear Regression

### Frontend

- **HTML5**
- **Bootstrap 5**
- **JavaScript**
- **Chart.js**

### Reporting

- **ReportLab**

---

## 🏗️ Project Architecture

```text
Bi_platform/
│
├── Bi_platform/
│   ├── settings.py          # Django configuration
│   ├── urls.py              # Root URL routing
│   ├── asgi.py              # ASGI configuration
│   └── wsgi.py              # WSGI configuration
│
├── core/
│   ├── migrations/
│   ├── templates/
│   │   └── core/
│   │       ├── dashboard.html
│   │       └── upload.html
│   ├── models.py            # User + Dataset models
│   ├── services.py          # Data processing + ML logic
│   ├── views.py             # Dashboard, upload, PDF views
│   ├── urls.py              # Application routes
│   └── tests.py
│
├── data_engine/
│   ├── services.py          # Earlier/secondary analytics implementation
│   ├── models.py
│   ├── views.py
│   └── tests.py
│
├── reports/
│   ├── views.py              # Earlier/secondary PDF implementation
│   ├── models.py
│   └── tests.py
│
├── media/
│   └── secure_datasets/     # Uploaded datasets
│
├── manage.py
└── db.sqlite3
```

### Main Application Flow

The currently configured Django project routes the primary user workflow through the `core` application:

```text
Browser
   │
   ├── /
   │     └── Dashboard
   │
   ├── /upload/
   │     └── Dataset Upload
   │
   └── /report/pdf/
         └── PDF Report
```

The main analytics pipeline lives in:

```text
core/services.py
```

---

## 📋 Expected Dataset Format

The analytics pipeline works best with a dataset containing:

| Column | Purpose |
|---|---|
| `Sales` | Revenue/sales calculations |
| `Profit` | Profit calculations + anomaly detection |
| `Discount` | Average discount calculation |
| `Order Date` | Daily aggregation + forecasting |
| `Category` | Category-level visualization |

For example:

```text
Sales | Profit | Discount | Order Date | Category
----------------------------------------------------
261.96 | 41.91 | 0.00 | 2016-11-08 | Furniture
731.94 | 219.58 | 0.00 | 2016-11-08 | Technology
957.58 | -383.03 | 0.20 | 2016-06-12 | Office Supplies
```

Additional columns are allowed; the analysis service selects the fields required for each calculation.

## 🖥️ How to Use

### Step 1 — Open the Dashboard

Launch the Django development server and open the application in your browser.

### Step 2 — Upload Data

Select:

```text
Upload Data
```

Upload a CSV or Excel file.

### Step 3 — Analyze

The application processes the latest uploaded dataset and calculates:

- Sales
- Profit
- Discount
- Category performance
- Anomalies
- Forecast

### Step 4 — Explore the Dashboard

Review the KPI cards, category chart, and anomaly detection panel.

### Step 5 — Export

Click:

```text
Export PDF Report
```

to generate the analytical report.

---

## 🔬 Analytics Pipeline

The core processing function is:

```python
process_and_analyze(filepath)
```

It returns:

```python
kpis
chart_data
anomalies_list
```

### KPI calculation

```python
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
avg_discount = df["Discount"].mean() * 100
```

### Anomaly detection

```python
iso_forest = IsolationForest(
    contamination=0.02,
    random_state=42
)

df["Anomaly"] = iso_forest.fit_predict(
    df[["Sales", "Profit"]]
)
```

### Forecasting

```python
model = LinearRegression()
model.fit(X, y)

future_predictions = model.predict(future_X)
```

---

## 🔐 Security & Production Notes

The repository is currently configured as a **development/portfolio project**.

Before production deployment, the following should be addressed:

- Move `SECRET_KEY` to environment variables.
- Set `DEBUG = False`.
- Configure `ALLOWED_HOSTS`.
- Add proper authentication to protected workflows.
- Enforce role-based permissions for `ADMIN`, `ANALYST`, and `VIEWER`.
- Validate uploaded files more strictly.
- Add upload size limits.
- Store uploaded files with appropriate access controls.
- Configure secure HTTPS settings.
- Replace development SQLite with PostgreSQL for larger deployments.
- Avoid creating a fixed `admin` user automatically during uploads.
- Add robust error handling for malformed datasets.
- Add comprehensive automated tests.

---

## ⚠️ Current Limitations

This project is a functional BI portfolio implementation, but there are areas that can be improved:

- The dashboard analyzes the latest uploaded dataset.
- Forecasting uses simple Linear Regression rather than a dedicated time-series model.
- Anomaly detection currently uses only `Sales` and `Profit`.
- Automated test coverage is minimal.
- The repository does not currently include a generated `requirements.txt`.
- Authentication/authorization is not fully integrated into the main dashboard flow.
- PDF reporting is intentionally lightweight.
- SQLite is currently used for development.

---

## 🗺️ Roadmap

### Version 1 — Current

- [x] CSV upload
- [x] Excel upload
- [x] Data cleaning
- [x] KPI dashboard
- [x] Category visualization
- [x] Isolation Forest anomaly detection
- [x] 30-day forecasting
- [x] PDF report generation

### Version 2 — Planned

- [ ] User authentication
- [ ] Role-based access control
- [ ] Dataset history
- [ ] Dataset selector
- [ ] Interactive filters
- [ ] Date-range filtering
- [ ] More dashboard KPIs
- [ ] Better error messages
- [ ] Dataset validation

### Version 3 — Advanced

- [ ] Advanced time-series forecasting
- [ ] More ML-based anomaly features
- [ ] Interactive drill-down analytics
- [ ] Excel report export
- [ ] Scheduled reports
- [ ] PostgreSQL
- [ ] Docker
- [ ] Cloud deployment
- [ ] Automated CI/CD
- [ ] Comprehensive unit/integration testing

---

## 💡 What I Learned

Building this project helped strengthen practical skills in:

- 🐍 Python application development
- 🌐 Django architecture
- 📁 File upload handling
- 🧹 Data preprocessing
- 📊 Business analytics
- 🤖 Machine Learning integration
- 📈 Data visualization
- 🔮 Predictive modelling
- 📄 Dynamic PDF generation
- 🗄️ Database-backed web applications
- 🔗 Connecting backend analytics with frontend dashboards

Most importantly, the project demonstrates how **data engineering, analytics, machine learning, and web development can work together in a single application**.

---

## 📸 Screenshots

Add screenshots of the actual application here after pushing the project to GitHub.

Recommended screenshots:

```text
docs/
├── dashboard.png
├── upload.png
└── report.png
```

Then add them to this README:

```markdown
## 📸 Screenshots

### Dashboard
![BI Dashboard](docs/dashboard.png)

### Dataset Upload
![Dataset Upload](docs/upload.png)

### PDF Report
![PDF Report](docs/report.png)
```

---

## 🧪 Testing

The project contains Django test modules in the application directories.

Run:

```bash
python manage.py test
```

For a production-ready version, expand coverage to include:

- File validation
- Data cleaning
- KPI calculations
- Anomaly detection
- Forecasting
- PDF generation
- Upload workflow
- Permission checks

---

## 🤝 Contributing

Contributions and improvements are welcome.

```text
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test the changes
5. Commit your work
6. Open a Pull Request
```

Example:

```bash
git checkout -b feature/improved-forecasting
git add .
git commit -m "Add improved forecasting model"
git push origin feature/improved-forecasting
```

---

## 📜 License

No license file is currently included.

If you plan to make this repository public, consider adding an appropriate open-source license such as MIT.

---

## 👨‍💻 Author

**Your Name**

> Built with Python, Django, Pandas, Scikit-learn, Chart.js, Bootstrap, and ReportLab.

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

---

### 🔖 Topics

```text
python
django
business-intelligence
data-analytics
machine-learning
pandas
numpy
scikit-learn
isolation-forest
linear-regression
data-visualization
chartjs
bootstrap
reportlab
sqlite
dashboard
```
