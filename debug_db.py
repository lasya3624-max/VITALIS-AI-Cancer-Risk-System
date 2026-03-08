from utils.database import get_db
import os
from dotenv import load_dotenv

# Force reload of .env
load_dotenv(override=True)

print("--- VITALIS Database Connection Debugger ---")
print(f"Current Working Directory: {os.getcwd()}")
print(f"Checking for .env file: {os.path.exists('.env')}")

uri = os.getenv('MONGO_URI')
if uri:
    # Obfuscate password for display
    safe_uri = uri
    if "@" in uri:
        part1 = uri.split("@")[0]
        part2 = uri.split("@")[1]
        if ":" in part1:
            user = part1.split(":")[0] # mongodb+srv://user
            safe_uri = f"{user}:****@{part2}"
    print(f"Loaded URI from .env: {safe_uri}")
    
    if "<db_password>" in uri:
        print("\n❌ ERROR: You have not replaced '<db_password>' with your actual password in the .env file!")
        print("Please open the .env file and paste your real database password.")
else:
    print("\n❌ ERROR: MONGO_URI not found in environment variables.")

print("\nAttempting to connect...")
db = get_db()

if db is not None:
    print("\n✅ SUCCESS! Connection established.")
    print(f"Database Name: {db.name}")
else:
    print("\n❌ FAILED. See error message above.")
