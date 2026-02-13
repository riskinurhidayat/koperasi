import frappe
from koperasi.api.auth import forgot_password

def test_fp():
    email = "demo@koperasi.com"
    # Ensure user exists (created in previous step)
    if not frappe.db.exists("User", email):
        print(f"User {email} does not exist. Creating...")
        # Create dummy user
        user = frappe.get_doc({
            "doctype": "User",
            "email": email,
            "first_name": "Demo",
            "enabled": 1
        }).insert(ignore_permissions=True)
    
    # Call the function
    try:
        res = forgot_password(email)
        print(f"Result: {res}")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_fp()
