import pandas as pd
import psycopg2
from connection import get_connection, release_connection

csv_path = "sales-performance/database/sales_data.csv"

def import_sales_data():
    df = pd.read_csv(csv_path)
    conn = get_connection()
    if conn is None:
        print("Connection failed.")
        return
    try:
        cur = conn.cursor()
        for _, row in df.iterrows():
            cur.execute("""
                INSERT INTO public.sales_data (
                    order_id, order_date, customer_id, customer_name,
                    product_id, product_names, categories, quantity, price, total
                ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (order_id) DO NOTHING;
            """, tuple(row))
        conn.commit()
        print(f"Imported {len(df)} rows.")
    except Exception as e:
        print("Error importing:", e)
        conn.rollback()
    finally:
        release_connection(conn)

if __name__ == "__main__":
    import_sales_data()
