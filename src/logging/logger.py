"""
Centralized logging configuration for the application.
"""

from pathlib import Path

from loguru import logger

from src.config import settings


def configure_logger() -> None:
    """
    Configure application logging.
    Safe to call multiple times.
    """

    logger.remove()

    log_dir = Path(settings.log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)

    # Console logger
    logger.add(
        sink=lambda msg: print(msg, end=""),
        level=settings.log_level,
        colorize=True,
        format=(
            "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan>"
            " - <level>{message}</level>"
        ),
    )

    # File logger
    logger.add(
        log_dir / "application.log",
        level=settings.log_level,
        rotation="10 MB",
        retention="30 days",
        compression="zip",
        enqueue=True,
        encoding="utf-8",
        format=(
            "{time:YYYY-MM-DD HH:mm:ss} | "
            "{level} | "
            "{name}:{function}:{line} | "
            "{message}"
        ),
    )


configure_logger()