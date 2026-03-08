
from app import app
from flask import session
import datetime

# Mocking the session for admin login
def test_admin_dashboard_resilience():
    # Helper to check response
    
    with app.test_client() as client:
        with client.session_transaction() as sess:
            sess['user'] = 'admin'
            sess['role'] = 'admin'

        # We need to mock the database call. 
        # Since app.py imports assessments_collection at module level, 
        # we can monkeypatch it if we import it.
        import app as backend_app
        
        # Create a Mock Collection
        class MockCollection:
            def find(self):
                return self
            def sort(self, key, direction):
                # Return a list of "bad" data
                return [
                    {
                        "username": "good_user",
                        "date": datetime.datetime.now(),
                        "input": {"age": 30, "gender": "Male"},
                        "prediction": {"risk_level": "Low", "cancer_type": "None"},
                        "alert": False
                    },
                    {
                        "username": "bad_date_user",
                        "date": "2023-01-01", # String date (would crash strftime)
                        "input": {"age": 25, "gender": "Female"},
                        "prediction": {"risk_level": "High"},
                        "alert": True
                    },
                    {
                        "username": "missing_data_user",
                        # Missing date
                        # Missing input
                        # Missing prediction
                    }
                ]

        # Patch the collection
        backend_app.assessments_collection = MockCollection()

        # Request the page
        response = client.get('/admin')

        # Check if it loaded successfully
        if response.status_code == 200:
            print("SUCCESS: Dashboard loaded with 200 OK.")
            if b"bad_date_user" in response.data:
                print("SUCCESS: Found bad record text on page.")
            else:
                print("WARNING: Bad record content not found (maybe filtered out?)")
                
            if b"Unknown" in response.data or b"N/A" in response.data:
                print("SUCCESS: Fallback text found.")
        else:
            print(f"FAILED: Status code {response.status_code}")
            try:
                print(response.data.decode('utf-8'))
            except:
                print("Could not decode response data.")

if __name__ == "__main__":
    test_admin_dashboard_resilience()
