import frappe

@frappe.whitelist()
def toggle_user(email: str, enabled: int):
    """
    enabled = 1 (aktif), 0 (nonaktif)
    """
    if frappe.session.user == "Guest":
        frappe.throw("Login required")

    if not (frappe.has_role("System Manager") or frappe.has_role("Koperasi Admin")):
        frappe.throw("Not permitted")

    if not email:
        frappe.throw("Email is required")

    if not frappe.db.exists("User", email):
        frappe.throw("User not found")

    user = frappe.get_doc("User", email)
    user.enabled = int(enabled)
    user.save(ignore_permissions=True)
    frappe.db.commit()

    return {
        "ok": True,
        "email": email,
        "enabled": user.enabled
    }
