import os
import sys
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import streamlit as st

# Автоматический фикс путей, чтобы Streamlit видел модули из src
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from src.services.weather_api import WeatherAPIClient
from src.services.pipeline import MLPipeline

@st.cache_resource
def get_services():
    return WeatherAPIClient(), MLPipeline()

weather_client, pipeline = get_services()

st.set_page_config(page_title="Weather Forecasting System", page_icon="🌦️", layout="wide")
st.title("🌦️ Многодневное ML-прогнозирование погоды через MySQL")

col_control, col_display = st.columns([1, 2], gap="large")

with col_control:
    st.header("🗛️ Панель управления")
    
    # 1. Сбор табличных данных в базу данных
    city = st.text_input("Целевой город исследования:", value="Moscow")
    
    # Кнопка синхронизации с уникальным ключом
    if st.button("🔄 Синхронизировать таблицу города", key="sync_button"):
        with st.spinner("Запрос к OpenWeather API и запись в MySQL..."):
            try:
                series = weather_client.fetch_weather_data(city)
                weather_client.save_to_mysql(series, city)
                st.success(f"Данные для {city} успешно записаны в MySQL!")
            except Exception as e:
                st.error(f"Ошибка: {str(e)}")

    st.write("---")
    
    # 2. Выбор предиктивной модели и глубины прогноза (находятся на основном экране, а не внутри кнопки)
    selected_model = st.radio(
        "Выбор предиктивной ML-модели:",
        ["Linear", "ARIMA", "LSTM"],
        captions=["Линейная регрессия по лагам", "Классический временной ряд", "Нейросеть на PyTorch"],
        key="model_selector"
    )
    
    days_ahead = st.slider("Глубина прогноза (дней вперед):", min_value=1, max_value=7, value=5, key="days_slider")
    
    execute_forecast = st.button("⚡ Рассчитать и построить прогноз", key="forecast_button")

with col_display:
    st.header("📊 Результаты многодневного анализа тренда")
    
    if execute_forecast:
        with st.spinner(f"Чтение MySQL, обучение и запуск {selected_model}..."):
            try:
                # Запускаем расчёт многодневного прогноза из базы данных
                preds = pipeline.forecast_ahead(selected_model.lower(), city, days_ahead)
                
                # Формируем календарную сетку будущих дней
                start_date = datetime.now() + timedelta(days=1)
                date_list = [(start_date + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(days_ahead)]
                
                # Собираем DataFrame таблицу
                forecast_df = pd.DataFrame({
                    "Дата": date_list,
                    "Прогноз температуры (°C)": preds
                })
                forecast_df.set_index("Дата", inplace=True)
                
                # Вывод графической интерактивной диаграммы спрогнозированного тренда
                st.subheader(f"📈 График изменения температур ({selected_model})")
                st.line_chart(forecast_df)
                
                # Вывод отформатированной таблицы данных
                st.subheader("📋 Табличный вид прогноза")
                st.dataframe(
                    forecast_df.style.highlight_max(axis=0, color="#ffaa00").highlight_min(axis=0, color="#00aaff"), 
                    use_container_width=True
                )
                
                max_temp = max(preds)
                min_temp = min(preds)
                st.info(f"💡 **Аналитическая сводка:** Пиковый максимум составит **{max_temp}°C**, локальный минимум опустится до **{min_temp}°C**.")
                
            except Exception as e:
                st.error(f"Не удалось построить прогноз: {str(e)}")
    else:
        st.info("Настройте параметры в левой панели и нажмите кнопку «Рассчитать и построить прогноз» для визуализации данных.")