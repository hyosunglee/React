from common.logger import setup_logging, get_logger

setup_logging('test')
logger = get_logger(__name__)

logger.info("This is a test log message.")
print("Test log message sent.")
