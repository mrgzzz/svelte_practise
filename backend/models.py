from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

class Role(Base):
    __tablename__ = "roles"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    description = Column(Text)
    users = relationship("User", back_populates="role")

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    full_name = Column(String(150), nullable=False)
    login = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    role = relationship("Role", back_populates="users")

class Vehicle(Base):
    __tablename__ = "vehicles"
    id = Column(Integer, primary_key=True)
    brand = Column(String(100), nullable=False)
    model = Column(String(100), nullable=False)
    year = Column(Integer)
    color = Column(String(50))
    category = Column(String(10))
    status = Column(String(50), nullable=False, default="Свободен")
    photo_url = Column(Text)
    created_at = Column(DateTime, server_default=func.now())

class Trip(Base):
    __tablename__ = "trips"
    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    driver_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    route = Column(String(255), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date)
    status = Column(String(50), nullable=False, default="Запланирован")
    created_at = Column(DateTime, server_default=func.now())
    vehicle = relationship("Vehicle")
    driver = relationship("User")

class Repair(Base):
    __tablename__ = "repairs"
    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    work_type = Column(String(150), nullable=False)
    repair_date = Column(Date, nullable=False)
    cost = Column(Numeric(12, 2), nullable=False, default=0)
    status = Column(String(50), nullable=False, default="В работе")
    created_at = Column(DateTime, server_default=func.now())
    vehicle = relationship("Vehicle")

class OperationLog(Base):
    __tablename__ = "operation_log"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    operation = Column(String(255), nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    user = relationship("User")
    vehicle = relationship("Vehicle")