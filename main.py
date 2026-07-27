from src.config import settings
from src.logging import logger


def main() -> None:

    logger.info("Application started")

    logger.info(f"Application Name : {settings.app_name}")
    logger.info(f"Version          : {settings.app_version}")
    logger.info(f"Embedding Model  : {settings.embedding_model}")
    logger.info(f"Chunk Size       : {settings.chunk_size}")
    logger.info(f"Top K            : {settings.top_k}")

    logger.success("Configuration loaded successfully.")


if __name__ == "__main__":
    main()