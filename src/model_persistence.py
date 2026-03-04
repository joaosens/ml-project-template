from pathlib import Path
import joblib 

class ModelPersistence():
    def __init__(self,base_dir, filename: str):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)
        self.filename = filename
        self.path = self.base_dir / filename
    def save(self, model):
        return joblib.dump(model, self.path)
    def load(self):
        if not self.path.exists():
            raise FileNotFoundError(f"Model file not found at: {self.path}")
        try:
            model = joblib.load(self.path)
        except Exception as e:
            raise RuntimeError(
                f"Failed to load model from {self.path}:{e}")
        return model
    