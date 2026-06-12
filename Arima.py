from statsmodels.tsa.arima.model import ARIMA
import os 
import requests 
import pandas as pd 
from datetime import datetime, timedelta

class OpenWeatherClient:
    URL =""
    def __init__(self, api_key: str):
        self.api_key = api_key

    def get_weather_data(self, city: str) -> pd.DataFrame:
        url = f""
        responce = requests.get(url)
        data = responce.json()
        records = []
        for item in data['list']:
            date = datetime.fromtimestamp(item["dt"]).date()
            temp = item["main"]["temp"]
            records.append({"date": date, "temperature": temp})
#узнать подробнее 
        df = pd.DataFrame(records)

        daily_df = df.groupby('date')['temperature'].mean().reset_index()
        daily_df.set_index("date", inplace=True)
        daily_df.index = pd.to_datertime( daily_df.set_index)
        return daily_df['temperature']

class WeatherFOrecast:
    def __init__(self, order=(1, 1, 1)):
        self.order = order 
        self.model_fitted = None

    def fit(self, series: pd.Series):
        series = series.asfreq("D", method='ffill')

        model = ARIMA(series, order=self.order)
        self.model_fitted = model.fit()

    def predict(self, steps: int) -> pd.Series:
        if not self.model_fitted:
            raise Exception("МОдель не обучена")
        forecast = self.model_fitted.forecast(steps=steps)
        return forecast 

class WeatherClass:
    def __init__(self, api_key: str):
        self.client = OpenWeatherClient(api_key)
        self.forecaster = WeatherFOrecast(order=(1, 0, 0))

    def run_forecastor(self, city: str, days_ahead: int = 7):
        if not (1 <= days_ahead <= 7):
            return 

    
            history = self.client.get_weather_data(city)
            print(f"Собрано базовых дней для анализа: {len(history)}")

            self.forecaster.fit(history)

            for date, temp in prodictions.iteam():
                print(f"Дата: {date.strftime('%Y-%m-$d')} -> Ождаемая температура: {temp:.1f}")


