import torch 
import torch.nn as nn 
import torch.optim as optim 
import requests 
import numpy as np 



class WeatherAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.url = ""

    def get_weather(self, city):
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metrics"
        }
        response = requests.get(self.url, params=params)
        return response.json()

class WeatherDataset:
    def __init__(self):
        self.data = []

    def add_record(self, record):
        self.data.append(record)

    def to_sequences(self, lebght):
        x, y = [], []

        for i in range(len(self.data) - lebght):
            x.append(self.data[i:i+lebght])
            y.append(self.data[i+lebght[0]])

        return np.array(x), np.array(y)



class LsstModel(nn.Module):
    def __init__(self, input_size, hidden_size, num_layers):
        super().__init__()

        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            batch_first=True
        )

    def forward(self, x):
        out, _ = self.lstm(x)
        out = self.fc(out[:, -1, :])
        return out









