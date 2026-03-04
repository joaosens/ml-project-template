import logging
from pathlib import Path
from datetime import datetime

def setup_logging():
    if logging.getLogger().handlers:
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_dir = Path("logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    log_path = log_dir/(f"info_{timestamp}.log")
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
        handlers=[logging.FileHandler(log_path),
                  logging.StreamHandler()
                  ]
                  )