from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression

MODEL_REGISTRY = {
    "hgb": HistGradientBoostingClassifier, 
    "rf": RandomForestClassifier, 
    "logreg": LogisticRegression}

class ModelFactory():
    def __init__(self,config):
        self.config = config
    def create_model(self):
        mod_type = self.config["model"]["type"]
        mod_params = self.config["model"].get("params") or {}
        if not isinstance(mod_params, dict):
            raise TypeError(f"The section params's not dict. Another type's invalid.")
        instance = (f"Instances: {mod_params.items()}")
        if mod_type not in MODEL_REGISTRY:
            raise ValueError(f"Model type {mod_type} isn't supported")
        model_class = MODEL_REGISTRY[mod_type]
        try:
            model = model_class(**mod_params)
        except ValueError as e: 
            raise ValueError(f"Invalid parameters for model '{mod_type}': {e}")
        return model
       
        