from sqlalchemy import Column, Integer, String, Float
from database import Base


class Address(Base):
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True)
    street = Column(String, nullable=False)
    city = Column(String, nullable=False)
    country = Column(String, nullable=False)
    # Coordinates stored as decimal degrees (e.g. lat=48.8566, lon=2.3522)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
