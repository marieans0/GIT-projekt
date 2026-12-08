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

def test_connection(engine):
    """Test the PostgreSQL connection and PostGIS availability."""

    with engine.connect() as connection:

        database = connection.execute(
            text("SELECT current_database();")
        ).scalar()

        postgis_version = connection.execute(
            text("SELECT PostGIS_Version();")
        ).scalar()

        print("Connected to database:", database)
        print("PostGIS version:", postgis_version)

if __name__ == "__main__":
    engine = create_db_engine()
    test_connection(engine)
    engine.dispose()