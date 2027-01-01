from flask import Flask, jsonify
from db import get_connection

app = Flask(__name__)

@app.route("/")
def home():
    return "India Eatz Backend is Running!"

@app.route("/api/test-db")
def test_db():
    try:
        conn = get_connection()
        conn.close()
        return jsonify({"message": "MySQL Connected Successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/foods")
def get_foods():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM Food")
        foods = cursor.fetchall()

        cursor.close()
        conn.close()

        return jsonify(foods)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)