import logging
from datetime import datetime
from logging.handlers import RotatingFileHandler
from pathlib import Path
from config.environment.base_config import BaseConfig


def setup_logger(name: str, level=logging.INFO):
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.handlers.clear()

    formatter = logging.Formatter('%(asctime)s-%(name)s-%(levelname)s-%(message)s')

    log_path = Path(BaseConfig.LOGS_DIR)
    log_path.mkdir(exist_ok=True, parents=True)
    log_file = log_path / f'{name}_{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}.log'

    file_handler = RotatingFileHandler(log_file, maxBytes=10 * 1024 * 1024, backupCount=10)
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger
