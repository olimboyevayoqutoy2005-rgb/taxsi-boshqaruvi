"""Pydantic sxemalari - ma'lumotlarni tekshirish (validation) uchun."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models import DriverStatus, OrderStatus, PaymentStatus


# ---------------------------------------------------------------------------
# Driver (Haydovchi)
# ---------------------------------------------------------------------------
class DriverBase(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=120)
    phone: str = Field(..., min_length=7, max_length=20)
    car_model: str = Field(..., min_length=2, max_length=100)
    car_number: str = Field(..., min_length=3, max_length=20)
    rating: float = Field(5.0, ge=0, le=5)


class DriverCreate(DriverBase):
    pass


class DriverUpdate(BaseModel):
    full_name: Optional[str] = Field(None, min_length=2, max_length=120)
    phone: Optional[str] = Field(None, min_length=7, max_length=20)
    car_model: Optional[str] = Field(None, min_length=2, max_length=100)
    car_number: Optional[str] = Field(None, min_length=3, max_length=20)
    rating: Optional[float] = Field(None, ge=0, le=5)
    status: Optional[DriverStatus] = None


class DriverOut(DriverBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: DriverStatus
    created_at: Optional[datetime] = None


# ---------------------------------------------------------------------------
# Client (Mijoz)
# ---------------------------------------------------------------------------
class ClientBase(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=120)
    phone: str = Field(..., min_length=7, max_length=20)
    email: Optional[EmailStr] = None


class ClientCreate(ClientBase):
    pass


class ClientUpdate(BaseModel):
    full_name: Optional[str] = Field(None, min_length=2, max_length=120)
    phone: Optional[str] = Field(None, min_length=7, max_length=20)
    email: Optional[EmailStr] = None


class ClientOut(ClientBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: Optional[datetime] = None


# ---------------------------------------------------------------------------
# Route (Yo'nalish)
# ---------------------------------------------------------------------------
class RouteBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    start_point: str = Field(..., min_length=2, max_length=150)
    end_point: str = Field(..., min_length=2, max_length=150)
    distance_km: float = Field(..., gt=0)
    base_price: float = Field(0.0, ge=0)


class RouteCreate(RouteBase):
    pass


class RouteUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=150)
    start_point: Optional[str] = Field(None, min_length=2, max_length=150)
    end_point: Optional[str] = Field(None, min_length=2, max_length=150)
    distance_km: Optional[float] = Field(None, gt=0)
    base_price: Optional[float] = Field(None, ge=0)


class RouteOut(RouteBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: Optional[datetime] = None


# ---------------------------------------------------------------------------
# Order (Buyurtma)
# ---------------------------------------------------------------------------
class OrderBase(BaseModel):
    client_id: int
    driver_id: Optional[int] = None
    route_id: Optional[int] = None


class OrderCreate(OrderBase):
    pass


class OrderUpdate(BaseModel):
    driver_id: Optional[int] = None
    route_id: Optional[int] = None
    status: Optional[OrderStatus] = None


class OrderOut(OrderBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: OrderStatus
    price: float
    created_at: Optional[datetime] = None


# ---------------------------------------------------------------------------
# Payment (To'lov)
# ---------------------------------------------------------------------------
class PaymentBase(BaseModel):
    order_id: int
    amount: float = Field(..., ge=0)
    method: str = Field("cash", max_length=50)


class PaymentCreate(BaseModel):
    """Yangi to'lov.

    `amount` ixtiyoriy: bo'sh yuborilsa yoki 0 bo'lsa, buyurtma narxi olinadi.
    """

    order_id: int
    amount: Optional[float] = Field(None, ge=0)
    method: str = Field("cash", max_length=50)


class PaymentUpdate(BaseModel):
    status: Optional[PaymentStatus] = None
    method: Optional[str] = Field(None, max_length=50)


class PaymentOut(PaymentBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: PaymentStatus
    created_at: Optional[datetime] = None
