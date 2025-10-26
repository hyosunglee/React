import logging
import os

LOGS_DIR = 'data/logs'
if not os.path.exists(LOGS_DIR):
    os.makedirs(LOGS_DIR)

def setup_logging(service_name='app'):
    """
    Configures logging for a specific service.
    """
    log_file = os.path.join(LOGS_DIR, f"{service_name}.log")
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ],
        force=True
    )

def get_logger(name):
    return logging.getLogger(name)
