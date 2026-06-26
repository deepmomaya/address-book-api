from pydantic import BaseModel, Field


class AddressBase(BaseModel):
    street: str
    city: str
    country: str
    # Latitude must be between -90 and 90, longitude between -180 and 180
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)


class AddressCreate(AddressBase):
    pass


class AddressUpdate(AddressBase):
    pass


class AddressResponse(AddressBase):
    id: int

    class Config:
        from_attributes = True
