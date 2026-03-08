
import requests
import json
import os

BASE_URL = "http://127.0.0.1:5000"

def verify():
    print("Verifying Application...")
    
    # 1. Register
    print("1. Attempting Registration...")
    try:
        payload = {'username': 'newuser', 'password': 'password123'}
        r = requests.post(f"{BASE_URL}/register", data=payload, allow_redirects=False)
        if r.status_code == 302 and 'login' in r.headers['Location']:
            print("SUCCESS: Registration redirected to login.")
        else:
            print(f"FAILURE: Registration returned {r.status_code}")
            print(r.text[:200])
    except Exception as e:
        print(f"FAILURE: Could not connect: {e}")
        return

    # 2. Check local_db.json
    print("2. Checking local_db.json...")
    if os.path.exists("local_db.json"):
        try:
            with open("local_db.json", "r") as f:
                data = json.load(f)
                users = data.get("users", [])
                found = any(u['username'] == 'newuser' for u in users)
                if found:
                    print("SUCCESS: User found in local_db.json")
                else:
                    print("FAILURE: User NOT found in local_db.json")
        except Exception as e:
            print(f"FAILURE: Reading local_db.json: {e}")
    else:
        print("FAILURE: local_db.json does not exist.")

if __name__ == "__main__":
    verify()
