from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

# Default to local if not specified
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
DB_NAME = 'vitalis_db'

def get_db():
    # Try Configured URI
    try:
        # Increase timeout to 5s for initial check
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        client.admin.command('ping')
        print("Connected to MongoDB successfully (Configured URI).")
        return client[DB_NAME]
    except Exception as e:
        print(f"Failed to connect to configured MongoDB: {e}")
    
    # Try Localhost Fallback
    try:
        print("Attempting fallback to localhost:27017...")
        client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=2000)
        client.admin.command('ping')
        print("Connected to MongoDB successfully (Localhost).")
        return client[DB_NAME]
    except Exception as e:
        print(f"Failed to connect to local MongoDB: {e}")

    # Fallback to Mock DB
    print("CRITICAL WARNING: MongoDB unavailable. Switching to OFF-LINE MOCK DATABASE.")
    print("Data will be saved locally in 'local_db.json'.")
    from utils.mock_db import MockDatabase
    return MockDatabase()
