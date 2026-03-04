import pandas as pd
import logging
from model_persistence import ModelPersistence

class PredictCommand:
    def __init__(self, args):
        self.args = args

    def run(self):
        logger = logging.getLogger(__name__)
        logger.info("Starting predicting")
        # Carrega modelo
        persistence = ModelPersistence(self.args.base_dir, self.args.filename)
        model = persistence.load()

        # Lê CSV de entrada
        try:
            df = pd.read_csv(self.args.input)
        except FileNotFoundError as e:
            raise FileNotFoundError(f"File not exists or wasn't found: {e}.")

        # Remove coluna target se existir (robustez)
        if "target" in df.columns:
            df = df.drop(columns=["target"])

        # Faz predição
        preds = model.predict(df)
        logger.info("Prediction completed successfully.")
        # Salva CSV de saída
        output_df = pd.DataFrame({"prediction": preds})
        output_df.to_csv(self.args.output, index=False)

        logger.info(f"Predictions saved at {self.args.output}")