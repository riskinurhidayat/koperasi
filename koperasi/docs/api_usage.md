# API Usage Guide

This document outlines how to test and use the Koperasi API.

## Authentication

### Simulating OAuth 2.0 (Bearer Token)
To test API endpoints that require authentication (like mobile app integration), you can generate a Bearer Token using the simulation script.

1.  **Run the Simulation Script**:
    ```bash
    bench --site site1.local execute koperasi.simulate_oauth.simulate_oauth_flow
    ```
    *This generates a token for `demo@koperasi.com` by default.*

    **To generate for a specific user:**
    ```bash
    bench --site site1.local execute koperasi.simulate_oauth.simulate_oauth_flow --args "Administrator"
    ```
    *(Replace "Administrator" with any valid email/username)*

    *Note: The script automatically creates an OAuth Client and generates a fresh Access Token for `demo@koperasi.com` valid for 1 hour.*

    **Sample Output**:
    ```text
    ACCESS TOKEN: 7c1179e9d86434bac3c9b429572a78
    REFRESH TOKEN: 4977347808b355bf449251283c10fe
    ```

2.  **Using the Token**:
    Include the token in the `Authorization` header of your HTTP requests.

    **Example (cURL)**:
    ```bash
    curl -X GET http://localhost:8000/api/method/frappe.auth.get_logged_user \
         -H "Authorization: Bearer <ACCESS_TOKEN>"
    ```

    **Response**:
    ```json
    {
        "message": "demo@koperasi.com"
    }
    ```

## Registration Endpoint
- **URL**: `/api/method/koperasi.api.auth.register`
- **Method**: `POST`
- **Body**:
    ```json
    {
        "full_name": "Test User",
        "email": "test@example.com",
        "password": "Password123!",
        "phone": "08123456789",
        "address": "Jl. Test No. 1"
    }
    ```

## Forgot Password Endpoint
- **URL**: `/api/method/koperasi.api.auth.forgot_password`
- **Method**: `POST`
- **Body**:
    ```json
    {
        "user": "test@example.com"
    }
    ```
