import logging
import os

def setup_logging():
    LOGS_DIR = 'data/logs'
    if not os.path.exists(LOGS_DIR):
        os.makedirs(LOGS_DIR)

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(os.path.join(LOGS_DIR, 'app.log')),
            logging.StreamHandler()
        ],
        force=True
    )

def get_logger(name):
    return logging.getLogger(name)
