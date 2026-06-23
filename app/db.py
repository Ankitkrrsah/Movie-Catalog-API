import psycopg


def get_connection():
    return psycopg.connect(
        host="db",
        dbname="movies_db",
        user="postgres",
        password="postgres"
    )