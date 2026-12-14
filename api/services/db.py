import os
import psycopg
from psycopg.rows import dict_row

DSN = (
    f"host={os.getenv('PGHOST', 'localhost')} "
    f"port={os.getenv('PGPORT', '5432')} "
    f"dbname={os.getenv('PGDATABASE', 'nepse_intel')} "
    f"user={os.getenv('PGUSER', 'Baidehi')} "
    f"password={os.getenv('PGPASSWORD', '')}"
)


def query(sql, params=None):
    with psycopg.connect(DSN, row_factory=dict_row) as conn:
        return conn.execute(sql, params).fetchall()