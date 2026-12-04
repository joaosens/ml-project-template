# Modular ML CLI

## Overview
A command‑line application that streamlines model training and inference. Configuration is driven by YAML, enabling rapid experimentation without code changes. The tool separates concerns: data loading, model creation via a factory, training, persistence, and prediction.

## Tech Stack
- Python 3.10+
- scikit‑learn (HistGradientBoosting, RandomForest, LogisticRegression)
- pandas
- PyYAML
- joblib
- argparse
- logging (file + console)

## Architecture & Features
- **Config Loader** – validates required sections and types.
- **DataLoader** – reads CSV, extracts features/target.
- **ModelFactory** – registry‑based creation of supported models.
- **Trainer** – deterministic train‑test split, returns accuracy.
- **ModelPersistence** – joblib‑based save/load in user‑specified directory.
- **CLI** – `train` and `predict` sub‑commands with explicit arguments.
- **Structured Logging** – timestamped logs written to `logs/`.

## Quick Setup
```bash
# Clone repository
git clone <repo_url>
cd ml-project-template

# Install dependencies
pip install -r requirements.txt

# Train a model
python src/main.py train --config configs/default.yaml --base_dir models --filename model.pkl

# Predict
python src/main.py predict --base_dir models --filename model.pkl --input data/new.csv --output submission.csv
```