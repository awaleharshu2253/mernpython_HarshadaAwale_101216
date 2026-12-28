# Pool connection

from mysql.connector import pooling

from dotenv import load_dotenv

import os

load_dotenv()

#Create a pool connection

db_pool = pooling.MySQLConnectionPool(
    host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_APPDB")
)

def get_connection():
    return db_pool.get_connection()