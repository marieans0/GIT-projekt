from sqlalchemy import create_engine, URL, text
from getpass import getpass


def create_db_engine():
    """Create a connection engine for PostgreSQL."""

    password = getpass("Database password: ")

    url = URL.create(
        drivername="postgresql+psycopg",
        username="gisadmin",
        password=password,
        host="localhost",
        port=5432,
        database="gisdb"
    )

    engine = create_engine(url)

    return engine