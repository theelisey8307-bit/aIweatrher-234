import os
import sys
import numpy as np


from src.ml.LinaerRegresion import WeatherLinearModel

if __name__ == "__main__":
    print("🤖 Запуск ручного сохранения моделей...")
    
    # 1. Имитируем данные погоды (Влажность -> Температура)
    X_data = np.array([[30], [40], [50], [60], [70]])
    y_data = np.array([25.0, 22.0, 20.0, 18.0, 15.0])
    
    # 2. Создаем и обучаем линейную модель
    model = WeatherLinearModel()
    model.fit(X_data, y_data)
    
    # 3. Сохраняем в папку models
    output_file = "models/linear_model.pkl"
    model.save(output_file)
    
    print("🎉 Процесс завершен! Проверьте папку 'models' в корне проекта.")
