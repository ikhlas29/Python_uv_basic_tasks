from pydantic import BaseModel, Field
import uuid

class Reminder(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), description="Unique identifier for reminder")
    title: str = Field(..., description="Short title of the reminder")
    time: str = Field(..., description="Time for the reminder in HH:MM format")