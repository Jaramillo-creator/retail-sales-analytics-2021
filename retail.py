import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_absolute_error, mean_squared_error

# --- DAY 1: Load & Explore ---
df = pd.read_csv('Sales-Export_2019-2020.csv')
df.columns = df.columns.str.strip()
df['order_value_EUR'] = df['order_value_EUR'].astype(str).str.replace(',', '').astype(float)
df['date'] = pd.to_datetime(df['date'])

daily_sales = df.groupby('date')['order_value_EUR'].sum().asfreq('D', fill_value=0)
monthly_sales = df.set_index('date')['order_value_EUR'].resample('M').sum()

# --- DAY 2: Components & EDA ---
rolling_mean = monthly_sales.rolling(3).mean()
rolling_std = monthly_sales.rolling(3).std()
decomp = seasonal_decompose(monthly_sales, model='additive', period=12)

# --- DAY 3: Preprocessing & Stationarity ---
adf_stat, p_val, *_ = adfuller(monthly_sales)
print(f"ADF Statistic: {adf_stat:.4f}, p-value: {p_val:.4f}")

# --- DAY 4 & 5: Train/Test Split, Modeling & Evaluation ---
train, test = monthly_sales.iloc[:18], monthly_sales.iloc[18:]

def get_metrics(y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)
    mape = np.mean(np.abs((y_true - y_pred) / y_true)) * 100
    return {'MAE': mae, 'MSE': mse, 'RMSE': rmse, 'MAPE': mape}

ma_pred = pd.Series([train.iloc[-3:].mean()] * len(test), index=test.index)
holt_pred = ExponentialSmoothing(train, trend='add').fit().forecast(len(test))
arima_pred = ARIMA(train, order=(1, 1, 1)).fit().forecast(len(test))
sarima_pred = SARIMAX(train, order=(1, 0, 1), seasonal_order=(1, 0, 0, 12)).fit(disp=False).forecast(len(test))

# Refit best model on full dataset for 6-month future forecast
final_model = SARIMAX(monthly_sales, order=(1, 0, 1), seasonal_order=(1, 0, 0, 12)).fit(disp=False)
future_6m = final_model.forecast(6)
print(future_6m)
