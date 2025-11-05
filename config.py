import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME")
MODEL_PATH = os.getenv("MODEL_PATH")
SECRET_KEY = os.getenv("SECRET_KEY")

if not MONGODB_URI:
    raise ValueError("❌ MONGODB_URI not found in .env file")
if not DB_NAME:
    raise ValueError("❌ DB_NAME not found in .env file")
