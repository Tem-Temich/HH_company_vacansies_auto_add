import os
import psycopg2
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class DBConfig:
    host: str
    user: str
    password: str
    port: int
    dbname: str

def get_db_config() -> DBConfig:
    return DBConfig(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "password"),
        port=int(os.getenv("DB_PORT", 5432)),
        dbname=os.getenv("DB_NAME", "hh_vacancies")
    )

def get_connection(db_name: str = None):
    cfg = get_db_config()
    return psycopg2.connect(
        host=cfg.host,
        user=cfg.user,
        password=cfg.password,
        port=cfg.port,
        dbname=db_name if db_name else cfg.dbname
    )
