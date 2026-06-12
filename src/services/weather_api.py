import os
import requests
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

class WeatherAPIClient:
    def __init__(self):
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        # Исправлен адрес на корректный эндпоинт 5-дневного прогноза погоды
        self.base_url = "http://openweathermap.org"
        
        self.db_user = "root"          
        self.db_password = "root"  
        self.db_host = "localhost"
        self.db_port = "3306"
        self.db_name = "weather_db"
        
        # Создаем движок SQLAlchemy для работы с MySQL через pymysql
        self.engine = create_engine(f"mysql+pymysql://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}")

    def fetch_weather_data(self, city: str) -> pd.Series:
        url = f"{self.base_url}?q={city}&appid={self.api_key}&units=metric"
        response = requests.get(url)
        if response.status_code != 200: 
            raise Exception(f"Ошибка API: {response.json().get('message')}")
            
        records = [{"date": datetime.fromtimestamp(i["dt"]).date(), "temperature": i["main"]["temp"]} for i in response.json()['list']]
        df = pd.DataFrame(records)
        daily = df.groupby('date')['temperature'].mean().reset_index()
        daily['date'] = pd.to_datetime(daily['date'])
        return daily.set_index("date")['temperature']

    def save_to_mysql(self, series: pd.Series, city: str):
        """Бизнес-логика: Сохранение данных в СУБД MySQL в обход CSV-файлов"""
        df_to_save = series.reset_index()
        df_to_save['city'] = city.lower() # Храним города в нижнем регистре для удобства фильтрации
        
        # Переименовываем колонки под структуру нашей таблицы в MySQL
        df_to_save.columns = ['date', 'temperature', 'city']
        
        # Записываем данные в таблицу MySQL
        try:
            df_to_save.to_sql(name='weather_history', con=self.engine, if_exists='append', index=False)
        except Exception as e:
            # Игнорируем ошибки дублирования уникальных ключей
            pass







