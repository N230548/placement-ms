
from flask import Flask, jsonify, request
from flask_cors import CORS
from db import get_db_connection
import bcrypt

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({
        "message": "Placement Management System API is running!"
    })

@app.route("/students")
def get_students():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Student")
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return jsonify(students)


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"message": "Username and password are required"}), 400

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT UserID, Username, PasswordHash, Role,
                   StudentID, CompanyID, OfficerID
            FROM UserAccount
            WHERE Username = %s
            """,
            (username,)
        )

        user = cursor.fetchone()

        if user and bcrypt.checkpw(
            password.encode("utf-8"),
            user["PasswordHash"].encode("utf-8")
        ):
            return jsonify({
                "message": "Login successful",
                "user": {
                    "userID": user["UserID"],
                    "username": user["Username"],
                    "role": user["Role"],
                    "studentID": user["StudentID"],
                    "companyID": user["CompanyID"],
                    "officerID": user["OfficerID"]
                }
            })

        return jsonify({"message": "Invalid username or password"}), 401

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    app.run(debug=True)
