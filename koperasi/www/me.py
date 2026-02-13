import frappe
from frappe import _

def get_context(context):
    if frappe.session.user == "Guest":
        frappe.throw(_("You need to be logged in to access this page"), frappe.PermissionError)

    context.current_user = frappe.get_doc("User", frappe.session.user)
    context.show_sidebar = True
    
    # Fetch User Profile Koperasi Status
    context.koperasi_status = frappe.db.get_value("User Profile Koperasi", {"user": frappe.session.user}, "status") or "Non-Active"
