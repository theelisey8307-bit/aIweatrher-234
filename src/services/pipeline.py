import os
import numpy as np
import pandas as pd
from sqlalchemy import create_engine
from src.ml.preprocessing import DataPreprocessor
from src.ml.LinaerRegresion import WeatherLinearModel
from src.ml.arima_model import WeatherARIMAModel
from src.ml.lsst import WeatherOPen

class MLPipeline:
    def __init__(self):
        self.models = {"linear": WeatherLinearModel(), "arima": WeatherARIMAModel(), "lstm": WeatherOPen()}
        
        
        self.engine = create_engine("mysql+pymysql://root:@localhost:3306/weather_db")

    def train_by_city(self, model_name: str, city: str):
        """Бизнес-логика: Извлечение таблицы из MySQL по конкретному городу для обучения"""
        # Пишем чистый SQL-запрос с фильтрацией по городу
        query = f"SELECT date, temperature, city FROM weather_history WHERE city = '{city.lower()}'"
        
        # Pandas сам выполняет SQL-запрос и превращает ответ в DataFrame таблицу
        city_df = pd.read_sql(query, con=self.engine)
        
        if city_df.empty:
            raise FileNotFoundError(f"В MySQL нет данных для города {city}. Сначала сделайте синхронизацию.")
            
        city_df = DataPreprocessor.clean_data(city_df)
        series = city_df['temperature'].values
        
        if len(series) < 5: 
            raise ValueError(f"В MySQL слишком мало дней для города {city} (нужно минимум 5 дней для обучения).")
            
        X, y = DataPreprocessor.create_lags(series, lags=3)
        model = self.models[model_name.lower()]
        model.fit(X, y)
        
        os.makedirs("models", exist_ok=True)
        model.save(f"models/{city.lower()}_{model_name.lower()}_model.pkl")
        return len(series)

    def forecast_ahead(self, model_name: str, city: str, steps: int = 5) -> list:
        model_name = model_name.lower()
        model_path = f"models/{city.lower()}_{model_name}_model.pkl"
        
        if not os.path.exists(model_path):
            self.train_by_city(model_name, city)
            
        model = self.models[model_name]
        model.load(model_path)
        
        # Загружаем последние известные данные из MySQL для старта скользящего окна
        query = f"SELECT temperature FROM weather_history WHERE city = '{city.lower()}' ORDER BY date DESC LIMIT 3"
        last_three_df = pd.read_sql(query, con=self.engine)
        
        # Разворачиваем данные, чтобы они шли в хронологическом порядке
        last_three = list(last_three_df['temperature'].values[::-1])
        
        if len(last_three) < 3:
            raise ValueError("Недостаточно данных в базе для формирования стартового окна прогноза (нужно минимум 3 дня).")
            
        predictions = []
        for _ in range(steps):
            X_input = np.array([last_three])
            pred = model.predict(X_input)
            next_val = float(pred) if isinstance(pred, (np.ndarray, list)) else float(pred)
            predictions.append(round(next_val, 1))
            last_three.pop(0)
            last_three.append(next_val)
            
        return predictions
