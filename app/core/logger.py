"""
=========================================================
CloudOps AI

Logger Configuration

=========================================================
"""

import logging
import os

LOG_DIR = "logs"

os.makedirs(LOG_DIR, exist_ok=True)

logger = logging.getLogger("cloudops-ai")
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(filename)s:%(lineno)d | %(message)s"
)

# Error Log
error_handler = logging.FileHandler(
    f"{LOG_DIR}/error.log"
)

error_handler.setLevel(logging.ERROR)
error_handler.setFormatter(formatter)

# App Log
app_handler = logging.FileHandler(
    f"{LOG_DIR}/app.log"
)

app_handler.setLevel(logging.INFO)
app_handler.setFormatter(formatter)

logger.addHandler(error_handler)
logger.addHandler(app_handler)