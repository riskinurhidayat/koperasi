import frappe
from koperasi.api.auth import register

def test_register():
    test_email = "new_member@koperasi.com"
    
    # Clean up first
    if frappe.db.exists("User", test_email):
        user = frappe.get_doc("User", test_email)
        frappe.delete_doc("User", test_email)
        # Also clean up profile
        if frappe.db.exists("User Profile Koperasi", {"user": test_email}):
            p = frappe.db.get_value("User Profile Koperasi", {"user": test_email})
            frappe.delete_doc("User Profile Koperasi", p)

    # Call register
    try:
        res = register(
            email=test_email,
            password="StrongPassword123!",
            full_name="New Member Test",
            phone="081234567890",
            address="Jl. Test No. 123"
        )
        print(f"Result: {res}")
        
        # Verify User Created
        assert frappe.db.exists("User", test_email)
        u = frappe.get_doc("User", test_email)
        print(f"User created: {u.name}, Enabled: {u.enabled}")
        
        # Verify Profile Created
        assert frappe.db.exists("User Profile Koperasi", {"user": test_email})
        p = frappe.get_doc("User Profile Koperasi", {"user": test_email})
        print(f"Profile created: {p.name}, Name: {p.full_name}")

    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_register()
