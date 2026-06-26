import logging
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from haversine import haversine, Unit

from database import Base, engine, get_db
from models import Address
from schemas import AddressCreate, AddressUpdate, AddressResponse

# Configure logging to show timestamp, level, and message
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Address Book API")

# Create database tables on startup if they don't exist yet
Base.metadata.create_all(bind=engine)


@app.post("/addresses", response_model=AddressResponse, status_code=201)
def create_address(payload: AddressCreate, db: Session = Depends(get_db)):
    address = Address(**payload.model_dump())
    db.add(address)
    db.commit()
    db.refresh(address)
    logger.info(f"Created address id={address.id}")
    return address


@app.get("/addresses/{address_id}", response_model=AddressResponse)
def get_address(address_id: int, db: Session = Depends(get_db)):
    address = db.get(Address, address_id)
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    return address


@app.put("/addresses/{address_id}", response_model=AddressResponse)
def update_address(address_id: int, payload: AddressUpdate, db: Session = Depends(get_db)):
    address = db.get(Address, address_id)
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    for field, value in payload.model_dump().items():
        setattr(address, field, value)
    db.commit()
    db.refresh(address)
    logger.info(f"Updated address id={address_id}")
    return address


@app.delete("/addresses/{address_id}", status_code=204)
def delete_address(address_id: int, db: Session = Depends(get_db)):
    address = db.get(Address, address_id)
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    db.delete(address)
    db.commit()
    logger.info(f"Deleted address id={address_id}")


@app.get("/addresses/nearby", response_model=list[AddressResponse])
def get_nearby_addresses(
    lat: float,
    lon: float,
    distance_km: float,
    db: Session = Depends(get_db),
):
    """Return all addresses within distance_km of the given coordinates."""
    all_addresses = db.query(Address).all()
    origin = (lat, lon)

    nearby = [
        addr for addr in all_addresses
        # haversine calculates the great-circle distance between two GPS points
        if haversine(origin, (addr.latitude, addr.longitude), unit=Unit.KILOMETERS) <= distance_km
    ]

    logger.info(f"Nearby search at ({lat},{lon}) within {distance_km}km → {len(nearby)} result(s)")
    return nearby

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)