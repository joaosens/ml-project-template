import logging
from config import load_config
from data_loader import DataLoader
from trainer import Trainer
from model_factory import ModelFactory
from model_persistence import ModelPersistence



class TrainCommand:
    def __init__(self, args):
        self.args = args

    def run(self):
        logger = logging.getLogger(__name__)
        logger.info("Starting training")

        config = load_config(self.args.config)
        loader = DataLoader(config)
        X, y = loader.load_training_data()

        factory = ModelFactory(config)
        model = factory.create_model()

        trainer = Trainer(config, model)
        model, acc = trainer.train(X, y)
        logger.info(f"Model Accuracy {acc}")

        persistence = ModelPersistence(self.args.base_dir, self.args.filename)
        persistence.save(model)
        logger.info(f"Model saved at {self.args.base_dir}/{self.args.filename}")