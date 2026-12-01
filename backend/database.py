import os
import mysql.connector

conn = mysql.connector.connect(
    host=os.environ["DB_HOST"],
    port=int(os.getenv("DB_PORT", "4000")),
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    database=os.getenv("DB_NAME", "test"),
    ssl_verify_cert=os.getenv("DB_SSL", "true").lower() == "true",
    ssl_verify_identity=os.getenv("DB_SSL", "true").lower() == "true",
)

print("Database Connected Successfully")