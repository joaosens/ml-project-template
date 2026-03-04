from pathlib import Path 
from typing import Tuple
import pandas as pd

class DataLoader():
    def __init__(self, config: dict):
        self.config = config
    def load_training_data(self) -> Tuple[pd.DataFrame, pd.Series]:
        data_path = Path(self.config["data"]["path"])
        target_column = self.config["data"]["target_column"]
        if not data_path.exists():
            raise FileNotFoundError(f"Data file not found: {data_path}")
        df = pd.read_csv(data_path)
        if target_column not in df.columns:
            raise ValueError(f"Target column not found: {target_column}")
        X = df.drop(columns=[target_column])
        y = df[target_column]  
        return X,y



