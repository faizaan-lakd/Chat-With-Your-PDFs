import logging

def setup_logger(name="ChatWithPDFs"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    consoleHandler = logging.StreamHandler()
    consoleHandler.setLevel(logging.DEBUG)

    formatter = logging.Formatter("[%(asctime)s] : [%(levelname)s] - %(message)s")
    consoleHandler.setFormatter(formatter)

    if not logger.hasHandlers():
        logger.addHandler(consoleHandler)

    return logger

logger = setup_logger()