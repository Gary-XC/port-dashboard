from connection import *
import psycopg2

def test_connection():
    conn = get_connection()
    if conn:
        try:
            cur = conn.cursor()
            cur.execute("SELECT version();")
            version = cur.fetchone()
            print("Successfully connected to PostgreSQL")
            print(f"Server version: {version[0]}")
        except psycopg2.Error as e:
            print(f"Query error: {e}")
        finally:
            cur.close()
            conn.close()
    else:
        print("Failed to get connection from pool.")

if __name__ == "__main__":
    test_connection()
