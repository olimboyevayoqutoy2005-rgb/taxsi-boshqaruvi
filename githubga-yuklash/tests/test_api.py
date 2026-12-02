"""Asosiy funksiyalar va API endpointlar uchun unit-testlar (pytest)."""

from app.crud import BASE_FARE, PRICE_PER_KM, calculate_price


# ---------------------------------------------------------------------------
# 1. Narx hisoblash funksiyasi (unit)
# ---------------------------------------------------------------------------
def test_calculate_price_basic():
    """Masofa va bazaviy narxga qarab to'g'ri hisoblashini tekshiradi."""
    price = calculate_price(distance_km=10, base_price=0)
    assert price == BASE_FARE + 10 * PRICE_PER_KM


def test_calculate_price_with_base_price():
    price = calculate_price(distance_km=5, base_price=10000)
    assert price == 10000 + BASE_FARE + 5 * PRICE_PER_KM


def test_calculate_price_invalid_distance():
    """Manfiy yoki nol masofa xato berishi kerak."""
    import pytest

    with pytest.raises(ValueError):
        calculate_price(distance_km=0)
    with pytest.raises(ValueError):
        calculate_price(distance_km=-5)


def test_calculate_price_bool_distance_rejected():
    """bool qiymat (Python'da int vorisi) xato berishi kerak."""
    import pytest

    with pytest.raises(ValueError):
        calculate_price(distance_km=True)


def test_calculate_price_non_numeric_rejected():
    """Son bo'lmagan masofa xato berishi kerak."""
    import pytest

    with pytest.raises(ValueError):
        calculate_price(distance_km="12 km")


def test_calculate_price_negative_base_rejected():
    """Manfiy boshlang'ich narx xato berishi kerak."""
    import pytest

    with pytest.raises(ValueError):
        calculate_price(distance_km=5, base_price=-1000)


# ---------------------------------------------------------------------------
# 2. Health check
# ---------------------------------------------------------------------------
def test_health_check(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


# ---------------------------------------------------------------------------
# 3. Haydovchi yaratish va ro'yxatga olish
# ---------------------------------------------------------------------------
def test_create_and_list_driver(client):
    payload = {
        "full_name": "Ali Valiyev",
        "phone": "+998901112233",
        "car_model": "Chevrolet Cobalt",
        "car_number": "01 A 123 BC",
        "rating": 4.8,
    }
    res = client.post("/api/drivers", json=payload)
    assert res.status_code == 201, res.text
    data = res.json()
    assert data["id"] > 0
    assert data["status"] == "available"

    listed = client.get("/api/drivers").json()
    assert len(listed) == 1
    assert listed[0]["full_name"] == "Ali Valiyev"


def test_duplicate_driver_phone_rejected(client):
    payload = {
        "full_name": "Ali",
        "phone": "+998901112233",
        "car_model": "Cobalt",
        "car_number": "01 A 123 BC",
    }
    assert client.post("/api/drivers", json=payload).status_code == 201
    # Xuddi shu telefon bilan ikkinchi marta - xato.
    assert client.post("/api/drivers", json=payload).status_code == 400


# ---------------------------------------------------------------------------
# 4. Mijoz ro'yxatga olish
# ---------------------------------------------------------------------------
def test_register_client(client):
    res = client.post(
        "/api/clients",
        json={"full_name": "Dilnoza Karimova", "phone": "+998935556677", "email": "dilnoza@example.com"},
    )
    assert res.status_code == 201, res.text
    assert res.json()["email"] == "dilnoza@example.com"


# ---------------------------------------------------------------------------
# 5. Yo'nalish va buyurtma yaratish (narx avtomatik hisoblanadi)
# ---------------------------------------------------------------------------
def test_create_order_calculates_price(client):
    client_id = client.post(
        "/api/clients",
        json={"full_name": "Mijoz", "phone": "+998900000001"},
    ).json()["id"]

    route_id = client.post(
        "/api/routes",
        json={
            "name": "Aeroport - Markaz",
            "start_point": "Aeroport",
            "end_point": "Markaz",
            "distance_km": 12,
            "base_price": 0,
        },
    ).json()["id"]

    order = client.post(
        "/api/orders",
        json={"client_id": client_id, "route_id": route_id},
    )
    assert order.status_code == 201, order.text
    body = order.json()
    expected = BASE_FARE + 12 * PRICE_PER_KM
    assert body["price"] == expected
    assert body["status"] == "pending"


def test_create_order_invalid_client(client):
    """Mavjud bo'lmagan mijoz bilan buyurtma - 400."""
    res = client.post("/api/orders", json={"client_id": 99999})
    assert res.status_code == 400


# ---------------------------------------------------------------------------
# 6. Buyurtma holatini o'zgartirish
# ---------------------------------------------------------------------------
def test_update_order_status(client):
    client_id = client.post(
        "/api/clients", json={"full_name": "Mijoz Bir", "phone": "+998900000002"}
    ).json()["id"]
    driver_id = client.post(
        "/api/drivers",
        json={"full_name": "Haydovchi Bir", "phone": "+998900000003", "car_model": "Cobalt", "car_number": "AA 001"},
    ).json()["id"]

    order_id = client.post(
        "/api/orders", json={"client_id": client_id, "driver_id": driver_id}
    ).json()["id"]

    res = client.patch(f"/api/orders/{order_id}", json={"status": "completed"})
    assert res.status_code == 200
    assert res.json()["status"] == "completed"

    # Haydovchi yakunlangach bo'sh holatga qaytishi kerak.
    driver = client.get(f"/api/drivers/{driver_id}").json()
    assert driver["status"] == "available"


# ---------------------------------------------------------------------------
# 7. To'lov yaratish va tasdiqlash
# ---------------------------------------------------------------------------
def test_payment_confirm(client):
    client_id = client.post(
        "/api/clients", json={"full_name": "Mijoz Ikki", "phone": "+998900000004"}
    ).json()["id"]
    route_id = client.post(
        "/api/routes",
        json={"name": "Markaz", "start_point": "Aeroport", "end_point": "Bekat", "distance_km": 7, "base_price": 0},
    ).json()["id"]
    order = client.post(
        "/api/orders", json={"client_id": client_id, "route_id": route_id}
    ).json()

    payment = client.post(
        "/api/payments", json={"order_id": order["id"], "amount": order["price"], "method": "card"}
    )
    assert payment.status_code == 201, payment.text
    pid = payment.json()["id"]
    assert payment.json()["status"] == "pending"

    confirmed = client.patch(f"/api/payments/{pid}/confirm")
    assert confirmed.status_code == 200
    assert confirmed.json()["status"] == "paid"

    # To'lov tasdiqlangach buyurtma yakunlangan holatga o'tishi kerak.
    updated_order = client.get(f"/api/orders/{order['id']}").json()
    assert updated_order["status"] == "completed"


def _make_order(client, phone):
    """Testlar uchun mijoz va yo'nalishli buyurtma yaratadi."""
    client_id = client.post(
        "/api/clients", json={"full_name": "To'lov Mijozi", "phone": phone}
    ).json()["id"]
    route_id = client.post(
        "/api/routes",
        json={"name": "To'lov yo'li", "start_point": "A nuqta", "end_point": "B nuqta", "distance_km": 4, "base_price": 0},
    ).json()["id"]
    return client.post("/api/orders", json={"client_id": client_id, "route_id": route_id}).json()


def test_payment_amount_defaults_to_order_price(client):
    """Summa ko'rsatilmasa buyurtma narxi olinishi kerak."""
    order = _make_order(client, "+998900000008")
    res = client.post("/api/payments", json={"order_id": order["id"], "method": "cash"})
    assert res.status_code == 201, res.text
    assert res.json()["amount"] == order["price"]


def test_duplicate_payment_rejected(client):
    """Bitta buyurtmaga ikkinchi to'lov 400 bilan rad etilishi kerak."""
    order = _make_order(client, "+998900000009")
    assert client.post("/api/payments", json={"order_id": order["id"]}).status_code == 201
    second = client.post("/api/payments", json={"order_id": order["id"]})
    assert second.status_code == 400
    assert "allaqachon" in second.json()["detail"]


# ---------------------------------------------------------------------------
# 8. Dashboard statistikasi
# ---------------------------------------------------------------------------
def test_stats_endpoint(client):
    client.post("/api/clients", json={"full_name": "Stat Mijoz", "phone": "+998900000005"})
    client.post(
        "/api/drivers",
        json={"full_name": "Stat Haydovchi", "phone": "+998900000006", "car_model": "Cobalt", "car_number": "BB 002"},
    )
    stats = client.get("/api/stats").json()
    assert stats["drivers"] == 1
    assert stats["clients"] == 1
    assert "revenue" in stats


# ---------------------------------------------------------------------------
# 9. O'chirish (404 holati)
# ---------------------------------------------------------------------------
def test_delete_driver_and_404(client):
    driver_id = client.post(
        "/api/drivers",
        json={"full_name": "Test Haydovchi", "phone": "+998900000007", "car_model": "Cobalt", "car_number": "CC 003"},
    ).json()["id"]
    assert client.delete(f"/api/drivers/{driver_id}").status_code == 204
    assert client.get(f"/api/drivers/{driver_id}").status_code == 404
