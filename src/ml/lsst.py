import os
import sys
import torch 
import torch.nn as nn 
import numpy as np 

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from src.ml.base import BaseWeatherModel

class LSTmVodelClien(nn.Module):
    def __init__(self, input_size=1, hidden_size=32, num_layers=1):
        super().__init__()
        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            batch_first=True
        )
        self.fc = nn.Linear(hidden_size, 1)

    def forward(self, x):
        out, _ = self.lstm(x)
        out = self.fc(out[:, -1, :])
        return out

class WeatherOPen(BaseWeatherModel):
    def __init__(self):
        self.model = LSTmVodelClien()
        self.criterion = nn.MSELoss()
        self.optimizer = torch.optim.Adam(self.model.parameters(), lr=0.01)

    def fit(self, X: np.ndarray, y: np.ndarray, epochs=5):
        X_t = torch.tensor(X, dtype=torch.float32).unsqueeze(-1)
        y_t = torch.tensor(y, dtype=torch.float32).unsqueeze(-1)
        
        self.model.train()
        for epoch in range(epochs):
            self.optimizer.zero_grad()
            outputs = self.model(X_t)
            loss = self.criterion(outputs, y_t)
            loss.backward()
            self.optimizer.step()

    def predict(self, X: np.ndarray) -> np.ndarray:
        self.model.eval()
        X_t = torch.tensor(X, dtype=torch.float32).unsqueeze(-1)
        with torch.no_grad():
            preds = self.model(X_t).numpy()
        return preds.flatten()

    def save(self, filepath: str):
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        torch.save(self.model.state_dict(), filepath)
        print(f"Файл успешно создан: {filepath}")

    def load(self, filepath: str):
        self.model.load_state_dict(torch.load(filepath))
        self.model.eval()
