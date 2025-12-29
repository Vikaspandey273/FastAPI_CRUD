from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: str

class UserUpdate(BaseModel):
    name: str
    email: str

class UserPatch(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None