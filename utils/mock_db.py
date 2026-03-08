
import json
import os
import datetime
from datetime import timedelta

DB_FILE = 'local_db.json'

class MockCursor:
    def __init__(self, data):
        self.data = data
    
    def sort(self, key, direction=-1):
        # Basic sort support
        reverse = (direction == -1)
        try:
            self.data.sort(key=lambda x: x.get(key) or "", reverse=reverse)
        except Exception:
            pass # Best effort
        return self
    
    def __iter__(self):
        return iter(self.data)
        
    def __len__(self):
        return len(self.data)

class MockCollection:
    def __init__(self, name, db):
        self.name = name
        self.db = db
    
    def find_one(self, query):
        data = self.db.load_data().get(self.name, [])
        for item in data:
            match = True
            for k, v in query.items():
                if item.get(k) != v:
                    match = False
                    break
            if match:
                return item
        return None

    def insert_one(self, document):
        if document is None:
             return
             
        data = self.db.load_data()
        if self.name not in data:
            data[self.name] = []
        
        # Ensure we don't store objects that aren't JSON serializable directly
        # But we handle datetime in save_data
        
        data[self.name].append(document)
        self.db.save_data(data)
        return True

    def find(self, query=None):
        data = self.db.load_data().get(self.name, [])
        if query:
            filtered = []
            for item in data:
                 match = True
                 for k, v in query.items():
                    if item.get(k) != v:
                        match = False
                        break
                 if match:
                     filtered.append(item)
            return MockCursor(filtered)
        return MockCursor(data)

class MockDatabase:
    def __init__(self):
        self.name = "mock_vitalis_db"
        if not os.path.exists(DB_FILE):
             with open(DB_FILE, 'w') as f:
                 json.dump({}, f)

    def load_data(self):
        try:
             with open(DB_FILE, 'r') as f:
                 data = json.load(f)
                 return self._parse_datetimes(data)
        except Exception as e:
             # If file is corrupted or empty
             return {}
    
    def save_data(self, data):
        try:
            with open(DB_FILE, 'w') as f:
                json.dump(data, f, default=self._json_serializer, indent=4)
        except Exception as e:
            print(f"Error saving mock DB: {e}")
            
    def __getitem__(self, name):
        return MockCollection(name, self)

    def _json_serializer(self, obj):
        if isinstance(obj, (datetime.datetime, datetime.date)):
            return obj.isoformat()
        return str(obj)

    def _parse_datetimes(self, data):
        # Recursive datetime parser
        if isinstance(data, dict):
            for k, v in data.items():
                data[k] = self._parse_datetimes(v)
        elif isinstance(data, list):
            for i in range(len(data)):
                data[i] = self._parse_datetimes(data[i])
        elif isinstance(data, str):
             # Try to parse ISO format
             if len(data) > 10 and 'T' in data:
                 try:
                     return datetime.datetime.fromisoformat(data)
                 except:
                     pass
        return data

# Export a single instance if needed, or just let valid usage create one
