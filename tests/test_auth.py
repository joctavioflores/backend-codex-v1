def test_register_login_and_me_flow(client):
    payload = {
        "email": "auth@example.com",
        "full_name": "Auth User",
        "password": "SecurePass123*",
    }
    register = client.post("/api/v1/auth/register", json=payload)
    assert register.status_code == 201

    login = client.post("/api/v1/auth/login", json={"email": payload["email"], "password": payload["password"]})
    assert login.status_code == 200
    token = login.json()["access_token"]

    me = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == payload["email"]


def test_forgot_and_reset_password_flow(client):
    payload = {
        "email": "reset@example.com",
        "full_name": "Reset User",
        "password": "SecurePass123*",
    }
    client.post("/api/v1/auth/register", json=payload)

    forgot = client.post("/api/v1/auth/forgot-password", json={"email": payload["email"]})
    assert forgot.status_code == 200
    reset_token = forgot.json()["reset_token"]
    assert reset_token

    reset = client.post("/api/v1/auth/reset-password", json={"token": reset_token, "new_password": "NewSecurePass123*"})
    assert reset.status_code == 204

    login = client.post("/api/v1/auth/login", json={"email": payload["email"], "password": "NewSecurePass123*"})
    assert login.status_code == 200
