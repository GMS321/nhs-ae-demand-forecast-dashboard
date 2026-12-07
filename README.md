# NHS A&E Demand Forecast and Trust Pressure Dashboard

An end-to-end analytics and machine learning project on NHS England A&E data: cleaning 34 months of provider-level data, forecasting national demand, predicting trust-level 4-hour breach rates, and presenting everything in an interactive dashboard.

**Live dashboard:file:///C:/Users/satya/Desktop/MSC%20AI/DA%20Projects/NHS/NHS%20A&E%20Demand%20Forecast%20and%20Pressure%20Dashboard.html** 

## Business question
Where and when will A&E pressure peak, and which trusts are most at risk of missing the 4-hour standard next month?

## Data
- Source: NHS England, *A&E Attendances and Emergency Admissions*, monthly provider-level CSVs
- Coverage: Jan 2024 to Oct 2026 (34 months), ~120 trusts with a major A&E (Type 1)
- Cleaning: removed embedded TOTAL rows (one was doubling Feb 2026), dropped duplicate uploads, merged files by month, tracked trusts by organisation code, separated Type 1 units from walk-in centres

## Methods
| Task | Approach | Result (6-month holdout) |
|---|---|---|
| National attendances forecast | Seasonal naive, Holt-Winters, ridge (trend + month), ensemble | Holt-Winters best: 2.5% MAPE (baseline 4.3%) |
| National 4-hour performance forecast | Same candidates | Seasonal naive best: 1.0% MAPE |
| Trust-level next-month breach rate | Gradient boosting on change from last month; lag, seasonal and volume features | 2.27 pts MAE vs 2.33 for repeating last month |
| Trust pressure index | Percentile blend: breach rate (50%), YoY change (25%), 12h waits per 1k (25%) | Ranks trusts into High / Medium / Low |
| Volume anomalies | Z-score of each trust's share of national attendances vs its own prior 12 months | Flags shifts beyond 2.5 SD |

## Findings
- Winter dips in 4-hour performance are clear and repeatable; simple seasonal models are hard to beat.
- Trust-level prediction is dominated by last month's breach rate; the model's gain over persistence is small but consistent.
- Share-shift flags may reflect real surges or organisational and reporting changes.

## Limitations
- 34 months and a single test window: forecast intervals are indicative.
- The pressure index is a ranking, not a predictive model.
- Provider mergers and reporting changes can affect trust-level series.

## Repo contents
- `clean_data.py`: merges and cleans the raw monthly NHS CSVs
- `analysis.py`: forecasts, trust model, pressure scoring, JSON export for the dashboard
- `ae_clean_merged.csv`: cleaned, merged dataset
- `NHS_AE_Dashboard.html`: self-contained dashboard (Chart.js)

## Run it
```bash
pip install -r requirements.txt
# put the raw NHS monthly CSVs in data/raw/
python clean_data.py data/raw
python analysis.py
```

## Tools
Python (pandas, scikit-learn, statsmodels), Chart.js, HTML/CSS/JS
