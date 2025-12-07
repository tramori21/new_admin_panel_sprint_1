import logging
from .loaders import SQLiteLoader
from .savers import PostgresSaver
from .config import SQLITE_PATH, POSTGRES_DSN

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

TABLES = [
    ("genre", "Genre"),
    ("person", "Person"),
    ("film_work", "FilmWork"),
    ("genre_film_work", "GenreFilmWork"),
    ("person_film_work", "PersonFilmWork"),
]

def run_migration():
    logging.info("=== Starting migration process ===")

    loader = SQLiteLoader(SQLITE_PATH)
    saver = PostgresSaver(POSTGRES_DSN)

    try:
        for table_name, model_name in TABLES:
            logging.info(f"Processing table: {table_name}")

            model = saver.models[model_name]

            for batch in loader.load_table(table_name, model):
                saver.save_batch(table_name, batch)

    except Exception as e:
        logging.error(f"MIGRATION FAILED: {e}")
        raise
    finally:
        loader.close()
        saver.close()

if __name__ == "__main__":
    run_migration()
