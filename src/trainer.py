from typing import Tuple 
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split 

class Trainer:
    def __init__(self, config, model):
        self.config = config
        self.model = model
    def train(self,X,y) -> Tuple[object, float]:
        test_size = self.config["training"]["test_size"]
        random_state = self.config["training"]["random_state"]
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)
        model = self.model
        model.fit(X_train,y_train)
        y_pred = model.predict(X_test)  
        acc = accuracy_score(y_test, y_pred)
        return model, acc