from pydantic import BaseModel

class Tour(BaseModel):
    title: str
    country: str
    city: str
    price: float
    duration: int
    description: str
    available: bool = True