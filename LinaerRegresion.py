import requests 
import pandas as pd 
import numpy as np 
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import os 



class WeatherPreedict():
  def __init__(self, api_key):
    self.model = LinearRegression 
    self.api_key = api_key
    self.data_df = pd.DataFrame()

  def fethc_client_data(self, clients_list):
    records = []
    for city in clients_list:
      url = f"http://openweathermap.org{city}&appid={self.api_key}&units=metric"
      response = requets.get(url)
      data = response.json()
      records.append({
        'City': city,
        'Humidity': data['main']['humidity'],
        'Pressure': data['main']['pressure'],
        'Temperature': data['main']['temp']
      })


    self.data_df = pd.DataFrame(records)
    return self.data_df 

  def train_and_evalute(self, feature_name, target_name, test_size=0.2):
   
    X = self.data_df[[feature_name]].values
    y = self.data_df[target_name].values

    X_train, X_test, y_train, y_test = train_test_split(
      X, y, test_size=test_size,  random_state=42
    )

    self.model.fit(X_train, y_train)
    accuracy_score = self.model.score(X_test, y_test)
    return accuracy_score

  def predict(self, feature_value):
    return self.model.predict(np.array([[feature_value]]))[0]

predictor = WeatherPreedict(api_key=API_KEY)
predictor.fetch_cities_data(CITIES)

predictor.train_and_evaluate(feature_name="Humidity", target_name="Temperature", test_size=0.3)