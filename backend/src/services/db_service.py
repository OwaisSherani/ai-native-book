import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

class DBService:
    def __init__(self):
        self.conn = None

    def get_connection(self):
        if not self.conn or self.conn.closed:
            if not DATABASE_URL:
                raise ValueError("DATABASE_URL environment variable not set.")
            self.conn = psycopg2.connect(DATABASE_URL)
        return self.conn

    def close_connection(self):
        if self.conn:
            self.conn.close()
            self.conn = None

    def execute_query(self, query: str, params: tuple = None, fetch_one: bool = False, fetch_all: bool = False):
        conn = self.get_connection()
        cur = conn.cursor()
        try:
            cur.execute(query, params)
            if fetch_one:
                return cur.fetchone()
            if fetch_all:
                return cur.fetchall()
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cur.close()

db_service = DBService()
