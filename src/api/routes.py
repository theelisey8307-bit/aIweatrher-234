import os
import sys

# Намертво регистрируем корень проекта прямо внутри роутера
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))  # src/api/
PROJECT_ROOT = os.path.dirname(os.path.dirname(CURRENT_DIR))  # Приложение погоды/
sys.path.append(PROJECT_ROOT)

# Теперь эти импорты гарантированно сработают при любом перезапуске Uvicorn!
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from src.services.weather_api import WeatherAPIClient
from src.services.pipeline import MLPipeline

router = APIRouter()
# ... весь остальной код роутов ниже остается без изменений ...
