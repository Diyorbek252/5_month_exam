import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv('db_host')
DB_USER = os.getenv('db_user')
DB_PASSWORD = os.getenv('db_password')
DB_PORT = os.getenv('db_port')

print(DB_HOST)
print(DB_PASSWORD)
print(DB_USER)
print(DB_PORT)