from flask import Flask, render_template, jsonify
import mysql.connector
import os

app = Flask(__name__)

DB_CONFIG = {
    "host": "localhost",
    "user": "sini",
    "password": "lemp_OAMK",
    "database": "lempdb"
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/time')
def sql_time():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute("SELECT NOW()")
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        if row:
            return jsonify({"time": str(row[0])})
        else:
            return jsonify({"error": "no result"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

