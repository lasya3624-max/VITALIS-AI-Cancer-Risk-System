
import os
from pymongo import MongoClient
from dotenv import load_dotenv
import threading

# Load env variables
load_dotenv()

uri = os.getenv('MONGO_URI')
print(f"Testing connection to: {uri}")

def test_connection():
    try:
        client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        # Force a connection
        client.admin.command('ping')
        print("SUCCESS: Connected to MongoDB!")
    except Exception as e:
        print(f"FAILURE: Could not connect to MongoDB.")
        print(f"Error: {e}")

if __name__ == "__main__":
    t = threading.Thread(target=test_connection)
    t.start()
    t.join()
