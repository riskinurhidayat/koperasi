import frappe
import frappe.utils

@frappe.whitelist(allow_guest=True)
def register(email=None, password=None, full_name=None, phone=None, address=None, **kwargs):
    data = frappe.form_dict
    email = (email or data.get("email") or "").strip()
    password = password or data.get("password")
    full_name = (full_name or data.get("full_name") or "").strip()
    phone = (phone or data.get("phone") or "").strip()
    address = (address or data.get("address") or "").strip()

    if not email or not password or not full_name:
        return {"ok": False, "message": "Email, Password, dan Full Name wajib diisi"}

    if frappe.db.exists("User", email):
        return {"ok": False, "message": "Email sudah terdaftar"}

    user = frappe.get_doc({
        "doctype": "User",
        "email": email,
        "first_name": full_name,
        "enabled": 1,
        "send_welcome_email": 0
    })
    user.flags.ignore_permissions = True
    user.insert()

    user.new_password = password
    user.flags.ignore_permissions = True
    user.save()

    profile = frappe.get_doc({
        "doctype": "User Profile Koperasi",
        "user": user.name,       # WAJIB (field User * mandatory di DocType kamu)
        "full_name": full_name,  # WAJIB
        "email": email,
        "phone": phone,
        "address": address
    })
    profile.flags.ignore_permissions = True
    profile.insert()

    frappe.db.commit()
    return {"ok": True, "user": user.name, "profile": profile.name}

@frappe.whitelist(allow_guest=True)
def forgot_password(email):
    email = (email or "").strip()
    if not email:
        return {"ok": False, "message": "Email wajib diisi"}

    if not frappe.db.exists("User", email):
        return {"ok": False, "message": "Email tidak terdaftar"}

    try:
        user = frappe.get_doc("User", email)
        # Check if user is enabled
        if not user.enabled:
             return {"ok": False, "message": "Akun Anda dinonaktifkan. Hubungi admin."}
        
        # standard reset password (queues email)
        user.reset_password()
        
        # DEBUG: For localhost, retrieving the key to show the link directly
        # We need to reload the doc because reset_password() saves it to DB
        user.reload() 
        reset_link = f"{frappe.utils.get_url()}/update-password?key={user.reset_password_key}"
        
        message = f"Instruksi reset password telah dikirim ke email Anda.<br><br><b>[DEBUG MODE] Link Reset:</b><br><a href='{reset_link}' target='_blank'>Klik di sini untuk Reset Password</a>"
        
        return {"ok": True, "message": message}

    except Exception as e:
        frappe.log_error("Forgot Password Error", str(e))
        return {"ok": False, "message": "Terjadi kesalahan saat mencari akun."}
