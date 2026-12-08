
import logging
from pathlib import Path


# ==================================================
# 1. CONFIGURE PROJECT PATHS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "data_quality.log"


# ==================================================
# 2. CONFIGURE LOGGER
# ==================================================

def setup_logger():

    logger = logging.getLogger("data_quality")

    logger.setLevel(logging.INFO)
    logger.propagate = False

    # Remove and close existing handlers
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    # Configure log message format
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # File handler
    file_handler = logging.FileHandler(
        LOG_FILE,
        mode="a",
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    # Console handler
    stream_handler = logging.StreamHandler()

    stream_handler.setFormatter(formatter)

    # Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)

    return logger


# ==================================================
# 3. TEST LOGGING CONFIGURATION
# ==================================================

if __name__ == "__main__":

    logger = setup_logger()

    logger.info("Logging system initialized successfully.")
    logger.warning("This is a test warning message.")
    logger.error("This is a test error message.")
