# pip install pydantic
import os
from datetime import date
from pydantic import BaseModel, validator, ValidationError

class BookingRequest(BaseModel):
    origin: str
    destination: str
    travel_date: date
    passengers: int

    @validator('passengers')
    def positive_passengers(cls, v):
        if v < 1:
            raise ValueError('passengers must be at least 1')
        return v

# Simulated LLM output (could come from an API)
raw_payload = {
    "origin": "NYC",
    "destination": "LON",
    "travel_date": "2024-12-15",
    "passengers": "2"
}

try:
    booking = BookingRequest.parse_obj(raw_payload)
    print('Validated request:', booking)
    # Here you would call your booking service, e.g., requests.post(...)
except ValidationError as e:
    print('Validation failed:', e.errors())
