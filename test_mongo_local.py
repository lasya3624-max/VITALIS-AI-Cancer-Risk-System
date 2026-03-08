from pymongo import MongoClient

try:
    client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=2000)
    client.admin.command('ping')
    print("Local MongoDB is running!")
except Exception as e:
    print(f"Local MongoDB not available: {e}")
