import requests

BASE_URL = "http://127.0.0.1:8000"

def test_api():
    # 1. Register User
    print("Testing Registration...")
    response = requests.post(f"{BASE_URL}/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "password123",
        "role": "user"
    })
    if response.status_code == 200:
        print("User Registered:", response.json())
    else:
        print("Registration Failed (might already exist):", response.text)

    # 2. Login
    print("\nTesting Login...")
    response = requests.post(f"{BASE_URL}/token", data={
        "username": "testuser",
        "password": "password123"
    })
    token = response.json().get("access_token")
    print("Token received:", token is not None)

    # 3. Access Protected Route
    print("\nTesting Protected Route (/users/me)...")
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/users/me", headers=headers)
    print("Current User:", response.json())

    # 4. Test RBAC (User trying to list all users - should fail)
    print("\nTesting RBAC (User accessing /users/)...")
    response = requests.get(f"{BASE_URL}/users/", headers=headers)
    print("Status Code (Expected 403):", response.status_code)
    
    # 5. Register Admin
    print("\nRegistering Admin...")
    response = requests.post(f"{BASE_URL}/register", json={
        "username": "adminuser",
        "email": "admin@example.com",
        "password": "adminpassword",
        "role": "admin"
    })
    
    # 6. Login Admin
    print("\nLogin Admin...")
    response = requests.post(f"{BASE_URL}/token", data={
        "username": "adminuser",
        "password": "adminpassword"
    })
    admin_token = response.json().get("access_token")
    
    # 7. Test Admin Access
    print("\nTesting Admin Access (/users/)...")
    headers = {"Authorization": f"Bearer {admin_token}"}
    response = requests.get(f"{BASE_URL}/users/", headers=headers)
    print("Admin List Users Success:", response.status_code == 200)
    if response.status_code == 200:
        print("Number of users:", len(response.json()))

if __name__ == "__main__":
    try:
        test_api()
    except Exception as e:
        print(f"Error: {e}")
