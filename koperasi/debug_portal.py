import frappe
from koperasi.koperasi.www.portal import get_context

def debug_portal():
    # Mock session
    user = "demo@koperasi.com"
    frappe.session.user = user
    
    context = frappe._dict()
    try:
        get_context(context)
        print("Portal Context Loaded Successfully:")
        print(context)
    except Exception as e:
        print("Portal Failed:")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_portal()
