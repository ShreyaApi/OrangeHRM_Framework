import logging
import os


def get_logger(name=__name__):

    # Create logs directory
    if not os.path.exists("logs"):
        os.makedirs("logs")

    logger = logging.getLogger(name)

    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers
    if not logger.handlers:

        file_handler = logging.FileHandler("logs/test.log", encoding="utf-8")

        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger
