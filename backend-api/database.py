import psycopg2
from psycopg2.extras import RealDictCursor
from contextlib import contextmanager

# Configuración de conexión para Windows
DB_CONFIG = {
    'host': 'localhost',
    'database': 'escuela_db',
    'user': 'postgres',
    'password': 'linux',  # Cambiar por la contraseña que estableciste
    'port': '5432'  # Puerto por defecto de PostgreSQL
}

@contextmanager
def get_db_connection():
    conn = psycopg2.connect(**DB_CONFIG, cursor_factory=RealDictCursor)
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()