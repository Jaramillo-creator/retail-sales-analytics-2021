![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Statsmodels](https://img.shields.io/badge/Statsmodels-4B8BBE?style=for-the-badge&logo=scipy&logoColor=white)

# Retail Sales Forecasting (2019–2021)

An end-to-end time series forecasting project built around `Sales-Export_2019-2020.csv`[span_0](start_span)[span_0](end_span) following a five-day workflow covering data exploration, decomposition, stationarity testing, model comparison, evaluation, and six-month demand forecasting[span_1](start_span)[span_1](end_span).

## Overview
- **Dataset:** `Sales-Export_2019-2020.csv` (1,000 retail order transactions from January 2, 2019 to December 30, 2020)[span_2](start_span)[span_2](end_span)
- **Target Variable:** Monthly aggregated order value in EUR (`order_value_EUR`)[span_3](start_span)[span_3](end_span)
- **Forecast Horizon:** 6 months (January – June 2021)[span_4](start_span)[span_4](end_span)
- **Best Model:** `SARIMA(1,0,1)(1,0,0,12)` with **9.78% MAPE** on the July–December 2020 test set[span_5](start_span)[span_5](end_span)

## Key Findings
- **Seasonality:** Monthly sales show strong biannual cycles, peaking in **December** and **June**, with lower sales in **February** and **November**[span_6](start_span)[span_6](end_span).
- **Stationarity:** The Augmented Dickey-Fuller (ADF) test on the monthly series yielded a statistic of `-5.5137` (`p < 0.0001`), indicating level stationarity[span_7](start_span)[span_7](end_span).

## Model Comparison (Jul – Dec 2020 Test Set)
| Model | MAE (€) | RMSE (€) | MAPE (%) |
| :--- | :---: | :---: | :---: |
| 3-Month Moving Average | 816,365 | 956,821 | 18.48% |
| Holt Exponential Smoothing | 2,136,629 | 2,219,638 | 46.22% |
| ARIMA(1,1,1) | 618,907 | 726,886 | 13.72% |
| **SARIMA(1,0,1)(1,0,0,12)** | **429,129** | **529,609** | **9.78%** |

## 6-Month Forecast (Jan – Jun 2021)
- **January 2021:** €4,917,125
- **February 2021:** €3,687,923
- **March 2021:** €4,294,371
- **April 2021:** €4,474,971
- **May 2021:** €5,024,333
- **June 2021:** €5,630,668

## Repository Contents
- `Sales-Export_2019-2020.csv` — Source retail sales dataset[span_8](start_span)[span_8](end_span)
- `retail_sales_forecasting_report.pdf` — Final project report[span_9](start_span)[span_9](end_span)
- `fig1_daily_monthly_sales.png` to `fig6_future_forecast.png` — Analytical and forecast charts[span_10](start_span)[span_10](end_span)
- 
