"""FastAPI ilovasi - REST API endpointlari.

Ishga tushirish:
    uvicorn app.main:app --reload

Swagger hujjatlari: http://127.0.0.1:8000/docs
"""

from contextlib import asynccontextmanager
from pathlib import Path
from typing import List

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db, init_db


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Ilova ishga tushganda jadvallarni tayyorlaydi."""
    init_db()
    yield


app = FastAPI(
    title="Taksi xizmatini boshqarish tizimi",
    description="Haydovchilar, mijozlar, buyurtmalar, yo'nalishlar va to'lovlarni boshqarish uchun REST API.",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS - frontend turli domendan murojaat qilishi mumkin.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"


# ---------------------------------------------------------------------------
# Health
# ---------------------------------------------------------------------------
@app.get("/api/health", tags=["Health"])
def health_check():
    return {"status": "ok", "service": "taksi-boshqaruv"}


# ---------------------------------------------------------------------------
# Drivers
# ---------------------------------------------------------------------------
@app.post(
    "/api/drivers",
    response_model=schemas.DriverOut,
    status_code=status.HTTP_201_CREATED,
    tags=["Haydovchilar"],
)
def create_driver(payload: schemas.DriverCreate, db: Session = Depends(get_db)):
    if crud.get_driver_by_phone(db, payload.phone):
        raise HTTPException(status_code=400, detail="Bu telefon raqam allaqachon mavjud")
    return crud.create_driver(db, payload)


@app.get("/api/drivers", response_model=List[schemas.DriverOut], tags=["Haydovchilar"])
def list_drivers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_drivers(db, skip=skip, limit=limit)


@app.get("/api/drivers/{driver_id}", response_model=schemas.DriverOut, tags=["Haydovchilar"])
def get_driver(driver_id: int, db: Session = Depends(get_db)):
    driver = crud.get_driver(db, driver_id)
    if driver is None:
        raise HTTPException(status_code=404, detail="Haydovchi topilmadi")
    return driver


@app.patch("/api/drivers/{driver_id}", response_model=schemas.DriverOut, tags=["Haydovchilar"])
def update_driver(driver_id: int, payload: schemas.DriverUpdate, db: Session = Depends(get_db)):
    driver = crud.update_driver(db, driver_id, payload)
    if driver is None:
        raise HTTPException(status_code=404, detail="Haydovchi topilmadi")
    return driver


@app.delete("/api/drivers/{driver_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Haydovchilar"])
def delete_driver(driver_id: int, db: Session = Depends(get_db)):
    if not crud.delete_driver(db, driver_id):
        raise HTTPException(status_code=404, detail="Haydovchi topilmadi")
    return None


# ---------------------------------------------------------------------------
# Clients
# ---------------------------------------------------------------------------
@app.post(
    "/api/clients",
    response_model=schemas.ClientOut,
    status_code=status.HTTP_201_CREATED,
    tags=["Mijozlar"],
)
def create_client(payload: schemas.ClientCreate, db: Session = Depends(get_db)):
    if crud.get_client_by_phone(db, payload.phone):
        raise HTTPException(status_code=400, detail="Bu telefon raqam allaqachon mavjud")
    return crud.create_client(db, payload)


@app.get("/api/clients", response_model=List[schemas.ClientOut], tags=["Mijozlar"])
def list_clients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_clients(db, skip=skip, limit=limit)


@app.get("/api/clients/{client_id}", response_model=schemas.ClientOut, tags=["Mijozlar"])
def get_client(client_id: int, db: Session = Depends(get_db)):
    client = crud.get_client(db, client_id)
    if client is None:
        raise HTTPException(status_code=404, detail="Mijoz topilmadi")
    return client


@app.patch("/api/clients/{client_id}", response_model=schemas.ClientOut, tags=["Mijozlar"])
def update_client(client_id: int, payload: schemas.ClientUpdate, db: Session = Depends(get_db)):
    client = crud.update_client(db, client_id, payload)
    if client is None:
        raise HTTPException(status_code=404, detail="Mijoz topilmadi")
    return client


@app.delete("/api/clients/{client_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Mijozlar"])
def delete_client(client_id: int, db: Session = Depends(get_db)):
    if not crud.delete_client(db, client_id):
        raise HTTPException(status_code=404, detail="Mijoz topilmadi")
    return None


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@app.post(
    "/api/routes",
    response_model=schemas.RouteOut,
    status_code=status.HTTP_201_CREATED,
    tags=["Yo'nalishlar"],
)
def create_route(payload: schemas.RouteCreate, db: Session = Depends(get_db)):
    return crud.create_route(db, payload)


@app.get("/api/routes", response_model=List[schemas.RouteOut], tags=["Yo'nalishlar"])
def list_routes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_routes(db, skip=skip, limit=limit)


@app.get("/api/routes/{route_id}", response_model=schemas.RouteOut, tags=["Yo'nalishlar"])
def get_route(route_id: int, db: Session = Depends(get_db)):
    route = crud.get_route(db, route_id)
    if route is None:
        raise HTTPException(status_code=404, detail="Yo'nalish topilmadi")
    return route


@app.patch("/api/routes/{route_id}", response_model=schemas.RouteOut, tags=["Yo'nalishlar"])
def update_route(route_id: int, payload: schemas.RouteUpdate, db: Session = Depends(get_db)):
    route = crud.update_route(db, route_id, payload)
    if route is None:
        raise HTTPException(status_code=404, detail="Yo'nalish topilmadi")
    return route


@app.delete("/api/routes/{route_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Yo'nalishlar"])
def delete_route(route_id: int, db: Session = Depends(get_db)):
    if not crud.delete_route(db, route_id):
        raise HTTPException(status_code=404, detail="Yo'nalish topilmadi")
    return None


# ---------------------------------------------------------------------------
# Orders
# ---------------------------------------------------------------------------
@app.post(
    "/api/orders",
    response_model=schemas.OrderOut,
    status_code=status.HTTP_201_CREATED,
    tags=["Buyurtmalar"],
)
def create_order(payload: schemas.OrderCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_order(db, payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.get("/api/orders", response_model=List[schemas.OrderOut], tags=["Buyurtmalar"])
def list_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_orders(db, skip=skip, limit=limit)


@app.get("/api/orders/{order_id}", response_model=schemas.OrderOut, tags=["Buyurtmalar"])
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = crud.get_order(db, order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Buyurtma topilmadi")
    return order


@app.patch("/api/orders/{order_id}", response_model=schemas.OrderOut, tags=["Buyurtmalar"])
def update_order(order_id: int, payload: schemas.OrderUpdate, db: Session = Depends(get_db)):
    try:
        order = crud.update_order(db, order_id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    if order is None:
        raise HTTPException(status_code=404, detail="Buyurtma topilmadi")
    return order


@app.delete("/api/orders/{order_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Buyurtmalar"])
def delete_order(order_id: int, db: Session = Depends(get_db)):
    if not crud.delete_order(db, order_id):
        raise HTTPException(status_code=404, detail="Buyurtma topilmadi")
    return None


# ---------------------------------------------------------------------------
# Payments
# ---------------------------------------------------------------------------
@app.post(
    "/api/payments",
    response_model=schemas.PaymentOut,
    status_code=status.HTTP_201_CREATED,
    tags=["To'lovlar"],
)
def create_payment(payload: schemas.PaymentCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_payment(db, payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.get("/api/payments", response_model=List[schemas.PaymentOut], tags=["To'lovlar"])
def list_payments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_payments(db, skip=skip, limit=limit)


@app.patch(
    "/api/payments/{payment_id}/confirm",
    response_model=schemas.PaymentOut,
    tags=["To'lovlar"],
)
def confirm_payment(payment_id: int, db: Session = Depends(get_db)):
    payment = crud.confirm_payment(db, payment_id)
    if payment is None:
        raise HTTPException(status_code=404, detail="To'lov topilmadi")
    return payment


@app.patch("/api/payments/{payment_id}", response_model=schemas.PaymentOut, tags=["To'lovlar"])
def update_payment(payment_id: int, payload: schemas.PaymentUpdate, db: Session = Depends(get_db)):
    payment = crud.update_payment(db, payment_id, payload)
    if payment is None:
        raise HTTPException(status_code=404, detail="To'lov topilmadi")
    return payment


@app.delete("/api/payments/{payment_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["To'lovlar"])
def delete_payment(payment_id: int, db: Session = Depends(get_db)):
    if not crud.delete_payment(db, payment_id):
        raise HTTPException(status_code=404, detail="To'lov topilmadi")
    return None


# ---------------------------------------------------------------------------
# Statistik ma'lumotlar (dashboard uchun)
# ---------------------------------------------------------------------------
@app.get("/api/stats", tags=["Dashboard"])
def get_stats(db: Session = Depends(get_db)):
    orders = crud.get_orders(db, limit=10000)
    payments = crud.get_payments(db, limit=10000)
    completed = [o for o in orders if o.status.value == "completed"]
    revenue = sum(p.amount for p in payments if p.status.value == "paid")
    return {
        "drivers": len(crud.get_drivers(db, limit=10000)),
        "clients": len(crud.get_clients(db, limit=10000)),
        "orders": len(orders),
        "routes": len(crud.get_routes(db, limit=10000)),
        "payments": len(payments),
        "completed_orders": len(completed),
        "revenue": round(revenue, 2),
    }


# ---------------------------------------------------------------------------
# Frontend (statik fayllar)
# ---------------------------------------------------------------------------
@app.get("/", include_in_schema=False)
def index():
    index_file = STATIC_DIR / "index.html"
    if index_file.exists():
        return FileResponse(index_file)
    return {"message": "Frontend topilmadi. static/index.html faylini yarating."}


if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
