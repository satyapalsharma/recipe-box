from pydantic import BaseModel
from typing import Optional


class TagBase(BaseModel):
    name: str


class TagCreate(TagBase):
    pass


class TagResponse(TagBase):
    id: int

    class Config:
        from_attributes = True


Tag = TagResponse
