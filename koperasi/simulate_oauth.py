import frappe
import requests
import sys
from frappe.utils import get_url, now_datetime
from datetime import timedelta

def simulate_oauth_flow(user=None):
    # If not passed as argument, check sys.argv or default
    if not user:
        if len(sys.argv) > 1 and "@" in sys.argv[1]:
             user = sys.argv[1]
        else:
             user = "demo@koperasi.com"

    print(f"--- Simulating OAuth Flow for '{user}' ---")

    # 1. Ensure User Exists
    if not frappe.db.exists("User", user):
        print(f"Error: User {user} does not exist.")
        return

    # 2. Get or Create OAuth Client
    client_name = "Koperasi Mobile App Simulation"
    client_id = frappe.db.get_value("OAuth Client", {"app_name": client_name}, "client_id")

    if not client_id:
        print("Creating new OAuth Client...")
        client = frappe.new_doc("OAuth Client")
        client.app_name = client_name
        client.user = user # App Owner
        client.scopes = "all openid"
        client.redirect_uris = "http://localhost:8000/api/method/koperasi.api.auth.callback"
        client.default_redirect_uri = "http://localhost:8000/api/method/koperasi.api.auth.callback"
        client.grant_types = "Authorization Code"
        client.response_types = "Code"
        client.save(ignore_permissions=True)
        frappe.db.commit()
        client_id = client.client_id
        print(f"Created OAuth Client: {client_id}")
    else:
        print(f"Using existing OAuth Client: {client_id}")

    # 3. Generate Bearer Token
    print("Generating Bearer Token...")

    # Revoke existing tokens for cleanliness
    frappe.db.delete("OAuth Bearer Token", {"user": user, "client": client_id})

    token_doc = frappe.new_doc("OAuth Bearer Token")
    token_doc.client = client_id
    token_doc.user = user
    token_doc.scopes = "all openid"
    token_doc.status = "Active"
    token_doc.expiration_time = now_datetime() + timedelta(seconds=3600)

    # Manually generate tokens
    token_doc.access_token = frappe.generate_hash(length=30)
    token_doc.refresh_token = frappe.generate_hash(length=30)

    token_doc.save(ignore_permissions=True)
    frappe.db.commit()

    access_token = token_doc.access_token
    refresh_token = token_doc.refresh_token

    print("\n" + "="*40)
    print(f"ACCESS TOKEN: {access_token}")
    print(f"REFRESH TOKEN: {refresh_token}")
    print("="*40 + "\n")

    # 4. Verify Token
    print("Verifying Token with API Request to /api/method/frappe.auth.get_logged_user...")
    
    # Use localhost specifically to avoid site1.local resolution issues in some environments
    url = "http://localhost:8000/api/method/frappe.auth.get_logged_user"
    
    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            print("SUCCESS! API Response:")
            print(response.json())
        else:
            print(f"FAILED. Status Code: {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"Error during request: {e}")

if __name__ == "__main__":
    simulate_oauth_flow()
