import os
from dotenv import load_dotenv

import psycopg
from psycopg.rows import dict_row

load_dotenv()
DB_CONNECTION = os.getenv("DATABASE_URL")

def get_conn():
    return psycopg.connect(DB_CONNECTION, row_factory = dict_row)