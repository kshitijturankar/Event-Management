from pydantic import BaseModel

class Eventcreate(BaseModel):
    event_name: str
    event_date: str
    event_type: str

class Eventresponse(Eventcreate):
    id : int

    class config:
        from_attributes = True