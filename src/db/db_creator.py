from src.db.config import get_db_config
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

def create_db():
    config = get_db_config()

    conn = psycopg2.connect(
        host=config.host,      # было config['host']
        user=config.user,      # было config['user']
        password=config.password,
        dbname='postgres',
        port=config.port,
    )

    conn.set_isolation_level(psycopg2.extensions.ISOLATION_LEVEL_AUTOCOMMIT)

    with conn.cursor() as cur:
        cur.execute("SELECT 1 FROM pg_database WHERE datname = 'hh_vacancies'")
        exists = cur.fetchone()

        if not exists:
            cur.execute("CREATE DATABASE hh_vacancies")

    conn.close()

def create_tables():
    config = get_db_config()

    conn = psycopg2.connect(
        host=config.host,
        user=config.user,
        password=config.password,
        port=config.port,
        dbname=config.dbname
    )

    with conn, conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS employers (
                employer_id SERIAL PRIMARY KEY,
                hh_id INTEGER UNIQUE NOT NULL,
                name VARCHAR NOT NULL,
                url VARCHAR,
                area VARCHAR
            );
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS vacancies (
                vacancy_id SERIAL PRIMARY KEY,
                hh_id INTEGER UNIQUE NOT NULL,
                employer_id INTEGER NOT NULL REFERENCES employers(employer_id) ON DELETE CASCADE,
                title VARCHAR NOT NULL,
                salary_from INTEGER,
                salary_to INTEGER,
                salary_currency VARCHAR,
                url VARCHAR,
                area VARCHAR,
                published_at TIMESTAMP
            );
        """)

    conn.close()