
import urllib.request
import urllib.parse
import json
import os

BASE_URL = "http://127.0.0.1:5000"

def verify():
    print("Verifying Application...")
    
    # 1. Register
    print("1. Attempting Registration...")
    try:
        url = f"{BASE_URL}/register"
        data = urllib.parse.urlencode({'username': 'newuser', 'password': 'password123'}).encode()
        req = urllib.request.Request(url, data=data, method='POST')
        
        try:
            with urllib.request.urlopen(req) as response:
                print(f"SUCCESS: Registration response {response.status}")
                # Check for redirect? urllib follows redirects by default.
                # If we landed on login page, it's good.
                content = response.read().decode('utf-8')
                if "Login" in content:
                     print("SUCCESS: Redirected to login page.")
                else:
                     print("WARNING: Did not see Login text.")
        except urllib.error.HTTPError as e:
            print(f"FAILURE: HTTP Error {e.code}")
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
