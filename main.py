from pathlib import Path

from src.ingestion.loaders import LoaderFactory
from src.logging import logger


def test(file_name: str):

    path = Path(f"data/raw_documents/{file_name}")

    loader = LoaderFactory.get_loader(path)

    document = loader.load(path)

    logger.success(file_name)

    logger.info(document.content)


def main():

    test("sample.pdf")

    test("sample.html")

    test("sample.md")


if __name__ == "__main__":
    main()