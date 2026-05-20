from pydantic import BaseModel


class CreateItemResponse(BaseModel):
    id: int

class UpdateItemRequest(BaseModel):
    name: str | None = None
    description: str | None = None
    weight: float | None = None
