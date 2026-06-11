from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="crm"
    )


def create_crm_lead(name, email, address):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO leads (name, email, address) VALUES (%s, %s, %s)",
        (name, email, address)
    )

    conn.commit()
    conn.close()

    return {"status": "success", "message": "Lead saved in MySQL"}


def get_all_leads():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM leads")
    rows = cursor.fetchall()

    conn.close()

    return [
        {"id": r[0], "name": r[1], "email": r[2], "address": r[3]}
        for r in rows
    ]


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    return jsonify(create_crm_lead(
        data.get("name"),
        data.get("email"),
        data.get("address")
    ))


@app.route("/leads", methods=["GET"])
def leads():
    return jsonify(get_all_leads())


if __name__ == "__main__":
    app.run(debug=True, port=5000)