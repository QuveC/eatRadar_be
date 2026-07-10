
from database import Base
from sqlalchemy import Column, Float, Integer, String, Text, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(String(20), default='mahasiswa')
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    lokasi = relationship("LokasiMakan", back_populates="owner")

class LokasiMakan(Base):
    __tablename__ = "lokasi_makan"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(Text)
    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    gambar = Column(String(255))
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    tanggal_post = Column(DateTime(timezone=True), server_default=func.now())
    owner = relationship("User", backref="lokasi_makan")

