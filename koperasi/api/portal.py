import frappe

@frappe.whitelist()
def my_profile():
    """Return profil milik user yang sedang login (portal)."""
    user = frappe.session.user
    if user == "Guest":
        frappe.throw("Please login")

    profile_name = frappe.db.get_value(
        "User Profile Koperasi",
        {"user": user},
        "name"
    )

    if not profile_name:
        return {"ok": True, "profile": None}

    profile = frappe.get_doc("User Profile Koperasi", profile_name)
    return {"ok": True, "profile": profile.as_dict()}
