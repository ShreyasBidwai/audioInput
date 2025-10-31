from datetime import date
from typing import Optional
from pydantic import BaseModel, Field, conint, confloat, field_validator

class EventRegistration(BaseModel):
    """
    Data model for a new event registration form submission.
    """
    event_name: str = Field(..., min_length=3, max_length=100, description="Name of the event.")
    event_date: date = Field(..., description="Date of the event (YYYY-MM-DD).")
    country: str = Field(..., min_length=2, max_length=50, description="Country where the event is held.")
    state: str = Field(..., min_length=2, max_length=50, description="State/Region where the event is held.")
    people_count: conint(ge=1, le=1000000) = Field(..., description="Expected number of attendees (minimum 1).")
    entry_fee: confloat(ge=0.0) = Field(..., description="Entry fee for the event (must be a non-negative number).")

    event_photo_path: Optional[str] = Field(None, description="Relative path to the generated event image file.")

    # Optional: Add a custom validator if needed, e.g., to ensure the date is in the future
    @field_validator('event_date')
    def date_must_be_future(cls, v):
        if v < date.today():
            raise ValueError('Event date must be in the future.')
        return v
