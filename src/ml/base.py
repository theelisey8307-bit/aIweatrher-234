from abc import ABC, abstractmethod
import numpy as np

class BaseWeatherModel(ABC):
    @abstractmethod
    def fit(self, X: np.ndarray, y: np.ndarray): pass
    @abstractmethod
    def predict(self, X: np.ndarray) -> np.ndarray: pass
    @abstractmethod
    def save(self, filepath: str): pass
    @abstractmethod
    def load(self, filepath: str): pass
