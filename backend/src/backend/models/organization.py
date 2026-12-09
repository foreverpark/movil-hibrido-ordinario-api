from typing import Optional, List
from beanie import Document, Link, PydanticObjectId
from pydantic import BaseModel, ConfigDict, Field

from .user import User, UserOut

class OrganizationCreate(BaseModel):
    name: str
    admin_ids: List[PydanticObjectId] = []
    active: bool = True

class OrganizationUpdate(BaseModel):
    name: Optional[str] = None
    admin_ids: Optional[List[PydanticObjectId]] = None
    active: Optional[bool] = None

class OrganizationOut(BaseModel):
    id: PydanticObjectId = Field(alias="_id")
    name: str
    admins: List[UserOut] = []
    active: bool

    model_config = ConfigDict(populate_by_name=True)

class Organization(Document):
    name: str
    admins: List[Link[User]] = []
    active: bool = True

    class Settings:
        name = "organizations"
