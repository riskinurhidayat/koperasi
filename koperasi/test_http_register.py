import requests
import json

def test_http_register():
    url = "http://localhost:8000/api/method/koperasi.api.auth.register"
    data = {
        "email": "http_test@koperasi.com",
        "password": "StrongPassword123!",
        "full_name": "HTTP Test User",
        "phone": "08999999999",
        "address": "Web Test Address"
    }
    
    try:
        # First get the page to get CSRF token? 
        # For API calls, if we are guest, we might not need CSRF or we need to get it from cookies.
        # But standard frappe.call from browser sends X-Frappe-CSRF-Token.
        
        # Let's try simple post first.
        response = requests.post(url, data=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_http_register()
