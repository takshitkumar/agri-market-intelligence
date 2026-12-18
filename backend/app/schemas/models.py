from pydantic import BaseModel, Field

class RecommendRequest(BaseModel):
    crop: str = Field(min_length=2)
    quantity: float = Field(gt=0, le=100000)
    unit: str = "quintal"
    location: str = Field(min_length=2)

class AlertRequest(BaseModel):
    phone: str = Field(min_length=6, max_length=20)
    message: str = Field(min_length=1, max_length=500)

class AdminUpdate(BaseModel):
    price: float | None = Field(default=None, gt=0)
    demand: str | None = None
    transport_cost: float | None = Field(default=None, ge=0)
    enabled: bool | None = None
