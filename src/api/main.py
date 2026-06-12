import os
import sys
import uvicorn


CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))  # src/api
PROJECT_ROOT = os.path.dirname(os.path.dirname(CURRENT_DIR))  # Приложение погоды
sys.path.append(PROJECT_ROOT)

from fastapi import FastAPI
from src.api.routes import router

app = FastAPI(title="Weather ML API", version="1.0.0")
app.include_router(router)

@app.get("/")
def home(): 
    return {"status": "running"}

# Этот блок запустит сервер при обычном вызове python
if __name__ == "__main__":
    uvicorn.run("src.api.main:app", host="127.0.0.1", port=8000, reload=True)
