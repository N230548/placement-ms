import bcrypt
from getpass import getpass
from db import get_db_connection

# Enter a temporary password for your sample accounts
password = getpass("Enter a temporary test password: ")

if not password:
    print("Password cannot be empty.")
    exit()

connection = get_db_connection()
cursor = connection.cursor()

cursor.execute("SELECT Username FROM UserAccount")
accounts = cursor.fetchall()

for account in accounts:
    username = account[0]

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    cursor.execute(
        "UPDATE UserAccount SET PasswordHash = %s WHERE Username = %s",
        (hashed_password, username)
    )

connection.commit()

print(f"Updated passwords for {len(accounts)} sample accounts.")

cursor.close()
connection.close()