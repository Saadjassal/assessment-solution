from pydantic import BaseModel


class EventPayload(BaseModel):
    event_type: str
    ip: str
    severity: str
    message: str 
    