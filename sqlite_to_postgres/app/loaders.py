import sqlite3
from dataclasses import fields
from typing import Generator, List, Type


class SQLiteLoader:
    def __init__(self, db_path: str):
        self.sqlite_conn = sqlite3.connect(db_path)
        self.sqlite_conn.row_factory = sqlite3.Row

    def load_table(
        self,
        table_name: str,
        model: Type,
        batch_size: int = 100
    ) -> Generator[List, None, None]:

        cursor = self.sqlite_conn.cursor()
        cursor.execute(f"SELECT * FROM {table_name};")

        while True:
            rows = cursor.fetchmany(batch_size)
            if not rows:
                break

            objects = []

            for row in rows:
                row_dict = dict(row)

                # фильтрация полей, которых нет в dataclass
                valid_fields = {f.name for f in fields(model)}
                filtered_row = {k: v for k, v in row_dict.items() if k in valid_fields}

                obj = model(**filtered_row)
                objects.append(obj)

            yield objects

    def close(self):
        self.sqlite_conn.close()
