# InsightIQ – Business Intelligence & Sales Analytics Platform

## Project Overview
InsightIQ is a business intelligence and sales analytics project developed to explore retail sales performance, identify profitability patterns, and present actionable insights through an interactive Power BI dashboard.

## Project Objectives
- Analyze overall sales and profitability.
- Evaluate product category and sub-category performance.
- Examine monthly sales trends.
- Investigate the relationship between discount levels and profitability.
- Develop an interactive dashboard for business decision-making.

## Dataset
The project uses the Global Superstore dataset (2011–2014), obtained from Kaggle.

The dataset contains retail transaction information, including orders, customers, products, sales, discounts, shipping, and profit.

## Tools & Technologies
- Python
- Pandas and NumPy
- Matplotlib
- Jupyter Notebook
- Microsoft Power BI
- GitHub

## Project Structure
- `data/` – Original and cleaned datasets.
- `notebooks/` – Python data cleaning and analysis.
- `documentation/` – Project planning and data dictionary.
- `visualizations/` – Analytical charts.
- `dashboard/` – Power BI dashboard.

## Key Findings
- Technology generated the highest sales and total profit among the three product categories.
- The Tables sub-category recorded an overall loss.
- Higher discount levels were associated with lower profit margins for Tables.
- The overall profit margin was approximately 11.61%.

## Dashboard
The Power BI dashboard presents key performance indicators, category-wise sales, monthly sales trends, and discount-related profitability analysis.

## Project Status
Initial analytics and dashboard prototype completed.

## Additional Application – InsightIQ 2.0

InsightIQ 2.0 extends the original sales analytics project into a dynamic, interactive data analytics application.

Unlike the original Power BI dashboard, this version allows users to upload their own CSV or Excel datasets and perform automated analysis.

### Key Features
- Dataset profiling and structural analysis
- Data quality assessment
- Statistical summaries
- Interactive data visualizations
- Automated analytical insights
- Data cleaning and cleaned dataset export
- Linear trend-based forecasting
- Forecast results and CSV downloads

### Technology Stack
Python, Streamlit, Pandas, NumPy, Plotly and OpenPyXL.

### Live Application
[Open InsightIQ 2.0 – Streamlit App](https://dvrq9wudc7qztegh6wfjql.streamlit.app/)

[InsightIQ 1.0 - Power BI Dashboard](https://app.powerbi.com/groups/me/reports/4c27fa74-57c6-4f88-b204-a277d1f34a38/7f9d2f6c7c5c2294cd3c?experience=power-bi)

Power BI Access Note: The dashboard is published to Power BI Service, but public access is restricted by the institution's administrator. The .pbix file is available in the dashboard folder for viewing through Power BI Desktop.

### Deployment Note
InsightIQ 2.0 is deployed using Streamlit Community Cloud.

## Project Versions

| Aspect | InsightIQ 1.0 | InsightIQ 2.0 |
|---|---|---|
| Platform | Power BI | Streamlit |
| Data Source | Global Superstore dataset | User-uploaded CSV and Excel files |
| Core Functionality | Retail sales and profitability analysis | Dynamic dataset analysis and profiling |
| Data Processing | Python-based preprocessing | Interactive data cleaning |
| Analytical Features | Sales trends, category performance and discount impact | Statistical analysis, automated insights and forecasting |
| Outputs | Interactive business dashboard | Visualizations, cleaned datasets and forecast downloads |
