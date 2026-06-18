"""
==========================================================
Logger Utility

Provides centralized logging for the project.

Features
--------
- Console logging
- File logging
- Automatic log folder creation
- Log rotation
- Shared logger instance

==========================================================
"""

import os
import sys
from loguru import logger

from config.settings import LOG_FOLDER
from config.settings import LOG_LEVEL


# ---------------------------------------------------------
# Create Log Folder
# ---------------------------------------------------------

os.makedirs(
    LOG_FOLDER,
    exist_ok=True
)

# ---------------------------------------------------------
# Remove Default Logger
# ---------------------------------------------------------

logger.remove()

# ---------------------------------------------------------
# Console Logger
# ---------------------------------------------------------

logger.add(
    sys.stdout,
    level=LOG_LEVEL,
    colorize=True,
    format=(
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:"
        "<cyan>{function}</cyan>:"
        "<cyan>{line}</cyan> | "
        "<level>{message}</level>"
    )
)

# ---------------------------------------------------------
# File Logger
# ---------------------------------------------------------

logger.add(
    os.path.join(
        LOG_FOLDER,
        "application.log"
    ),

    rotation="10 MB",

    retention="30 days",

    compression="zip",

    level=LOG_LEVEL,

    encoding="utf-8",

    enqueue=True,

    backtrace=True,

    diagnose=True,

    format=(
        "{time:YYYY-MM-DD HH:mm:ss} | "
        "{level} | "
        "{name}:{function}:{line} | "
        "{message}"
    )
)

# ---------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------


def log_info(message: str):

    logger.info(message)


def log_warning(message: str):

    logger.warning(message)


def log_error(message: str):

    logger.error(message)


def log_debug(message: str):

    logger.debug(message)


def log_exception(exception: Exception):

    logger.exception(exception)
