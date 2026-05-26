from sqlalchemy import (
    create_engine, Column, Integer, String,
    Float, DateTime, ForeignKey, Boolean, Text
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./customify.db")

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    id              = Column(Integer, primary_key=True, index=True)
    name            = Column(String(120), nullable=False)
    email           = Column(String(120), unique=True, index=True, nullable=False)
    hashed_password = Column(String(256), nullable=False)
    is_premium      = Column(Boolean, default=False)
    created_at      = Column(DateTime, default=datetime.utcnow)
    designs         = relationship("Design", back_populates="user", cascade="all,delete")


class Design(Base):
    __tablename__ = "designs"
    id              = Column(Integer, primary_key=True, index=True)
    user_id         = Column(Integer, ForeignKey("users.id"))
    original_image  = Column(String(400))
    generated_image = Column(String(400), nullable=True)
    style           = Column(String(60))
    room_type       = Column(String(60), nullable=True)
    width_est       = Column(Float, nullable=True)
    height_est      = Column(Float, nullable=True)
    detected_items  = Column(Text, nullable=True)       # JSON string
    status          = Column(String(30), default="pending")  # pending|processing|completed|failed
    error_msg       = Column(Text, nullable=True)
    created_at      = Column(DateTime, default=datetime.utcnow)
    user            = relationship("User", back_populates="designs")
    products        = relationship("Product", back_populates="design", cascade="all,delete")


class Product(Base):
    __tablename__ = "products"
    id          = Column(Integer, primary_key=True, index=True)
    design_id   = Column(Integer, ForeignKey("designs.id"))
    name        = Column(String(240))
    category    = Column(String(120))
    price_min   = Column(Float)
    price_max   = Column(Float)
    image_url   = Column(String(600), nullable=True)
    buy_url     = Column(String(600))
    platform    = Column(String(60), default="Amazon")
    design      = relationship("Design", back_populates="products")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    Base.metadata.create_all(bind=engine)
