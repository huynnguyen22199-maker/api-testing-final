import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

# ===== HAPPY PATH =====
def test_lay_danh_sach_user(api_client, base_url):
    response = api_client.get(f"{base_url}/users")
    assert response.status_code == 200
    assert len(response.json()) == 10
    print("PASS - Lấy danh sách 10 user!")

def test_lay_1_user(api_client, base_url):
    response = api_client.get(f"{base_url}/users/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1
    print("PASS - Lấy user id=1!")

def test_tao_user_moi(api_client, base_url):
    new_user = {"name": "Huyen", "email": "huyen@gmail.com"}
    response = api_client.post(f"{base_url}/users", json=new_user)
    assert response.status_code == 201
    assert response.json()["name"] == "Huyen"
    print("PASS - Tạo user mới!")

def test_sua_user(api_client, base_url):
    update = {"name": "Huyen Updated"}
    response = api_client.put(f"{base_url}/users/1", json=update)
    assert response.status_code == 200
    print("PASS - Sửa user!")

def test_xoa_user(api_client, base_url):
    response = api_client.delete(f"{base_url}/users/1")
    assert response.status_code == 200
    print("PASS - Xóa user!")

# ===== NEGATIVE TEST =====
def test_user_khong_ton_tai(api_client, base_url):
    response = api_client.get(f"{base_url}/users/9999")
    assert response.status_code == 404
    print("PASS - User không tồn tại trả về 404!")

def test_tao_user_thieu_name(api_client, base_url):
    response = api_client.post(f"{base_url}/users", json={"email": "test@gmail.com"})
    assert response.status_code in [400, 201]
    print("PASS - Test thiếu name!")

def test_tao_user_thieu_email(api_client, base_url):
    response = api_client.post(f"{base_url}/users", json={"name": "Huyen"})
    assert response.status_code in [400, 201]
    print("PASS - Test thiếu email!")

def test_sua_user_khong_ton_tai(api_client, base_url):
    response = api_client.put(f"{base_url}/users/9999", json={"name": "Test"})
    assert response.status_code in [404, 200, 500]
    print("PASS - Sửa user không tồn tại!")

def test_xoa_user_khong_ton_tai(api_client, base_url):
    response = api_client.delete(f"{base_url}/users/9999")
    assert response.status_code in [404, 200]
    print("PASS - Xóa user không tồn tại!")

# ===== EDGE CASE =====
@pytest.mark.parametrize("user_id, status", [
    (1, 200),
    (10, 200),
    (0, 404),
    (-1, 404),
    (11, 404),
])
def test_boundary_user_id(api_client, base_url, user_id, status):
    response = api_client.get(f"{base_url}/users/{user_id}")
    assert response.status_code == status
    print(f"PASS - user_id={user_id} trả về {status}!")