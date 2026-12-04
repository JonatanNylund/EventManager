import os
from dotenv import load_dotenv


class Config:
    SECRET_KEY = os.urandom(32).hex()
    DB_PATH = 'main.db'
    GOOGLE_CLIENT_ID = os.getenv("CLIENT_ID")
    GOOGLE_CLIENT_SECRET = os.getenv("CLIENT_SECRET")