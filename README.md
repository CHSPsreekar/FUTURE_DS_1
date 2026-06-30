# Superstore Sales Analysis

This project analyzes the Superstore sales dataset and provides a small dashboard for business insights.

## Files

- `data/analysis.py` - Python script for data cleaning, chart generation, and business insight summaries.
- `data/dashboard.py` - Dash web app for interactive visualization of sales trends, top products, category share, and regional profit.
- `data/superstore.csv` - Dataset used for analysis.

## What this project answers

- Which categories generate the most revenue?
- Which regions are most profitable?
- Which products are top performers?
- Where the business should focus to grow faster.

## How to run

1. Open a terminal in `e:\internship\data`.
2. Run the analysis script:
   ```powershell
   py analysis.py
   ```
3. Run the dashboard app:
   ```powershell
   py dashboard.py
   ```
4. Open the Dash app in your browser at `http://127.0.0.1:8050`.

## Notes

- `dashboard.py` now includes an interactive dashboard with filters for Category, Region, and Date Range.
- The dashboard displays business KPIs, monthly sales trend, top products, category share, region profit, and category profit.
- `analysis.py` prints top business metrics and recommendations in addition to charts.
