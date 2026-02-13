import frappe

def generate_test_token():
    user = "demo@koperasi.com"
    app_name = "Koperasi Mobile App"
    
    if not frappe.db.exists("User", user):
        print(f"User {user} does not exist.")
        return

    # 1. Create/Get OAuth Client
    client_name = frappe.db.get_value("OAuth Client", {"app_name": app_name}, "name")
    if not client_name:
        client = frappe.new_doc("OAuth Client")
        client.app_name = app_name
        client.user = user
        client.scopes = "all openid"
        client.redirect_uris = "http://localhost:8000/api/method/frappe.integrations.oauth2.approve"
        client.default_redirect_uri = "http://localhost:8000/api/method/frappe.integrations.oauth2.approve"
        client.grant_type = "Authorization Code"
        client.response_type = "Code"
        client.save(ignore_permissions=True)
        frappe.db.commit()
        client_id = client.client_id
        # print(f"Created OAuth Client: {client_id}")
    else:
        client = frappe.get_doc("OAuth Client", client_name)
        client_id = client.client_id
        # print(f"Using existing OAuth Client: {client_id}")

    # 2. Generate Bearer Token
    token = frappe.new_doc("OAuth Bearer Token")
    token.client = client_id
    token.user = user
    token.scopes = "all openid"
    token.expires_in = 36000
    token.refresh_token = frappe.generate_hash(length=30)
    token.access_token = frappe.generate_hash(length=30)
    token.save(ignore_permissions=True)
    frappe.db.commit()
    
    print(f"Access Token: {token.access_token}")
