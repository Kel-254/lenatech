
import os
import getpass

import psycopg
from psycopg.rows import dict_row
from werkzeug.security import generate_password_hash
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is missing. Check your .env file.")

username = input("Enter admin username: ").strip()
password = getpass.getpass("Enter admin password: ")

if not username or not password:
    raise ValueError("Username and password cannot be empty.")

hashed_password = generate_password_hash(password)

connection = psycopg.connect(
    DATABASE_URL,
    row_factory=dict_row
)

try:
    existing_admin = connection.execute(
        "SELECT id FROM admins WHERE username = %s",
        (username,)
    ).fetchone()

    if existing_admin:
        print("An admin with this username already exists.")
    else:
        connection.execute(
            """
            INSERT INTO admins (username, password)
            VALUES (%s, %s)
            """,
            (username, hashed_password)
        )

        connection.commit()
        print("Admin account created successfully!")

finally:
    connection.close()
