from pydantic import BaseModel, Field
import uuid

# def get_uuid()->str:
#     return str(uuid.uuid4())


class Alarm(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), description="Unique identifier for the alarm")
    time: str=Field(..., description="Time for the alarm in HH:MM format")
    active: bool=Field(default=True, description="Status of the alarm, whether it's active or not")