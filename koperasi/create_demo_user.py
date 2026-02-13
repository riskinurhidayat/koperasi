import frappe
from koperasi.koperasi.doctype.user_profile_koperasi.user_profile_koperasi import UserProfileKoperasi

def create_demo_user():
    user_email = "demo@koperasi.com"
    
    # 1. Create User if not exists
    if not frappe.db.exists("User", user_email):
        user = frappe.get_doc({
            "doctype": "User",
            "email": user_email,
            "first_name": "Demo Anggota",
            "enabled": 1,
            "send_welcome_email": 0
        }).insert(ignore_permissions=True)
        print(f"Created User: {user.name}")
    else:
        print(f"User {user_email} already exists")

    # 2. Create Profile if not exists
    if not frappe.db.exists("User Profile Koperasi", {"user": user_email}):
        upk = frappe.get_doc({
            "doctype": "User Profile Koperasi",
            "user": user_email,
            "full_name": "Demo Anggota Koperasi",
            "status": "Active",
            "address": "Jl. Merdeka No. 45"
        }).insert(ignore_permissions=True)
        print(f"Created Profile: {upk.name}")
    else:
        print(f"Profile for {user_email} already exists")

    frappe.db.commit()

if __name__ == "__main__":
    create_demo_user()
