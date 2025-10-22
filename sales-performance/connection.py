from dotenv import load_dotenv
import os

import psycopg2
from psycopg2 import pool, sql

# Load environment variables
load_dotenv()

try:
    connection_pool = pool.ThreadedConnectionPool(
        minconn=int(os.getenv("DB_MIN_CONN")), # type: ignore
        maxconn=int(os.getenv("DB_MAX_CONN")), # type: ignore
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )
except Exception as e:
    print(f"Error creating connection pool: {e}")

def get_connection():
    try:
        return connection_pool.getconn()
    except psycopg2.Error as e:
        print(f"Error getting connection from pool: {e}")
        return None
    
def release_connection(conn):
    try:
        connection_pool.putconn(conn)
    except psycopg2.Error as e:
        print(f"Error releasing connection back to pool: {e}")