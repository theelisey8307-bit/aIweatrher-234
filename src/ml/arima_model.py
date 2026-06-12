import os 
import sys
import requests 
import joblib       
import numpy as np  
import pandas as pd 
from datetime import datetime, timedelta
from statsmodels.tsa.arima.model import ARIMA


sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from src.ml.base import BaseWeatherModel


class WeatherARIMAModel(BaseWeatherModel):
    def __init__(self, order=(1, 0, 0)): 
        self.order = order 
        self.model_fitted = None
        self.history_series = None

    def fit(self, X: np.ndarray, y: np.ndarray):
        series = pd.Series(y)
        
        series.index = pd.date_range(start="2026-01-01", periods=len(series), freq="D")
        series = series.asfreq("D", method='ffill')
        
        self.history_series = series
        model = ARIMA(series, order=self.order)
        self.model_fitted = model.fit()

    def predict(self, X: np.ndarray) -> np.ndarray:
        if not self.model_fitted:
            raise Exception("Модель ARIMA не обучена.")
        forecast = self.model_fitted.forecast(steps=1)
        return np.array([forecast.values[0]]) # Исправлено извлечение значения ряда

    def forecast_multi_steps(self, steps: int) -> pd.Series:
        if not self.model_fitted:
            raise Exception("Модель ARIMA не обучена.")
        return self.model_fitted.forecast(steps=steps)

    def save(self, filepath: str):
        
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        joblib.dump({
            'order': self.order, 
            'history': self.history_series,
            'model_fitted': self.model_fitted
        }, filepath)
        print(f"Файл успешно создан: {filepath}")

    def load(self, filepath: str):
        data = joblib.load(filepath)
        self.order = data['order']
        self.history_series = data['history']
        self.model_fitted = data['model_fitted']
