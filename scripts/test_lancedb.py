from src.vectorstore import LanceDBStore

TABLE_NAME = "documents"


def main():

    store = LanceDBStore()

    table = store.get_table(TABLE_NAME)

    print(f"Rows: {table.count_rows()}")

    print()

    print(table.head(3))


if __name__ == "__main__":
    main()