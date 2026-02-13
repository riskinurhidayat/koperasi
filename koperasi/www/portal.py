import frappe
from frappe import _

def get_context(context):
    # Default values to prevent Jinja errors
    context.profile = None
    context.simpanan_pokok = {"status": "-", "total_tagihan": 0, "total_bayar": 0}
    context.simpanan_wajib = {"saldo": 0, "status": "-"}
    context.total_saldo = 0
    context.unpaid_bills_count = 0
    context.recent_transactions = []

    if frappe.session.user == "Guest":
        frappe.local.flags.redirect_location = "/login"
        raise frappe.Redirect

    # 1. Get User Profile (User Profile Koperasi)
    user_profile = frappe.db.get_value("User Profile Koperasi", {"user": frappe.session.user}, ["name", "full_name", "status"], as_dict=True)
    
    if user_profile:
        context.profile = user_profile
        
        # 2. Get Simpanan Pokok
        pokok = frappe.db.get_value("Simpanan Pokok", {"user_profile": user_profile.name}, ["name", "status", "saldo"], as_dict=True)
        if pokok:
            context.simpanan_pokok = pokok
            
            # Count Unpaid Pokok (Paid Date is Null/Empty)
            context.unpaid_bills_count += frappe.db.count("Simpanan Pokok Tagihan", 
                {"simpanan_pokok": pokok.name, "paid_date": ["in", [None, "", 0]]})

        # 3. Get Simpanan Wajib
        wajib = frappe.db.get_value("Simpanan Wajib", {"user_profile": user_profile.name}, ["name", "saldo", "status"], as_dict=True)
        if wajib:
            context.simpanan_wajib = wajib
            
            # Count Unpaid Wajib
            context.unpaid_bills_count += frappe.db.count("Simpanan Wajib Tagihan", 
                {"simpanan_wajib": wajib.name, "paid_date": ["in", [None, "", 0]]})

            # Get Logs from Simpanan Wajib Log
            context.recent_transactions = frappe.db.get_list("Simpanan Wajib Log", 
                filters={"simpanan_wajib": wajib.name}, 
                fields=["creation", "nominal", "saldo_akhir"],
                order_by="creation desc", 
                limit=5
            )

        # 4. Total Saldo
        # Simpanan Pokok uses 'saldo' field now? Checked JSON, yes it has 'saldo' field idx 3.
        # But in previous code context.simpanan_pokok.get("total_bayar", 0) was used.
        # Check Simpanan Pokok JSON again. Step 371 did not show Simpanan Pokok JSON, it showed Tagihan.
        # Step 208/220 showed Simpanan Pokok JSON.
        # Fields: user_profile, status, saldo. 
        # So use 'saldo'.
        context.total_saldo = (context.simpanan_wajib.get("saldo", 0) or 0) + (context.simpanan_pokok.get("saldo", 0) or 0)
