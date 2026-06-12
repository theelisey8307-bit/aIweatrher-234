import pandas as pd
import numpy as np

class DataPreprocessor:
    @staticmethod
    def clean_data(df: pd.DataFrame) -> pd.DataFrame:
        df = df.drop_duplicates().dropna()
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(df['date'])
            df = df.sort_values('date')
        return df

    @staticmethod
    def create_lags(series: np.ndarray, lags: int = 3):
        X, y = [], []
        for i in range(len(series) - lags):
            X.append(series[i : i + lags])
            y.append(series[i + lags])
        return np.array(X), np.array(y)
