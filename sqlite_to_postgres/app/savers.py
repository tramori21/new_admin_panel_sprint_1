import psycopg
from dataclasses import asdict
from typing import Dict, List, Type

from .dataclasses_models import Genre, Person, FilmWork, GenreFilmWork, PersonFilmWork


class PostgresSaver:
    def __init__(self, dsn: Dict):
        self.pg_conn = psycopg.connect(**dsn)
        self.pg_conn.autocommit = False

        # регистрируем модели
        self.models = {
            "Genre": Genre,
            "Person": Person,
            "FilmWork": FilmWork,
            "GenreFilmWork": GenreFilmWork,
            "PersonFilmWork": PersonFilmWork,
        }

    def save_batch(self, table_name: str, objects: List):
        if not objects:
            return

        cursor = self.pg_conn.cursor()

        # конвертируем dataclass → словарь
        rows = [asdict(obj) for obj in objects]

        # имена колонок
        columns = rows[0].keys()
        columns_joined = ", ".join(columns)
        placeholders = ", ".join(["%s"] * len(columns))

        # UPSERT = вставить или обновить если есть конфликт
        update_clause = ", ".join([f"{col}=EXCLUDED.{col}" for col in columns])

        query = f"""
            INSERT INTO content.{table_name} ({columns_joined})
            VALUES ({placeholders})
            ON CONFLICT (id)
            DO UPDATE SET {update_clause};
        """

        for row in rows:
            cursor.execute(query, tuple(row.values()))

        self.pg_conn.commit()
        cursor.close()

    def close(self):
        self.pg_conn.close()
