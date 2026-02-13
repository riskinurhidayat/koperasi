import frappe
from koperasi.koperasi.doctype.user_profile_koperasi.user_profile_koperasi import UserProfileKoperasi
from frappe.website.website_generator import WebsiteGenerator

def verify_inheritance():
    print(f"Class: {UserProfileKoperasi}")
    print(f"Is subclass of WebsiteGenerator: {issubclass(UserProfileKoperasi, WebsiteGenerator)}")
    
if __name__ == "__main__":
    verify_inheritance()
