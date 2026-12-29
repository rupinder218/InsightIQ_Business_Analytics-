# InsightIQ 2.0
### Dynamic Business Intelligence & Data Analytics Platform

**Project Domain:** Business Intelligence & Data Analytics  
**Project Type:** Interactive Data Analytics Application  
**Version:** 2.0  
**Status:** Prototype Completed

## 1. Project Overview

InsightIQ 2.0 is an interactive data analytics platform developed using Python and Streamlit. It enables users to upload CSV and Excel datasets and explore their data through automated profiling, data quality assessment, data cleaning, interactive visualisations, automated insights and basic trend-based forecasting.

The platform aims to simplify the initial stages of data analysis by bringing multiple analytical operations together in a single interface.

## 2. Key Features

- **Dataset Profiling:** Displays dataset dimensions, column information, data types and statistical summaries.
- **Data Quality Assessment:** Identifies missing values, duplicate records and unique values across columns.
- **Interactive Data Analysis:** Generates histograms, category-wise comparisons and numerical relationship charts.
- **Automated Insights:** Identifies descriptive patterns, summary statistics, correlations and selected business metrics.
- **Data Cleaning:** Supports duplicate removal and handling of missing values.
- **Predictive Analytics:** Generates basic future trend projections using linear regression.
- **Data Export:** Allows users to download cleaned datasets and forecast results.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive application interface |
| Pandas | Data processing and manipulation |
| NumPy | Numerical computations and trend fitting |
| Plotly | Interactive data visualisations |
| OpenPyXL | Excel file handling |

## 4. Application Workflow

1. Upload a CSV or Excel dataset.
2. Explore the dataset profile and data quality report.
3. Review statistical summaries and data previews.
4. Perform interactive data analysis.
5. Generate automated insights.
6. Apply selected data-cleaning operations.
7. Generate trend-based forecasts.
8. Download the resulting datasets and forecast outputs.

## 5. Project Structure

```text
InsightIQ_2.0/
│
├── app.py
├── requirements.txt
├── README.md
└── .venv/
```

## 6. Installation and Execution

**Prerequisites:** Python 3.10 or later.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

The application will open in a local browser.

## 7. Analytical Approach

InsightIQ 2.0 uses descriptive statistical analysis, aggregation, correlation analysis and linear trend fitting to explore uploaded datasets.

The forecasting module uses historical aggregated values to estimate future trends. These projections are exploratory and should not be treated as guaranteed predictions.

Automated insights are based on detected patterns in the available data and should be interpreted in their dataset context.

## 8. Limitations

- Forecasting currently uses a basic linear trend approach.
- Automated insights are primarily descriptive rather than domain-specific predictive models.
- Data-cleaning operations use median-based numerical imputation and mode-based categorical imputation for eligible columns.
- Forecast quality depends on the quantity and quality of historical data.

## 9. Future Scope

- Integration of machine-learning forecasting models.
- Advanced anomaly detection.
- More intelligent automatic chart recommendations.
- Expanded data-cleaning strategies.
- Deployment for wider accessibility.

---

**InsightIQ 2.0 — Making Data Analysis More Accessible.**