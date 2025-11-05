from pymongo import MongoClient
from config import MONGODB_URI, DB_NAME

def get_collection(collection_name):
    client = MongoClient(MONGODB_URI)
    db = client[DB_NAME]
    return db[collection_name]
