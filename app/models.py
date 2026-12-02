"""SQLAlchemy ma'lumotlar bazasi modellari.

Modellar:
    Driver  - haydovchi
    Client  - mijoz
    Route   - yo'nalish (marshrut)
    Order   - buyurtma (mijoz va haydovchini bog'laydi)
    Payment - to'lov
"""

import enum

from sqlalchemy import (
    Column,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    String,
    func,
)
from sqlalchemy.orm import relationship

from app.database import Base


class DriverStatus(str, enum.Enum):
    AVAILABLE = "available"      # bo'sh
    BUSY = "busy"                # band
    OFFLINE = "offline"          # ishlamayapti


class OrderStatus(str, enum.Enum):
    PENDING = "pending"          # kutilmoqda
    ACCEPTED = "accepted"        # qabul qilindi
    IN_PROGRESS = "in_progress"  # yo'lda
    COMPLETED = "completed"      # yakunlandi
    CANCELLED = "cancelled"      # bekor qilindi


class PaymentStatus(str, enum.Enum):
    PENDING = "pending"          # to'lanmagan
    PAID = "paid"                # to'langan
    FAILED = "failed"            # xato


class Driver(Base):
    """Haydovchi ma'lumotlari."""

    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(120), nullable=False)
    phone = Column(String(20), nullable=False, unique=True, index=True)
    car_model = Column(String(100), nullable=False)
    car_number = Column(String(20), nullable=False, unique=True)
    rating = Column(Float, default=5.0)
    status = Column(Enum(DriverStatus), default=DriverStatus.AVAILABLE, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    orders = relationship("Order", back_populates="driver")


class Client(Base):
    """Mijoz ma'lumotlari."""

    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(120), nullable=False)
    phone = Column(String(20), nullable=False, unique=True, index=True)
    email = Column(String(120), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    orders = relationship("Order", back_populates="client")


class Route(Base):
    """Yo'nalish (qatnov marshruti)."""

    __tablename__ = "routes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    start_point = Column(String(150), nullable=False)
    end_point = Column(String(150), nullable=False)
    distance_km = Column(Float, nullable=False, default=0.0)
    base_price = Column(Float, nullable=False, default=0.0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    orders = relationship("Order", back_populates="route")


class Order(Base):
    """Buyurtma: mijoz, haydovchi va yo'nalishni bog'laydi."""

    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    driver_id = Column(Integer, ForeignKey("drivers.id"), nullable=True)
    route_id = Column(Integer, ForeignKey("routes.id"), nullable=True)
    status = Column(Enum(OrderStatus), default=OrderStatus.PENDING, nullable=False)
    price = Column(Float, default=0.0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    client = relationship("Client", back_populates="orders")
    driver = relationship("Driver", back_populates="orders")
    route = relationship("Route", back_populates="orders")
    payment = relationship("Payment", back_populates="order", uselist=False)


class Payment(Base):
    """Buyurtma uchun to'lov."""

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False, unique=True)
    amount = Column(Float, nullable=False)
    method = Column(String(50), default="cash")  # cash, card, online
    status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    order = relationship("Order", back_populates="payment")
