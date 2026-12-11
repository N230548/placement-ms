import bcrypt
from db import get_db_connection

connection = get_db_connection()
cursor = connection.cursor()

cursor.execute(
    "SELECT PasswordHash FROM UserAccount WHERE Username = %s",
    ("aarav.patel",)
)

result = cursor.fetchone()

if result:
    stored_hash = result[0].encode("utf-8")

    if bcrypt.checkpw(b"hello123", stored_hash):
        print("Password verification successful")
    else:
        print("Password does not match")

else:
    print("Username not found")

cursor.close()
connection.close()