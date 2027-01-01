import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="sudesh@9119499251",
        database="india_eatz"
    )
try:
    conn = get_connection()
    print("MySQL Connected Successfully!")
    conn.close()
except Exception as e:
    print("Connection Error:", e)