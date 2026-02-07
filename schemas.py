from pydantic import BaseModel

class BehaviorCreate(BaseModel):
    visitor_id: str
    page_url: str
    action: str

class EmailCreate(BaseModel):
    visitor_id: str
    email: str
