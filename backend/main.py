from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import Optional

from database import get_db

app = FastAPI(title="Car Archive API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ParkingLotOut(BaseModel):
    id: int
    name: str
    address: str

class ServiceStationOut(BaseModel):
    id: int
    name: str
    address: str

class VehicleOut(BaseModel):
    id: int
    name: str
    brand: str
    model: str
    year: Optional[int] = None
    color: Optional[str] = None
    category: Optional[str] = None
    status: str
    photo_url: Optional[str] = None
    location_type: Optional[str] = None
    location_id: Optional[int] = None
    location_name: Optional[str] = None
    location_address: Optional[str] = None

class VehicleIn(BaseModel):
    brand: str
    model: str
    year: Optional[int] = None
    color: Optional[str] = None
    category: Optional[str] = None
    status: str = "Свободен"
    photo_url: Optional[str] = None
    location_type: Optional[str] = None
    location_id: Optional[int] = None

class RepairOut(BaseModel):
    id: int
    vehicle_id: int
    vehicle: str
    brand: str
    work: str
    date: str
    cost: float
    status: str
    station_id: Optional[int] = None
    station_name: Optional[str] = None
    station_address: Optional[str] = None

class RepairIn(BaseModel):
    vehicle_id: int
    work_type: str
    repair_date: str
    cost: float = 0
    status: str = "Запланирован"
    station_id: Optional[int] = None

class TripOut(BaseModel):
    id: int
    vehicle_id: int
    driver_id: int
    name: str
    brand: str
    driver: str
    trip: str
    date: str
    status: str

class TripIn(BaseModel):
    vehicle_id: int
    driver_id: int
    route: str
    start_date: str
    end_date: Optional[str] = None
    status: str = "Запланирован"

class StatsOut(BaseModel):
    in_trips: int
    in_repair: int
    repair_cost: float

def _resolve_location(db: Session, loc_type: Optional[str], loc_id: Optional[int]):
    """Вернуть (name, address) для локации или (None, None)."""
    if not loc_type or not loc_id:
        return None, None
    if loc_type == "parking":
        row = db.execute(text("SELECT name, address FROM parking_lots WHERE id=:id"),
                         {"id": loc_id}).mappings().first()
    elif loc_type == "station":
        row = db.execute(text("SELECT name, address FROM service_stations WHERE id=:id"),
                         {"id": loc_id}).mappings().first()
    else:
        return None, None
    if not row:
        raise HTTPException(400, f"Локация типа '{loc_type}' с id={loc_id} не найдена")
    return row["name"], row["address"]


def _normalize_location(status: str, loc_type: Optional[str], loc_id: Optional[int]):
    """
    Полиморфная локация:
    - если в рейсе → NULL
    - если тип не задан → NULL
    - если тип задан, но id нет → 400 (не сохраняем «полу-пустую» локацию)
    """
    if status == "В рейсе":
        return None, None
    if not loc_type:
        return None, None
    if not loc_id:
        raise HTTPException(400, f"Не указан ID локации для типа '{loc_type}'")
    return loc_type, loc_id


def _resolve_station(db: Session, station_id: Optional[int]):
    """Вернуть (name, address) для СТО или (None, None)."""
    if not station_id:
        return None, None
    row = db.execute(text("SELECT name, address FROM service_stations WHERE id=:id"),
                     {"id": station_id}).mappings().first()
    if not row:
        raise HTTPException(400, f"СТО с id={station_id} не найдено")
    return row["name"], row["address"]

@app.get("/api/parking-lots", response_model=list[ParkingLotOut])
def get_parking_lots(db: Session = Depends(get_db)):
    rows = db.execute(text(
        "SELECT id, name, address FROM parking_lots ORDER BY id"
    )).mappings().all()
    return [dict(r) for r in rows]


@app.get("/api/service-stations", response_model=list[ServiceStationOut])
def get_service_stations(db: Session = Depends(get_db)):
    rows = db.execute(text(
        "SELECT id, name, address FROM service_stations ORDER BY id"
    )).mappings().all()
    return [dict(r) for r in rows]

@app.get("/api/vehicles", response_model=list[VehicleOut])
def get_vehicles(db: Session = Depends(get_db)):
    rows = db.execute(text("""
        SELECT v.id, v.brand, v.model, v.year, v.color, v.category,
               v.status, v.photo_url,
               v.location_type, v.location_id,
               CASE v.location_type
                   WHEN 'parking' THEN p.name
                   WHEN 'station' THEN s.name
               END AS location_name,
               CASE v.location_type
                   WHEN 'parking' THEN p.address
                   WHEN 'station' THEN s.address
               END AS location_address
        FROM vehicles v
        LEFT JOIN parking_lots p
               ON v.location_type = 'parking' AND v.location_id = p.id
        LEFT JOIN service_stations s
               ON v.location_type = 'station' AND v.location_id = s.id
        ORDER BY v.id
    """)).mappings().all()
    return [
        {
            "id": r["id"],
            "name": f'{r["brand"]} {r["model"]}',
            "brand": r["brand"],
            "model": r["model"],
            "year": r["year"],
            "color": r["color"],
            "category": r["category"],
            "status": r["status"],
            "photo_url": r["photo_url"],
            "location_type": r["location_type"],
            "location_id": r["location_id"],
            "location_name": r["location_name"],
            "location_address": r["location_address"],
        }
        for r in rows
    ]


@app.post("/api/vehicles", response_model=VehicleOut, status_code=201)
def create_vehicle(v: VehicleIn, db: Session = Depends(get_db)):
    loc_type, loc_id = _normalize_location(v.status, v.location_type, v.location_id)
    loc_name, loc_addr = _resolve_location(db, loc_type, loc_id)

    row = db.execute(text("""
        INSERT INTO vehicles (brand, model, year, color, category, status, photo_url,
                              location_type, location_id)
        VALUES (:brand, :model, :year, :color, :category, :status, :photo_url,
                :location_type, :location_id)
        RETURNING id
    """), {
        "brand": v.brand, "model": v.model, "year": v.year, "color": v.color,
        "category": v.category, "status": v.status, "photo_url": v.photo_url,
        "location_type": loc_type, "location_id": loc_id,
    }).mappings().first()
    db.commit()

    return {
        "id": row["id"],
        "name": f"{v.brand} {v.model}",
        "brand": v.brand, "model": v.model, "year": v.year, "color": v.color,
        "category": v.category, "status": v.status, "photo_url": v.photo_url,
        "location_type": loc_type, "location_id": loc_id,
        "location_name": loc_name, "location_address": loc_addr,
    }


@app.put("/api/vehicles/{vehicle_id}", response_model=VehicleOut)
def update_vehicle(vehicle_id: int, v: VehicleIn, db: Session = Depends(get_db)):
    loc_type, loc_id = _normalize_location(v.status, v.location_type, v.location_id)
    loc_name, loc_addr = _resolve_location(db, loc_type, loc_id)

    row = db.execute(text("""
        UPDATE vehicles
        SET brand=:brand, model=:model, year=:year, color=:color,
            category=:category, status=:status, photo_url=:photo_url,
            location_type=:location_type, location_id=:location_id
        WHERE id=:id RETURNING id
    """), {
        "brand": v.brand, "model": v.model, "year": v.year, "color": v.color,
        "category": v.category, "status": v.status, "photo_url": v.photo_url,
        "location_type": loc_type, "location_id": loc_id, "id": vehicle_id,
    }).mappings().first()
    if not row:
        raise HTTPException(404, "ТС не найдено")
    db.commit()

    return {
        "id": vehicle_id,
        "name": f"{v.brand} {v.model}",
        "brand": v.brand, "model": v.model, "year": v.year, "color": v.color,
        "category": v.category, "status": v.status, "photo_url": v.photo_url,
        "location_type": loc_type, "location_id": loc_id,
        "location_name": loc_name, "location_address": loc_addr,
    }
@app.get("/api/repairs", response_model=list[RepairOut])
def get_repairs(db: Session = Depends(get_db)):
    rows = db.execute(text("""
        SELECT r.id, r.vehicle_id,
               v.brand || ' ' || v.model AS vehicle,
               v.brand AS brand,
               r.work_type, r.repair_date, r.cost, r.status,
               r.station_id,
               s.name    AS station_name,
               s.address AS station_address
        FROM repairs r
        JOIN vehicles v ON v.id = r.vehicle_id
        LEFT JOIN service_stations s ON s.id = r.station_id
        ORDER BY r.id
    """)).mappings().all()
    return [
        {
            "id": r["id"],
            "vehicle_id": r["vehicle_id"],
            "vehicle": r["vehicle"],
            "brand": r["brand"],
            "work": r["work_type"],
            "date": r["repair_date"].isoformat(),
            "cost": float(r["cost"]),
            "status": r["status"],
            "station_id": r["station_id"],
            "station_name": r["station_name"],
            "station_address": r["station_address"],
        }
        for r in rows
    ]


@app.post("/api/repairs", response_model=RepairOut, status_code=201)
def create_repair(r: RepairIn, db: Session = Depends(get_db)):
    station_name, station_address = _resolve_station(db, r.station_id)

    row = db.execute(text("""
        INSERT INTO repairs (vehicle_id, work_type, repair_date, cost, status, station_id)
        VALUES (:vehicle_id, :work_type, :repair_date, :cost, :status, :station_id)
        RETURNING id
    """), r.model_dump()).mappings().first()

    if r.status == "В работе":
        db.execute(text("UPDATE vehicles SET status = 'В ремонте' WHERE id = :id"),
                   {"id": r.vehicle_id})
    elif r.status == "Завершён":
        db.execute(text("""
            UPDATE vehicles SET status = 'Свободен'
            WHERE id = :id AND status = 'В ремонте'
        """), {"id": r.vehicle_id})

    db.commit()

    v = db.execute(text("SELECT brand, model FROM vehicles WHERE id=:id"),
                   {"id": r.vehicle_id}).mappings().first()
    return {
        "id": row["id"],
        "vehicle_id": r.vehicle_id,
        "vehicle": f'{v["brand"]} {v["model"]}' if v else "",
        "brand": v["brand"] if v else "",
        "work": r.work_type,
        "date": r.repair_date,
        "cost": r.cost,
        "status": r.status,
        "station_id": r.station_id,
        "station_name": station_name,
        "station_address": station_address,
    }


@app.put("/api/repairs/{repair_id}", response_model=RepairOut)
def update_repair(repair_id: int, r: RepairIn, db: Session = Depends(get_db)):
    station_name, station_address = _resolve_station(db, r.station_id)

    row = db.execute(text("""
        UPDATE repairs
        SET vehicle_id=:vehicle_id, work_type=:work_type,
            repair_date=:repair_date, cost=:cost, status=:status,
            station_id=:station_id
        WHERE id=:id RETURNING id
    """), {**r.model_dump(), "id": repair_id}).mappings().first()
    if not row:
        raise HTTPException(404, "Ремонт не найден")

    if r.status == "В работе":
        db.execute(text("UPDATE vehicles SET status = 'В ремонте' WHERE id = :id"),
                   {"id": r.vehicle_id})
    elif r.status == "Завершён":
        db.execute(text("""
            UPDATE vehicles SET status = 'Свободен'
            WHERE id = :id AND status = 'В ремонте'
        """), {"id": r.vehicle_id})

    db.commit()

    v = db.execute(text("SELECT brand, model FROM vehicles WHERE id=:id"),
                   {"id": r.vehicle_id}).mappings().first()
    return {
        "id": repair_id,
        "vehicle_id": r.vehicle_id,
        "vehicle": f'{v["brand"]} {v["model"]}' if v else "",
        "brand": v["brand"] if v else "",
        "work": r.work_type,
        "date": r.repair_date,
        "cost": r.cost,
        "status": r.status,
        "station_id": r.station_id,
        "station_name": station_name,
        "station_address": station_address,
    }
@app.get("/api/trips", response_model=list[TripOut])
def get_trips(db: Session = Depends(get_db)):
    rows = db.execute(text("""
        SELECT t.id, t.vehicle_id, t.driver_id,
               v.brand || ' ' || v.model AS name,
               v.brand AS brand,
               u.full_name AS driver,
               t.route AS trip,
               t.start_date, t.status
        FROM trips t
        JOIN vehicles v ON v.id = t.vehicle_id
        JOIN users u ON u.id = t.driver_id
        ORDER BY t.id
    """)).mappings().all()
    return [
        {
            "id": r["id"],
            "vehicle_id": r["vehicle_id"],
            "driver_id": r["driver_id"],
            "name": r["name"],
            "brand": r["brand"],
            "driver": r["driver"],
            "trip": r["trip"],
            "date": r["start_date"].isoformat(),
            "status": r["status"],
        }
        for r in rows
    ]


@app.post("/api/trips", response_model=TripOut, status_code=201)
def create_trip(t: TripIn, db: Session = Depends(get_db)):
    row = db.execute(text("""
        INSERT INTO trips (vehicle_id, driver_id, route, start_date, end_date, status)
        VALUES (:vehicle_id, :driver_id, :route, :start_date, :end_date, :status)
        RETURNING id
    """), t.model_dump()).mappings().first()

    if t.status == "В работе":
        db.execute(text("UPDATE vehicles SET status = 'В рейсе' WHERE id = :id"),
                   {"id": t.vehicle_id})
    elif t.status == "Завершён":
        db.execute(text("""
            UPDATE vehicles SET status = 'Свободен'
            WHERE id = :id AND status = 'В рейсе'
        """), {"id": t.vehicle_id})

    db.commit()

    v = db.execute(text("SELECT brand, model FROM vehicles WHERE id=:id"),
                   {"id": t.vehicle_id}).mappings().first()
    u = db.execute(text("SELECT full_name FROM users WHERE id=:id"),
                   {"id": t.driver_id}).mappings().first()
    return {
        "id": row["id"],
        "vehicle_id": t.vehicle_id,
        "driver_id": t.driver_id,
        "name": f'{v["brand"]} {v["model"]}' if v else "",
        "brand": v["brand"] if v else "",
        "driver": u["full_name"] if u else "",
        "trip": t.route,
        "date": t.start_date,
        "status": t.status,
    }


@app.put("/api/trips/{trip_id}", response_model=TripOut)
def update_trip(trip_id: int, t: TripIn, db: Session = Depends(get_db)):
    row = db.execute(text("""
        UPDATE trips
        SET vehicle_id=:vehicle_id, driver_id=:driver_id, route=:route,
            start_date=:start_date, end_date=:end_date, status=:status
        WHERE id=:id RETURNING id
    """), {**t.model_dump(), "id": trip_id}).mappings().first()
    if not row:
        raise HTTPException(404, "Рейс не найден")

    if t.status == "В работе":
        db.execute(text("UPDATE vehicles SET status = 'В рейсе' WHERE id = :id"),
                   {"id": t.vehicle_id})
    elif t.status == "Завершён":
        db.execute(text("""
            UPDATE vehicles SET status = 'Свободен'
            WHERE id = :id AND status = 'В рейсе'
        """), {"id": t.vehicle_id})

    db.commit()

    v = db.execute(text("SELECT brand, model FROM vehicles WHERE id=:id"),
                   {"id": t.vehicle_id}).mappings().first()
    u = db.execute(text("SELECT full_name FROM users WHERE id=:id"),
                   {"id": t.driver_id}).mappings().first()
    return {
        "id": trip_id,
        "vehicle_id": t.vehicle_id,
        "driver_id": t.driver_id,
        "name": f'{v["brand"]} {v["model"]}' if v else "",
        "brand": v["brand"] if v else "",
        "driver": u["full_name"] if u else "",
        "trip": t.route,
        "date": t.start_date,
        "status": t.status,
    }
@app.get("/api/users")
def get_users(role: Optional[str] = None, db: Session = Depends(get_db)):
    if role:
        rows = db.execute(text("""
            SELECT u.id, u.full_name, r.name AS role
            FROM users u JOIN roles r ON r.id = u.role_id
            WHERE r.name = :role ORDER BY u.id
        """), {"role": role}).mappings().all()
    else:
        rows = db.execute(text("""
            SELECT u.id, u.full_name, r.name AS role
            FROM users u JOIN roles r ON r.id = u.role_id
            ORDER BY u.id
        """)).mappings().all()
    return [dict(r) for r in rows]


@app.get("/api/stats", response_model=StatsOut)
def get_stats(
    from_: Optional[str] = Query(None, alias="from"),
    to: Optional[str] = None,
    db: Session = Depends(get_db),
):
    in_trips = db.execute(text(
        "SELECT COUNT(*) FROM vehicles WHERE status = 'В рейсе'"
    )).scalar() or 0
    in_repair = db.execute(text(
        "SELECT COUNT(*) FROM vehicles WHERE status = 'В ремонте'"
    )).scalar() or 0
    if from_ and to:
        cost = db.execute(text("""
            SELECT COALESCE(SUM(cost), 0) FROM repairs
            WHERE repair_date BETWEEN :from AND :to
        """), {"from": from_, "to": to}).scalar() or 0
    else:
        cost = db.execute(text(
            "SELECT COALESCE(SUM(cost), 0) FROM repairs"
        )).scalar() or 0
    return {"in_trips": in_trips, "in_repair": in_repair, "repair_cost": float(cost)}


@app.get("/api/health")
def health():
    return {"status": "ok"}