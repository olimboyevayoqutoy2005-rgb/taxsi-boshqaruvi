"""CRUD amallari va biznes-logika.

Bu modul ma'lumotlar bazasi bilan ishlashning barcha funksiyalarini o'z ichiga oladi:
haydovchi qo'shish, mijoz ro'yxatga olish, buyurtma yaratish, masofaga qarab narx
hisoblash va to'lovni tasdiqlash.
"""

from typing import List, Optional

from sqlalchemy.orm import Session

from app import models, schemas

# Narx hisoblash uchun asosiy tariflar (so'm).
BASE_FARE = 5000.0      # minimal narx (chaqiruv uchun)
PRICE_PER_KM = 2500.0   # har bir kilometr uchun narx


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------
def create_driver(db: Session, data: schemas.DriverCreate) -> models.Driver:
    driver = models.Driver(**data.model_dump())
    db.add(driver)
    db.commit()
    db.refresh(driver)
    return driver


def get_driver(db: Session, driver_id: int) -> Optional[models.Driver]:
    return db.query(models.Driver).filter(models.Driver.id == driver_id).first()


def get_driver_by_phone(db: Session, phone: str) -> Optional[models.Driver]:
    return db.query(models.Driver).filter(models.Driver.phone == phone).first()


def get_drivers(db: Session, skip: int = 0, limit: int = 100) -> List[models.Driver]:
    return db.query(models.Driver).offset(skip).limit(limit).all()


def update_driver(
    db: Session, driver_id: int, data: schemas.DriverUpdate
) -> Optional[models.Driver]:
    driver = get_driver(db, driver_id)
    if driver is None:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(driver, field, value)
    db.commit()
    db.refresh(driver)
    return driver


def delete_driver(db: Session, driver_id: int) -> bool:
    driver = get_driver(db, driver_id)
    if driver is None:
        return False
    db.delete(driver)
    db.commit()
    return True


# ---------------------------------------------------------------------------
# Client
# ---------------------------------------------------------------------------
def create_client(db: Session, data: schemas.ClientCreate) -> models.Client:
    client = models.Client(**data.model_dump())
    db.add(client)
    db.commit()
    db.refresh(client)
    return client


def get_client(db: Session, client_id: int) -> Optional[models.Client]:
    return db.query(models.Client).filter(models.Client.id == client_id).first()


def get_client_by_phone(db: Session, phone: str) -> Optional[models.Client]:
    return db.query(models.Client).filter(models.Client.phone == phone).first()


def get_clients(db: Session, skip: int = 0, limit: int = 100) -> List[models.Client]:
    return db.query(models.Client).offset(skip).limit(limit).all()


def update_client(
    db: Session, client_id: int, data: schemas.ClientUpdate
) -> Optional[models.Client]:
    client = get_client(db, client_id)
    if client is None:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(client, field, value)
    db.commit()
    db.refresh(client)
    return client


def delete_client(db: Session, client_id: int) -> bool:
    client = get_client(db, client_id)
    if client is None:
        return False
    db.delete(client)
    db.commit()
    return True


# ---------------------------------------------------------------------------
# Route
# ---------------------------------------------------------------------------
def create_route(db: Session, data: schemas.RouteCreate) -> models.Route:
    route = models.Route(**data.model_dump())
    db.add(route)
    db.commit()
    db.refresh(route)
    return route


def get_route(db: Session, route_id: int) -> Optional[models.Route]:
    return db.query(models.Route).filter(models.Route.id == route_id).first()


def get_routes(db: Session, skip: int = 0, limit: int = 100) -> List[models.Route]:
    return db.query(models.Route).offset(skip).limit(limit).all()


def update_route(
    db: Session, route_id: int, data: schemas.RouteUpdate
) -> Optional[models.Route]:
    route = get_route(db, route_id)
    if route is None:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(route, field, value)
    db.commit()
    db.refresh(route)
    return route


def delete_route(db: Session, route_id: int) -> bool:
    route = get_route(db, route_id)
    if route is None:
        return False
    db.delete(route)
    db.commit()
    return True


# ---------------------------------------------------------------------------
# Narx hisoblash
# ---------------------------------------------------------------------------
def calculate_price(distance_km: float, base_price: float = 0.0) -> float:
    """Masofaga qarab taksi safar narxini hisoblaydi.

    Formula: base_price + BASE_FARE + (distance_km * PRICE_PER_KM)

    Argumentlar tekshiriladi (L5 laboratoriya talabiga mos ravishda):
      - distance_km: 0 dan katta va 1000 km dan oshmaydigan son (bool emas);
      - base_price : manfiy bo'lmagan son (bool emas).
    """
    if isinstance(distance_km, bool) or not isinstance(distance_km, (int, float)) or not (0 < distance_km <= 1000):
        raise ValueError("Masofa 0 dan katta va 1000 km dan oshmaydigan son bo'lishi kerak")
    if isinstance(base_price, bool) or not isinstance(base_price, (int, float)) or base_price < 0:
        raise ValueError("Boshlang'ich narx manfiy bo'lmagan son bo'lishi kerak")
    price = base_price + BASE_FARE + (distance_km * PRICE_PER_KM)
    return round(price, 2)


# ---------------------------------------------------------------------------
# Order
# ---------------------------------------------------------------------------
def create_order(db: Session, data: schemas.OrderCreate) -> models.Order:
    """Yangi buyurtma yaratadi va masofaga qarab narxni hisoblaydi.

    Raises:
        ValueError: mijoz topilmasa yoki yo'nalish berilmasa.
    """
    client = get_client(db, data.client_id)
    if client is None:
        raise ValueError("Mijoz topilmadi")

    price = 0.0
    if data.route_id is not None:
        route = get_route(db, data.route_id)
        if route is None:
            raise ValueError("Yo'nalish topilmadi")
        price = calculate_price(route.distance_km, route.base_price)

    order = models.Order(
        client_id=data.client_id,
        driver_id=data.driver_id,
        route_id=data.route_id,
        price=price,
        status=models.OrderStatus.PENDING,
    )
    db.add(order)

    # Haydovchi tayinlangan bo'lsa uni band qilamiz.
    if data.driver_id is not None:
        driver = get_driver(db, data.driver_id)
        if driver is not None:
            driver.status = models.DriverStatus.BUSY

    db.commit()
    db.refresh(order)
    return order


def get_order(db: Session, order_id: int) -> Optional[models.Order]:
    return db.query(models.Order).filter(models.Order.id == order_id).first()


def get_orders(db: Session, skip: int = 0, limit: int = 100) -> List[models.Order]:
    return db.query(models.Order).offset(skip).limit(limit).all()


def update_order(
    db: Session, order_id: int, data: schemas.OrderUpdate
) -> Optional[models.Order]:
    order = get_order(db, order_id)
    if order is None:
        return None

    payload = data.model_dump(exclude_unset=True)

    # Haydovchi o'zgarsa, yangi haydovchini band qilamiz.
    if "driver_id" in payload and payload["driver_id"] is not None:
        driver = get_driver(db, payload["driver_id"])
        if driver is None:
            raise ValueError("Haydovchi topilmadi")
        driver.status = models.DriverStatus.BUSY
        order.driver_id = payload["driver_id"]

    if "route_id" in payload and payload["route_id"] is not None:
        route = get_route(db, payload["route_id"])
        if route is None:
            raise ValueError("Yo'nalish topilmadi")
        order.route_id = route.id
        order.price = calculate_price(route.distance_km, route.base_price)

    if "status" in payload and payload["status"] is not None:
        order.status = payload["status"]
        # Buyurtma yakunlanganda haydovchini bo'shatamiz.
        if payload["status"] in (
            models.OrderStatus.COMPLETED,
            models.OrderStatus.CANCELLED,
        ) and order.driver is not None:
            order.driver.status = models.DriverStatus.AVAILABLE

    db.commit()
    db.refresh(order)
    return order


def delete_order(db: Session, order_id: int) -> bool:
    order = get_order(db, order_id)
    if order is None:
        return False
    db.delete(order)
    db.commit()
    return True


# ---------------------------------------------------------------------------
# Payment
# ---------------------------------------------------------------------------
def create_payment(db: Session, data: schemas.PaymentCreate) -> models.Payment:
    """Buyurtma uchun to'lov yozuvi yaratadi.

    Rules:
        - Buyurtma mavjud bo'lishi kerak.
        - Bitta buyurtmaga bitta to'lov (order_id unique) - takroriy to'lov taqiqlanadi.
        - Summa berilmasa yoki 0 bo'lsa, buyurtma narxi olinadi.

    Raises:
        ValueError: buyurtma topilmasa, to'lov allaqachon mavjud bo'lsa yoki
            summani aniqlab bo'lmasa.
    """
    order = get_order(db, data.order_id)
    if order is None:
        raise ValueError("Buyurtma topilmadi")

    # Bitta buyurtmaga bitta to'lov - takrorlanishni tushunarli xato bilan qaytaramiz.
    existing = (
        db.query(models.Payment)
        .filter(models.Payment.order_id == data.order_id)
        .first()
    )
    if existing is not None:
        raise ValueError("Bu buyurtma uchun to'lov allaqachon mavjud")

    # Summa: kiritilgan bo'lsa uni, aks holda buyurtma narxini olamiz.
    amount = data.amount if (data.amount is not None and data.amount > 0) else order.price
    if amount is None or amount <= 0:
        raise ValueError("To'lov summasini kiriting (buyurtma narxi 0)")

    payment = models.Payment(
        order_id=data.order_id,
        amount=round(amount, 2),
        method=data.method,
        status=models.PaymentStatus.PENDING,
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment


def get_payment(db: Session, payment_id: int) -> Optional[models.Payment]:
    return db.query(models.Payment).filter(models.Payment.id == payment_id).first()


def get_payments(db: Session, skip: int = 0, limit: int = 100) -> List[models.Payment]:
    return db.query(models.Payment).offset(skip).limit(limit).all()


def confirm_payment(db: Session, payment_id: int) -> Optional[models.Payment]:
    """To'lovni tasdiqlaydi: holat 'paid' bo'ladi va buyurtma yakunlanadi.

    To'lov tasdiqlangach tegishli buyurtma 'completed' holatiga o'tadi va
    biriktirilgan haydovchi bo'shatiladi (available).
    """
    payment = get_payment(db, payment_id)
    if payment is None:
        return None

    # Allaqachon to'langan bo'lsa qayta o'zgartirmaymiz (idempotent).
    if payment.status == models.PaymentStatus.PAID:
        return payment

    payment.status = models.PaymentStatus.PAID

    order = payment.order
    if order is not None and order.status != models.OrderStatus.COMPLETED:
        order.status = models.OrderStatus.COMPLETED
        if order.driver is not None:
            order.driver.status = models.DriverStatus.AVAILABLE

    db.commit()
    db.refresh(payment)
    return payment


def update_payment(
    db: Session, payment_id: int, data: schemas.PaymentUpdate
) -> Optional[models.Payment]:
    payment = get_payment(db, payment_id)
    if payment is None:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(payment, field, value)
    db.commit()
    db.refresh(payment)
    return payment


def delete_payment(db: Session, payment_id: int) -> bool:
    payment = get_payment(db, payment_id)
    if payment is None:
        return False
    db.delete(payment)
    db.commit()
    return True
